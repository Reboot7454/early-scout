#!/usr/bin/env python3
"""Improved Early-Scout Round Runner (cross-platform deterministic pipeline).

Fixes key structural gaps in the legacy prompt-driven flow:
1. Batches UF & thinWatch handles via `from:` OR-queries instead of hundreds of serial reads.
2. Noise-filtered equal-effort queries across all 6 thin lanes + 5 core lanes (-is:retweet).
3. Mandatory in-process `promote_keyword_candidates.py` extraction (zero dropped keyword leads).
4. Optional cross-feed from local BSC/Flap/Four.meme on-chain sentinel (`127.0.0.1:8788`).
5. Verbatim `ADMISSION_RULE.md` + chunked DeepSeek screening with automatic `thinking->json_object`
   failover (no empty-content `finish=length` loss) + deterministic `enforce_admission_after_ds.py`.
6. Strict unified schema normalization (`links.x` + `links.twitter`, `focus=False`, 0-100 scores)
   and native cross-platform `docs/data.json` sync + `RESULT_R{N}.md` generation.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import getxapi_client as gx  # noqa: E402
import x_budget  # noqa: E402
import enforce_admission_after_ds as enf  # noqa: E402

CST = timezone(timedelta(hours=8))
EVM_RPCS = {
    "ethereum": ["https://ethereum.publicnode.com", "https://rpc.ankr.com/eth"],
    "base": ["https://base.publicnode.com", "https://mainnet.base.org"],
    "ink": ["https://rpc-gel.inkonchain.com", "https://ink.drpc.org"],
    "robinhood": ["https://rpc.mainnet.chain.robinhood.com/", "https://rpc.testnet.chain.robinhood.com"],
}
REPO_SLUG = "Reboot7454/early-scout"
SECRETS_FILE = Path.home() / ".early_scout_secrets.json"
TG_NOTIFY_CFG = Path(r"C:\Users\Administrator\.gemini\antigravity\scratch\flap-fourmeme-monitor\notify_config.json")
SMART_SNAP_FILE = ROOT.parent / "_smart_follow_snapshot.json"
SMART_TRACKERS = [
    "huseyin1tekin", "TheVoldron", "Degen_Hardy", "Alphaseeker21", "Afrectz",
    "paigubobi", "knowerofmarkets", "cuysheffield", "yekim_o", "miketomoon",
    "joethebeast1221", "j0hnwang", "blade_", "Pha_ruq1", "0xIT4I", "0xFelix",
    "bagkonanft", "kido201196",
]


def load_local_secrets() -> None:
    if SECRETS_FILE.is_file():
        try:
            sec = json.loads(SECRETS_FILE.read_text(encoding="utf-8"))
            for k in ("DEEPSEEK_API_KEY", "GETXAPI_KEY"):
                if sec.get(k):
                    # Always prefer user-provided local secrets over stale OS/system env vars
                    os.environ[k] = str(sec[k]).strip()
        except Exception:
            pass


def _gh_headers() -> dict[str, str]:
    tok = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
    return {
        "Authorization": f"Bearer {tok}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def github_sync_first(root: Path) -> str:
    """Sync data.json from origin/main HEAD via GitHub REST/Raw before running."""
    hdrs = _gh_headers()
    ref = requests.get(f"https://api.github.com/repos/{REPO_SLUG}/git/ref/heads/main", headers=hdrs, timeout=15)
    ref.raise_for_status()
    head_sha = ref.json()["object"]["sha"]
    local_sha_file = root / ".remote_head_sha"
    prev_sha = local_sha_file.read_text(encoding="utf-8").strip() if local_sha_file.is_file() else ""
    if head_sha != prev_sha:
        r = requests.get(f"https://raw.githubusercontent.com/{REPO_SLUG}/{head_sha}/data.json", timeout=30)
        r.raise_for_status()
        (root / "data.json").write_bytes(r.content)
        local_sha_file.write_text(head_sha, encoding="utf-8")
    return head_sha


def merge_remote_head_into_local(root: Path, live_sha: str, round_n: int) -> tuple[list[str], int, int]:
    """Merge remote candidates and non-round meta updates when heads/main moved mid-scan."""
    r = requests.get(f"https://raw.githubusercontent.com/{REPO_SLUG}/{live_sha}/data.json", timeout=30)
    r.raise_for_status()
    remote = r.json()
    data_path = root / "data.json"
    local = json.loads(data_path.read_text(encoding="utf-8"))

    local_ids = {c.get("id") for c in (local.get("candidates") or []) if isinstance(c, dict) and c.get("id")}
    merged_ids = []
    for rc in remote.get("candidates") or []:
        cid = rc.get("id") if isinstance(rc, dict) else None
        if cid and cid not in local_ids:
            local.setdefault("candidates", []).append(rc)
            local_ids.add(cid)
            merged_ids.append(cid)

    rmeta = remote.get("meta") or {}
    lmeta = local.setdefault("meta", {})
    for k, v in rmeta.items():
        if k == "discordAlphaPeek" or k.startswith("postR") or k not in lmeta:
            lmeta[k] = v
    lmeta["candidateCount"] = len(local.get("candidates") or [])

    data_path.write_text(json.dumps(local, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    slim_cnt, slim_bytes, _, _ = sync_docs_panel(root)
    res_path = root / f"RESULT_R{round_n}.md"
    if res_path.is_file():
        res_txt = res_path.read_text(encoding="utf-8")
        res_txt = re.sub(
            r"docsSynced: true \(candidates=\d+, bytes=\d+\)",
            f"docsSynced: true (candidates={slim_cnt}, bytes={slim_bytes})",
            res_txt,
        )
        res_path.write_text(res_txt, encoding="utf-8")
    return merged_ids, slim_cnt, slim_bytes


def _git_delta_push(root: Path, parent_sha: str, rel_files: list[str], message: str, round_n: int | None = None) -> str:
    """Atomically commit & push via Git plumbing + packfile delta compression (fast for large data.json)."""
    tok = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
    px = (
        os.environ.get("HTTPS_PROXY")
        or os.environ.get("HTTP_PROXY")
        or urllib.request.getproxies().get("https")
        or urllib.request.getproxies().get("http")
        or ""
    )
    auth_b64 = base64.b64encode(f"x-access-token:{tok}".encode("utf-8")).decode("ascii")
    g_base = ["git"]
    if px:
        g_base += ["-c", f"http.proxy={px}"]
    g_base += ["-c", f"http.https://github.com/.extraheader=AUTHORIZATION: basic {auth_b64}", "-C", str(root)]

    subprocess.run(g_base + ["fetch", "origin", "refs/heads/main"], check=True, capture_output=True, text=True)
    live_sha = subprocess.check_output(g_base + ["rev-parse", "FETCH_HEAD"], text=True).strip()
    if live_sha != parent_sha:
        if round_n is None:
            raise RuntimeError(f"Remote heads/main moved ({parent_sha[:7]} -> {live_sha[:7]}) during scan; aborting push to avoid clobbering.")
        merged_ids, _, _ = merge_remote_head_into_local(root, live_sha, round_n)
        parent_sha = live_sha
        if merged_ids:
            message = f"{message} [merged {','.join(merged_ids)}]"

    tmp_idx = root / ".git" / f"tmp_push_{os.getpid()}.idx"
    env = dict(os.environ)
    env["GIT_INDEX_FILE"] = str(tmp_idx)
    env["GIT_AUTHOR_NAME"] = "Reboot7454"
    env["GIT_AUTHOR_EMAIL"] = "reboot7454@users.noreply.github.com"
    env["GIT_COMMITTER_NAME"] = "Reboot7454"
    env["GIT_COMMITTER_EMAIL"] = "reboot7454@users.noreply.github.com"
    try:
        subprocess.run(g_base + ["read-tree", parent_sha], env=env, check=True, capture_output=True, text=True)
        for rel in rel_files:
            raw = (root / rel).read_bytes().replace(b"\r\n", b"\n")
            blob_sha = subprocess.check_output(g_base + ["hash-object", "-w", "--stdin"], input=raw, env=env).decode("ascii").strip()
            norm_rel = rel.replace("\\", "/")
            subprocess.run(g_base + ["update-index", "--add", "--cacheinfo", f"100644,{blob_sha},{norm_rel}"], env=env, check=True, capture_output=True, text=True)
        tree_sha = subprocess.check_output(g_base + ["write-tree"], env=env, text=True).strip()
        new_sha = subprocess.check_output(g_base + ["commit-tree", tree_sha, "-p", parent_sha, "-m", message], env=env, text=True).strip()
        subprocess.run(g_base + ["push", "origin", f"{new_sha}:refs/heads/main"], env=env, check=True, capture_output=True, text=True)
    finally:
        if tmp_idx.exists():
            tmp_idx.unlink(missing_ok=True)
    (root / ".remote_head_sha").write_text(new_sha, encoding="utf-8")
    return new_sha


def github_api_push(root: Path, parent_sha: str, rel_files: list[str], message: str, round_n: int | None = None) -> str:
    """Atomically commit & push changed files on top of parent_sha via GitHub Git Data API (with delta git fallback for large files)."""
    max_blob_bytes = max(((root / rel).stat().st_size for rel in rel_files if (root / rel).exists()), default=0)
    if max_blob_bytes > 8 * 1024 * 1024:
        return _git_delta_push(root, parent_sha, rel_files, message, round_n=round_n)

    hdrs = _gh_headers()
    base = f"https://api.github.com/repos/{REPO_SLUG}"
    cur_ref = requests.get(f"{base}/git/ref/heads/main", headers=hdrs, timeout=15)
    cur_ref.raise_for_status()
    live_sha = cur_ref.json()["object"]["sha"]
    if live_sha != parent_sha:
        if round_n is None:
            raise RuntimeError(f"Remote heads/main moved ({parent_sha[:7]} -> {live_sha[:7]}) during scan; aborting push to avoid clobbering.")
        merged_ids, _, _ = merge_remote_head_into_local(root, live_sha, round_n)
        parent_sha = live_sha
        if merged_ids:
            message = f"{message} [merged {','.join(merged_ids)}]"

    ci = requests.get(f"{base}/git/commits/{parent_sha}", headers=hdrs, timeout=15)
    ci.raise_for_status()
    base_tree = ci.json()["tree"]["sha"]

    tree_items = []
    for rel in rel_files:
        raw = (root / rel).read_bytes().replace(b"\r\n", b"\n")
        b64 = base64.b64encode(raw).decode("ascii")
        last_exc = None
        for attempt in range(3):
            try:
                rb = requests.post(f"{base}/git/blobs", headers=hdrs, json={"content": b64, "encoding": "base64"}, timeout=120)
                rb.raise_for_status()
                last_exc = None
                break
            except requests.RequestException as exc:
                last_exc = exc
                if attempt < 2:
                    time.sleep(2 * (attempt + 1))
        if last_exc is not None:
            return _git_delta_push(root, parent_sha, rel_files, message, round_n=round_n)
        tree_items.append({"path": rel, "mode": "100644", "type": "blob", "sha": rb.json()["sha"]})

    def _post_or_patch_retry(method: str, url: str, payload: dict, timeout: int = 60) -> requests.Response:
        last_exc = None
        for attempt in range(4):
            try:
                resp = requests.request(method, url, headers=hdrs, json=payload, timeout=timeout)
                resp.raise_for_status()
                return resp
            except requests.RequestException as exc:
                last_exc = exc
                if attempt < 3:
                    time.sleep(2 * (attempt + 1))
        assert last_exc is not None
        raise last_exc

    rt = _post_or_patch_retry("POST", f"{base}/git/trees", {"base_tree": base_tree, "tree": tree_items}, timeout=60)
    rc = _post_or_patch_retry(
        "POST",
        f"{base}/git/commits",
        {
            "message": message,
            "tree": rt.json()["sha"],
            "parents": [parent_sha],
            "author": {"name": "Reboot7454", "email": "reboot7454@users.noreply.github.com"},
        },
        timeout=30,
    )
    new_sha = rc.json()["sha"]
    _post_or_patch_retry("PATCH", f"{base}/git/refs/heads/main", {"sha": new_sha, "force": False}, timeout=30)
    (root / ".remote_head_sha").write_text(new_sha, encoding="utf-8")
    return new_sha

THIN_WATCH_KEYS = [
    ("starknetWatch", "Starknet"),
    ("layerZeroWatch", "LayerZero"),
    ("btcPrivacyWatch", "BTC"),
    ("btcCrc20Watch", "BTC"),
    ("dogeEvmWatch", "DogeEVM"),
    ("tapeWatch", "Tape/电路"),
    ("tapeOutWatch", "Tape/电路"),
    ("giwaWatch", "GIWA"),
]

MUST_HANDLES = [
    "Enter_Elysium",
    "quantum_punks",
    "bibiainft",
    "RuninAI_com",
    "Dogeojrw",
    "squeekchain",
    "TapeAIAgent",
    "Blonskr",
    "GIWA_by_Upbit",
    "DogeOS",
    "ShieldedNaka",
    "Starknet",
    "LayerZero_Labs",
    "paintheon_ai",
    "sais20_pro",
    "ZADI_20",
    "agentc_20",
    "ink20app",
    "ink20protocol",
    "Bibi20dotcom",
    "qorbitfamily",
    "PQ20_Xlayer",
    "XLayerOfficial",
]

KW_THIN_IMPROVED = {
    "LayerZero": '(LayerZero OR OFT) (launch OR mint OR testnet OR soon OR waitlist) -is:retweet',
    "Tape/电路": '(TapeOut OR TapeAI OR 电路NFT OR bitcointapes OR Blonskr OR Tapefi) -is:retweet',
    "GIWA": '(GIWA OR GIWA_by_Upbit) (mint OR launch OR fair OR testnet OR soon) -is:retweet',
    "DogeEVM": '(DogeEVM OR DogeOS OR "Doge EVM") (mint OR launch OR testnet OR soon) -is:retweet',
    "BTC": '("Ordinals" OR CRC20 OR ShieldedNaka OR "RGB token" OR "RGB launchpad" OR "RGB asset" OR Alkanes OR "Runes launchpad" OR "BTC launchpad" OR "Bitcoin fair" OR "Bitcoin meme" OR "bound for Bitcoin") (mint OR curve OR launch OR soon OR waitlist) -is:retweet',
    "Starknet": 'Starknet (mint OR launchpad OR fairlaunch OR "coming soon" OR testnet) -is:retweet',
    "XLayer": '(XLayerOfficial OR "X Layer" OR XLayer OR "xlayer.tech" OR "PQ20" OR "PQ-20" OR "X20" OR "OKB mint") (mint OR launch OR launchpad OR inscribe OR inscription OR "fair mint" OR "ML-DSA-65" OR "SLH-DSA" OR "抗量子" OR "后量子") -is:retweet',
}

KW_CORE_IMPROVED = {
    "打新": '("free mint" OR "fair mint" OR "WL open" OR "mint soon" OR "coming soon") (nft OR whitelist OR waitlist OR inscription OR inscribe OR "20") -is:retweet -giveaway',
    "挖矿": '((("PoW" OR "GPU mine" OR "NFT miner" OR "mining" OR "hashrate") (launch OR testnet OR "coming soon" OR fair)) OR "AI inscriptions" OR "mined inside AI" OR "mined through AI" OR "AIInscriptions" OR "free mint by ai" OR "tell your agent to mint" OR "AI 铭文" OR "AI铭文" OR "BSC 铭文" OR "BSC铭文" OR ("inscriptions" "AI" "mint")) -is:retweet',
    "台子/Meme": '(((launchpad OR "bonding curve" OR "meme pad" OR "fair launch") (live OR launch OR "coming soon" OR testnet OR "X Layer" OR "ML-DSA-65" OR "post-quantum")) OR "X Layer launchpad") -is:retweet',
    "CAS20": '("CAS20 launchpad" OR "CAS20 pad" OR "CAS20 meme" OR "for CAS20" OR "0xCA520") -is:retweet',
    "GO盘": '("GO盘" OR "GO launch" OR "AR launch") -is:retweet',
    "Elysium": '(Elysium OR Enter_Elysium) (mint OR launch OR testnet OR "coming soon") -is:retweet',
}

MENTION_OFFICIAL = {
    "LayerZero": ["LayerZero_Labs", "LayerZero"],
    "Tape/电路": ["TapeAIAgent", "Blonskr", "TapeOutWorld"],
    "GIWA": ["GIWA_by_Upbit"],
    "DogeEVM": ["DogeOS"],
    "BTC": ["ShieldedNaka", "quantum_punks"],
    "Starknet": ["Starknet", "Bramble_fi"],
    "XLayer": ["XLayerOfficial", "PQ20_Xlayer"],
    "Elysium": ["Enter_Elysium"],
    "打新": ["bibiainft", "quantum_punks", "Dogeojrw"],
    "挖矿": ["squeekchain", "RuninAI_com"],
    "台子/Meme": ["4chanonchain"],
    "GO盘": ["Enter_Elysium"],
}

VALID_CATEGORIES = {
    "打新", "挖矿", "台子/Meme", "GO盘", "LayerZero",
    "Elysium 生态", "Tape/电路", "GIWA", "DogeEVM",
}

CAT_MAP = {
    "elysium": "Elysium 生态",
    "elysium生态": "Elysium 生态",
    "elysium 生态": "Elysium 生态",
    "tape": "Tape/电路",
    "电路": "Tape/电路",
    "tape/电路": "Tape/电路",
    "layerzero": "LayerZero",
    "giwa": "GIWA",
    "dogeevm": "DogeEVM",
    "go": "GO盘",
    "go盘": "GO盘",
    "meme": "台子/Meme",
    "台子": "台子/Meme",
    "台子/meme": "台子/Meme",
    "cas20": "台子/Meme",
    "cas-20": "台子/Meme",
    "挖矿": "挖矿",
    "打新": "打新",
}


def now_cst() -> datetime:
    return datetime.now(CST)


def norm_handle(h: str) -> str:
    s = str(h or "").strip()
    m = re.search(r"(?:x|twitter)\.com/([A-Za-z0-9_]{1,15})", s, re.I)
    if m:
        s = m.group(1)
    return s.lstrip("@").strip()


def slugify(handle: str, name: str = "") -> str:
    base = norm_handle(handle).lower() or name.lower()
    slug = re.sub(r"[^a-z0-9]+", "-", base).strip("-")
    return slug or "unknown-proj"


def existing_index(data: dict) -> tuple[set[str], set[str]]:
    ids, handles = set(), set()
    for c in data.get("candidates") or []:
        if not isinstance(c, dict):
            continue
        if isinstance(c.get("id"), str):
            ids.add(c["id"].lower())
        for h in (c.get("handle"), c.get("twitter"), (c.get("links") or {}).get("x"), (c.get("links") or {}).get("twitter")):
            nh = norm_handle(h)
            if nh:
                handles.add(nh.lower())
    return ids, handles


def shard_list(items: list, start: int, n: int) -> tuple[list, int, bool]:
    if not items or n <= 0:
        return [], start, False
    L = len(items)
    start = start % L
    out = []
    i = start
    wrap = False
    for _ in range(min(n, L)):
        out.append(items[i])
        i = (i + 1) % L
        if i == 0:
            wrap = True
    return out, i, wrap


def ds_call(messages: list[dict], *, model: str = "deepseek-flash", thinking: bool = True, json_mode: bool = False, max_tokens: int = 8192) -> tuple[str, dict]:
    key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not key:
        raise RuntimeError("DEEPSEEK_API_KEY is not set")
    body: dict = {
        "model": model,
        "messages": messages,
        "temperature": 0.2,
        "max_tokens": max_tokens,
        "thinking": {"type": "enabled" if thinking else "disabled"},
    }
    if json_mode and not thinking:
        body["response_format"] = {"type": "json_object"}
    req = urllib.request.Request(
        "https://api.deepseek.com/chat/completions",
        data=json.dumps(body).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    choice = data["choices"][0]
    msg = choice["message"]
    content = (msg.get("content") or "").strip()
    meta_info = {
        "model": model,
        "thinking": thinking,
        "finish_reason": choice.get("finish_reason"),
        "usage": data.get("usage") or {},
    }
    return content, meta_info


def extract_json_obj(text: str) -> dict | None:
    t = (text or "").strip()
    if not t:
        return None
    if t.startswith("```"):
        t = re.sub(r"^```(?:json)?\s*", "", t)
        t = re.sub(r"\s*```$", "", t)
    try:
        obj = json.loads(t)
        return obj if isinstance(obj, dict) else {"decisions": obj}
    except Exception:
        pass
    m = re.search(r"(\{[\s\S]*\})", t)
    if m:
        try:
            obj = json.loads(m.group(1))
            return obj if isinstance(obj, dict) else {"decisions": obj}
        except Exception:
            pass
    return None


def screen_batch_with_ds(rule_text: str, handles: list[str], info_text: str, tweets_text: str) -> tuple[list[dict], list[str]]:
    system_prompt = (
        f"{rule_text}\n\n"
        "你是极早期加密打新雷达筛选器。严格遵守上方 ADMISSION_RULE 原文筛选以下未知账号。\n"
        "只输出合法 JSON 对象：{\"decisions\": [ ... ]}，不要 markdown，不要解释。\n"
        "每个账号一条记录，字段：\n"
        "handle(\"@xxx\"), status(\"admit\"|\"watch\"|\"reject\"), reason(\"一句中文理由\"),\n"
        "name(\"项目名称\"), category(\"打新\"|\"挖矿\"|\"台子/Meme\"|\"GO盘\"|\"LayerZero\"|\"Elysium 生态\"|\"Tape/电路\"|\"GIWA\"|\"DogeEVM\"),\n"
        "chain(\"链名或空\"), focus(false), lzVerified(false),\n"
        "scores({\"early\":0-100,\"actionable\":0-100,\"novelty\":0-100,\"risk\":0-100,\"overall\":0-100}),\n"
        "highlights([最多3条短中文]), drawbacks([最多3条短中文]), summary(\"<=60字中文\"), blurb(\"<=60字中文\"), whatsNew(\"<=60字中文\"),\n"
        "website(\"官网URL或空\"), isLe2h(false), launchWindow(\"若官号确认≤2h开盘写时间如 17:30 CST，否则空\").\n"
        "补充铁律：\n"
        "- 极早期纯视频/图片预热官号必收：若官号推文极少（如 tw<=10）、低关注（fwing<=10）、有独立官网或项目定位且发布了预告视频/图片（标有 media=video 或 media=photo，特别是高浏览/高互动或 Discord `#alpha-1` / 聪明号捕获的极早期项目），即使正文仅短链或 emoji 无文字“soon”，仍按极早期官号预告予以 admit 收录（不可因“无文字内容”放入 watch）；\n"
        "- BNB Chain CAS20 / BEP-702 / BEP-703 生态极早期发射台（launchpad）、meme pad 及合规资产/代币首发项目（如 @buisb_ai 类型），只要官号处于极早期且仍可参与/未正式开盘，均予以 admit 收录（发射台入「台子/Meme」，具体资产/代币首发入「打新」）；纯新闻科普解读 CAS20 标准的媒体/KOL 号不收；\n"
        "- focus 一律 false（除非 squeekchain / 仓鼠实体 PoW 玩具链）；\n"
        "- Elysium 仅明确 On testnet 或 Announced 具体部署才入「Elysium 生态」，perpme/branchpoint/outrive 硬排除；\n"
        "- 自称 LayerZero 未核验则 lzVerified=false 且进「台子/Meme」；\n"
        "- 股票/行情类撞名 Tape 不进「Tape/电路」。"
    )
    user_prompt = (
        f"待审账号 ({len(handles)} 个): {', '.join('@' + h for h in handles)}\n\n"
        f"=== 账号资料 ===\n{info_text}\n\n"
        f"=== 官号时间线与线索 ===\n{tweets_text}"
    )
    messages = [{"role": "system", "content": system_prompt}, {"role": "user", "content": user_prompt}]
    notes: list[str] = []

    # Try 1: deepseek-flash with thinking enabled
    try:
        content, meta = ds_call(messages, model="deepseek-flash", thinking=True, max_tokens=8192)
        obj = extract_json_obj(content)
        if obj and isinstance(obj.get("decisions"), list):
            notes.append(f"deepseek-flash(thinking=True) ok n={len(obj['decisions'])}")
            return obj["decisions"], notes
        notes.append(f"flash(thinking=True) empty/unparsed (finish={meta.get('finish_reason')}) -> fallback json_object")
    except Exception as exc:
        notes.append(f"flash(thinking=True) err ({str(exc)[:100]}) -> fallback json_object")

    # Try 2: deepseek-flash with thinking disabled + strict json_object
    try:
        content, meta = ds_call(messages, model="deepseek-flash", thinking=False, json_mode=True, max_tokens=6144)
        obj = extract_json_obj(content)
        if obj and isinstance(obj.get("decisions"), list):
            notes.append(f"deepseek-flash(thinking=False,json_object) ok n={len(obj['decisions'])}")
            return obj["decisions"], notes
        notes.append(f"flash(json_object) unparsed (finish={meta.get('finish_reason')})")
    except Exception as exc:
        notes.append(f"flash(json_object) err ({str(exc)[:100]})")

    # Try 3: deepseek-chat failover
    content, meta = ds_call(messages, model="deepseek-chat", thinking=False, json_mode=True, max_tokens=6144)
    obj = extract_json_obj(content)
    if obj and isinstance(obj.get("decisions"), list):
        notes.append(f"deepseek-chat failover ok n={len(obj['decisions'])}")
        return obj["decisions"], notes
    raise RuntimeError("All DeepSeek attempts failed: " + "; ".join(notes))


def smart_follow_diff(client: gx.GetXAPIClient, known_handles: set[str]) -> tuple[list[dict], dict]:
    """Windows-safe Smart-Follow diff seeded from GitHub follow_graph/snapshot.json (18 calls / $0.018)."""
    if SMART_SNAP_FILE.is_file():
        snap = json.loads(SMART_SNAP_FILE.read_text(encoding="utf-8"))
    else:
        try:
            r = requests.get(f"https://raw.githubusercontent.com/{REPO_SLUG}/main/follow_graph/snapshot.json", timeout=15)
            snap = r.json() if r.ok else {"smart": {}}
        except Exception:
            snap = {"smart": {}}
    smart_map = snap.setdefault("smart", {})
    new_hits: list[dict] = []
    seen_new: set[str] = set()
    errs = 0
    calls = 0

    for tracker in SMART_TRACKERS:
        try:
            resp = client._request(
                "GET",
                "/twitter/user/following",
                params={"userName": tracker},
                cost=gx.COST_STANDARD,
                label=f"smart_{tracker}",
            )
            calls += 1
            lst = resp.get("following") or resp.get("followings") or resp.get("users") or resp.get("data") or []
            if isinstance(lst, dict):
                lst = lst.get("following") or lst.get("followings") or lst.get("users") or []
            cur_handles: list[str] = []
            old_set = {str(x).lower() for x in (smart_map.get(tracker) or [])}
            for u in lst:
                if not isinstance(u, dict):
                    continue
                un = norm_handle(u.get("userName") or u.get("username") or u.get("screen_name") or "")
                if not un:
                    continue
                unl = un.lower()
                cur_handles.append(unl)
                if old_set and unl not in old_set and unl not in known_handles and unl not in seen_new:
                    seen_new.add(unl)
                    new_hits.append({
                        "handle": "@" + un,
                        "tracker": tracker,
                        "followers": int(u.get("followers") or u.get("followers_count") or 0),
                        "bio": (u.get("description") or u.get("bio") or "")[:200],
                    })
            if cur_handles:
                smart_map[tracker] = sorted(old_set | set(cur_handles))
        except Exception:
            errs += 1

    snap["updatedAt"] = now_cst().strftime("%Y-%m-%d %H:%M CST")
    SMART_SNAP_FILE.write_text(json.dumps(snap, ensure_ascii=False), encoding="utf-8")
    return new_hits, {"calls": calls, "newHits": len(new_hits), "errors": errs}


def _evm_rpc_try(chain: str, method: str, params: list) -> str | None:
    for url in EVM_RPCS.get(chain, []):
        try:
            r = requests.post(url, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout=6)
            if r.ok:
                j = r.json()
                if "result" in j and not j.get("error"):
                    return j["result"]
        except Exception:
            continue
    return None


def _probe_evm_contract(chain: str, addr: str) -> dict:
    if chain not in EVM_RPCS or not isinstance(addr, str) or not addr.startswith("0x") or len(addr) != 42:
        return {"ok": False}
    code = _evm_rpc_try(chain, "eth_getCode", [addr, "latest"])
    if code is None:
        return {"ok": False}
    has_code = bool(code and code not in ("0x", "0x0"))
    if not has_code:
        return {"ok": True, "codePresent": False, "totalSupply": None}
    sup_hex = _evm_rpc_try(chain, "eth_call", [{"to": addr, "data": "0x18160ddd"}, "latest"])
    sup = None
    if sup_hex and sup_hex != "0x":
        try:
            v = int(sup_hex, 16)
            if v < 10**12:
                sup = v
        except Exception:
            pass
    return {"ok": True, "codePresent": True, "totalSupply": sup}


def run_onchain_and_le2h_check(data: dict, admitted_cards: list[dict], now: datetime) -> dict:
    """Soft EVM mint probe + ≤2h launch window detector (Windows-safe, zero tzdata dep)."""
    opened: list[str] = []
    checked = 0
    for c in data.get("candidates") or []:
        if not isinstance(c, dict):
            continue
        oc = c.get("onchain")
        if not isinstance(oc, dict) or not oc.get("contract"):
            continue
        chain = str(oc.get("chainId") or "").lower()
        if chain not in EVM_RPCS:
            continue
        prev_st = oc.get("mintStatus")
        if prev_st == "sold_out":
            continue
        checked += 1
        if checked > 20:
            break
        res = _probe_evm_contract(chain, oc["contract"])
        oc["lastCheckedAt"] = now.isoformat()
        if not res.get("ok"):
            continue
        sup = res.get("totalSupply")
        if sup is not None:
            oc["totalSupply"] = sup
            oc["minted"] = sup
        max_s = oc.get("maxSupply")
        if not res.get("codePresent"):
            new_st = "not_open" if prev_st in ("unknown", "not_open", None) else prev_st
        elif sup is None:
            new_st = "open" if prev_st in ("unknown", "not_open", None) else prev_st
        elif max_s is not None and sup >= int(max_s):
            new_st = "sold_out"
        elif sup > 0:
            new_st = "open"
        else:
            new_st = "not_open" if prev_st == "not_open" else "open"
        oc["mintStatus"] = new_st
        if prev_st in ("unknown", "not_open", None) and new_st == "open":
            opened.append(f"{c.get('name')} ({c.get('handle')})")

    le2h_hits: list[str] = []
    for c in admitted_cards:
        sch = c.get("schedule") or {}
        if sch.get("le2h") is True:
            le2h_hits.append(f"{c.get('name')} ({c.get('handle')}) · {sch.get('window') or '≤2h'}")
    for c in data.get("candidates") or []:
        if not isinstance(c, dict):
            continue
        sch = c.get("schedule")
        if not isinstance(sch, dict):
            continue
        st_str = str(sch.get("startCST") or sch.get("start") or "")
        if not st_str:
            continue
        try:
            dt = datetime.fromisoformat(st_str.replace(" CST", "+08:00").replace(" ", "T"))
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=CST)
            delta_min = (dt - now).total_seconds() / 60.0
            if 0 <= delta_min <= 120:
                sch["le2h"] = True
                le2h_hits.append(f"{c.get('name')} ({c.get('handle')}) · {int(delta_min)}m 后开盘")
        except Exception:
            pass
    return {"checked": checked, "openedOnchain": opened, "le2hHits": sorted(set(le2h_hits))}


def send_telegram_alert(round_n: int, admitted_cards: list[dict], le2h_hits: list[str], opened_onchain: list[str], watch_list: list[str] | None = None) -> tuple[bool, str]:
    """Send TG push on new admitted cards, ≤2h alerts, on-chain opens, or watch discoveries (with 3x retry)."""
    if not (admitted_cards or le2h_hits or opened_onchain or watch_list):
        return False, "quiet (no new admits / watch / le2h / opens)"
    if not TG_NOTIFY_CFG.is_file():
        return False, "notify_config.json missing"
    try:
        cfg = json.loads(TG_NOTIFY_CFG.read_text(encoding="utf-8"))
        if not cfg.get("enabled") or not cfg.get("botToken") or not cfg.get("chatId"):
            return False, "TG disabled or credentials unset"
        lines = [f"🎯 [早期打新雷达 R{round_n}]"]
        if admitted_cards:
            lines.append(f"✨ 新收录 {len(admitted_cards)} 张：")
            for c in admitted_cards:
                web = (c.get("links") or {}).get("website") or ""
                web_s = f" | 官网：{web}" if web else ""
                lines.append(
                    f"• {c['name']} ({c['handle']} · {c['category']} · {c['scores']['overall']}分)\n"
                    f"  理由：{c['statusNote']}\n"
                    f"  X：{(c.get('links') or {}).get('x')}{web_s}"
                )
        if watch_list:
            lines.append(f"👀 观察名单 {len(watch_list)} 个：\n" + "\n".join(f"• {x}" for x in watch_list[:5]))
        if le2h_hits:
            lines.append("⏰ ≤2h 开盘提醒：\n" + "\n".join(f"• {x}" for x in le2h_hits[:5]))
        if opened_onchain:
            lines.append("🟢 链上合约刚开放 Mint：\n" + "\n".join(f"• {x}" for x in opened_onchain[:5]))
        lines.append("面板：https://reboot7454.github.io/early-scout/")
        payload = {"chat_id": cfg["chatId"], "text": "\n".join(lines), "disable_web_page_preview": True}
        last_err = ""
        for attempt in range(3):
            try:
                r = requests.post(
                    f"https://api.telegram.org/bot{cfg['botToken']}/sendMessage",
                    json=payload,
                    headers={"Connection": "close"},
                    timeout=12,
                )
                if r.ok:
                    return True, "sent"
                last_err = f"HTTP {r.status_code}"
            except Exception as exc:
                last_err = str(exc)[:120]
            if attempt < 2:
                time.sleep(1.5)
        return False, last_err
    except Exception as exc:
        return False, str(exc)[:120]


def fetch_onchain_leads(known_handles: set[str]) -> list[dict]:
    """Cross-feed local 8788 (BSC), 8789 (XLayer/Ink/Base/BSC/ETH/Robin), and multichain queue."""
    leads: list[dict] = []
    seen_low: set[str] = set()
    noise = {"four_meme_", "fourdotmemezh", "flapdotsh", "xlayerofficial", "okx", "inkonchain", "github", "openzeppelin", "uniswap", "pancakeswap"}

    def _add_handles(blob: str, src: str, title: str) -> int:
        added = 0
        for m in re.findall(r"(?:x|twitter)\.com/([A-Za-z0-9_]{1,15})", blob, re.I):
            hl = m.lower()
            if hl in {"home", "explore", "search", "intent", "share", "i", "status"}:
                continue
            if hl not in known_handles and hl not in noise and hl not in seen_low:
                seen_low.add(hl)
                leads.append({"handle": m, "source": src, "title": title})
                added += 1
        return added

    # 1) 8788 Flap/Four.meme dashboard
    try:
        with urllib.request.urlopen("http://127.0.0.1:8788/api/feed", timeout=3) as resp:
            feed = json.loads(resp.read().decode("utf-8"))
        for it in feed.get("items") or []:
            if it.get("category") not in ("openfour_presets", "vault_template", "flap_apps", "protocol_changes"):
                continue
            blob = f"{it.get('title','')} {it.get('what','')} {it.get('website','')} {it.get('link','')}"
            _add_handles(blob, f"BSC_OnChain:{it.get('id')}", str(it.get("title") or ""))
    except Exception:
        pass

    # 2) 8789 On-chain Mint Radar + shared queue from multichain-launchpad-radar
    extra_records: list[dict] = []
    try:
        with urllib.request.urlopen("http://127.0.0.1:8789/api/status", timeout=3) as resp:
            st89 = json.loads(resp.read().decode("utf-8"))
        for a in st89.get("alerts") or []:
            if isinstance(a, dict):
                extra_records.append({
                    "source": f"8789:{a.get('chain','')}",
                    "title": f"[{a.get('chain','')}] {a.get('title','')}",
                    "twitter": a.get("twitter") or "",
                    "website": a.get("website") or "",
                    "what": a.get("what_is_it") or "",
                })
    except Exception:
        pass
    q_path = ROOT.parent / "_onchain_radar_leads.json"
    if q_path.is_file():
        try:
            q_items = json.loads(q_path.read_text(encoding="utf-8"))
            if isinstance(q_items, list):
                extra_records.extend(x for x in q_items if isinstance(x, dict))
        except Exception:
            pass

    site_probes = 0
    for rec in extra_records:
        src = str(rec.get("source") or "OnchainRadar")
        title = str(rec.get("title") or "")
        blob = f"{title} {rec.get('twitter','')} {rec.get('website','')} {rec.get('what','')}"
        cnt = _add_handles(blob, src, title)
        site = str(rec.get("website") or "").strip()
        if cnt == 0 and site.startswith("http") and site_probes < 4:
            site_probes += 1
            try:
                req = urllib.request.Request(site, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=2.5) as r:
                    html_txt = r.read(65536).decode("utf-8", "ignore")
                _add_handles(html_txt, src, title)
            except Exception:
                pass
    return leads


def sync_docs_panel(root: Path) -> tuple[int, int, int, list[str]]:
    src = root / "data.json"
    dst = root / "docs" / "data.json"
    dst.parent.mkdir(parents=True, exist_ok=True)
    d = json.loads(src.read_text(encoding="utf-8"))
    cands = d.get("candidates") or []
    rounds = sorted({c.get("round") for c in cands if isinstance(c.get("round"), int)})
    keep = set(rounds[-120:]) if rounds else set()
    focus = set((d.get("meta") or {}).get("focusIds") or [])
    force = set((d.get("meta") or {}).get("forcePanelIds") or [])
    today = now_cst().strftime("%Y-%m-%d")

    def keep_card(c):
        if c.get("round") in keep or c.get("id") in focus or c.get("id") in force:
            return True
        if c.get("focus") is True or c.get("newThisRound"):
            return True
        sch = c.get("schedule")
        if isinstance(sch, dict) and sch.get("le2h") is True:
            return True
        lc = str(c.get("lastChecked") or "")
        st = (c.get("status") or "").lower()
        if st == "live" and today in lc and isinstance(sch, dict) and str(sch.get("status") or "").upper() == "LIVE":
            return True
        return False

    slim = [c for c in cands if keep_card(c)]
    meta = dict(d.get("meta") or {})
    r = meta.get("round") or (rounds[-1] if rounds else 0)

    for k in list(meta):
        m = re.match(r"round(\d+)Added$", k)
        if m and isinstance(r, int) and int(m.group(1)) < r - 30:
            meta.pop(k, None)

    new = [x for x in (meta.get("newThisRound") or []) if isinstance(x, str)] if "newThisRound" in meta else []
    meta["roundNAdded"] = new
    meta["newThisRound"] = new
    meta["round"] = r
    want = set(new)
    for c in slim:
        if c.get("id") in want:
            c["newThisRound"] = True
        elif c.get("newThisRound") is True:
            c["newThisRound"] = False
    docs = {"meta": meta, "candidates": slim}
    for k, v in d.items():
        if k not in ("meta", "candidates"):
            docs[k] = v
    dst.write_text(json.dumps(docs, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return len(slim), dst.stat().st_size, int(r), new


def probe_soft_debt() -> dict[str, int | str]:
    res = {}
    for name, url in [
        ("canton", "https://www.canton.network/"),
        ("glaze", "https://glazecorp.io/"),
        ("tokenworks", "https://playground.token.works/"),
    ]:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=6) as r:
                res[name] = r.status
        except urllib.error.HTTPError as e:
            res[name] = e.code
        except Exception:
            res[name] = "err"
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work-dir", default="", help="External temp dir for raw round artifacts (not committed)")
    ap.add_argument("--max-candidates", type=int, default=24, help="Target live unknown keyword candidates to actually send to DeepSeek")
    ap.add_argument("--discord-json", default="", help="Optional Discord extracted cards JSON path")
    ap.add_argument("--reuse-raw", default="", help="Optional existing getxapi_raw.json path to avoid re-fetching search calls")
    ap.add_argument("--sync-first", action="store_true", help="Pull latest data.json from GitHub HEAD before running")
    ap.add_argument("--push", action="store_true", help="Push data.json, docs/data.json, RESULT, and script to GitHub HEAD")
    ap.add_argument("--dry-run-write", action="store_true", help="Do not modify data.json/docs/data.json")
    args = ap.parse_args()

    load_local_secrets()
    parent_sha = github_sync_first(ROOT) if (args.sync_first or args.push) else ""

    data_path = ROOT / "data.json"
    data = json.loads(data_path.read_text(encoding="utf-8"))
    meta = data.setdefault("meta", {})
    prev_round = int(meta.get("round") or 0)
    round_n = prev_round + 1
    now = now_cst()
    now_str = now.strftime("%Y-%m-%d %H:%M CST")

    work_dir = Path(args.work_dir) if args.work_dir else (ROOT.parent / f"_early_scout_r{round_n}_tmp")
    work_dir.mkdir(parents=True, exist_ok=True)

    client = gx.GetXAPIClient()
    me0 = client.account_me()
    bal_before = me0.get("balance_total")

    known_ids, known_handles = existing_index(data)
    raw_store: dict[str, dict] = {}
    seen_watch_handles: set[str] = set()
    read_stats: dict[str, int] = {"uf_batches": 0, "must_batches": 0, "thin_batches": 0, "kw_thin": 0, "kw_core": 0, "mentions": 0}
    errors: list[str] = []

    def batch_search(handles: list[str], prefix: str, lane_tag: str, batch_size: int = 12) -> list[dict]:
        collected = []
        clean = [h for h in handles if h and h.lower() not in seen_watch_handles]
        for h in clean:
            seen_watch_handles.add(h.lower())
        batches = gx.from_query(clean, qlen_max=450)
        # further split oversized queries by handle count cap
        final_qs = []
        for idx in range(0, len(clean), batch_size):
            sub = clean[idx:idx + batch_size]
            final_qs.extend(gx.from_query(sub, qlen_max=450))
        for i, q in enumerate(final_qs):
            qid = f"{prefix}_{i}"
            try:
                resp = client.advanced_search(q, product="Latest", label=qid)
                raw_store[qid] = {"lane": lane_tag, "resp": resp}
                collected.extend(gx.tweets_from_response(resp))
            except Exception as exc:
                raw_store[qid] = {"lane": lane_tag, "resp": {"_error": str(exc)[:160]}}
                errors.append(f"{qid}: {str(exc)[:120]}")
        return collected

    raw_file = work_dir / "getxapi_raw.json"
    if args.reuse_raw and Path(args.reuse_raw).is_file():
        raw_store = json.loads(Path(args.reuse_raw).read_text(encoding="utf-8"))
        if Path(args.reuse_raw).resolve() != raw_file.resolve():
            raw_file.write_text(json.dumps(raw_store, ensure_ascii=False), encoding="utf-8")
        uf_tweets, thin_tweets, must_tweets = [], [], []
        for qid, obj in raw_store.items():
            resp = (obj or {}).get("resp") if isinstance(obj, dict) else {}
            tws = gx.tweets_from_response(resp) if isinstance(resp, dict) and not resp.get("_error") else []
            if qid.startswith("uf_"):
                uf_tweets.extend(tws)
            elif qid.startswith("thinWatch_"):
                thin_tweets.extend(tws)
            elif qid.startswith("must_"):
                must_tweets.extend(tws)
        uf = [norm_handle(x) for x in (meta.get("userFollowWatch") or {}).get("accounts") or []]
        uf_cursor_prev = meta.get(f"ufCursorR{prev_round}") or meta.get("ufCursor") or {}
        uf_start = int(uf_cursor_prev.get("next") or 0)
        uf_shard, uf_next, uf_wrap = shard_list(uf, uf_start, 50)
        mentions_this = list(meta.get("mentionsNext") or ["Starknet", "Tape/电路", "GIWA"])
        mentions_rest = list(meta.get("mentionsNextRest") or ["打新"])
        lane_reads = {k.replace("kwthin_", "").replace("kwcore_", "kwCore_"): True for k in raw_store if k.startswith(("kwthin_", "kwcore_"))}
    else:
        # 1. UF Shard (50 accounts batched into ~4 calls instead of 50 serial calls!)
        uf = [norm_handle(x) for x in (meta.get("userFollowWatch") or {}).get("accounts") or []]
        uf_cursor_prev = meta.get(f"ufCursorR{prev_round}") or meta.get("ufCursor") or {}
        uf_start = int(uf_cursor_prev.get("next") or 0)
        uf_shard, uf_next, uf_wrap = shard_list(uf, uf_start, 50)
        uf_tweets = batch_search(uf_shard, "uf", "userFollowWatch", batch_size=14)
        read_stats["uf_batches"] = sum(1 for k in raw_store if k.startswith("uf_"))

        # 2. Must Watch + All Thin Watches batched (keeping huge accounts small-batched)
        must_tweets = batch_search(MUST_HANDLES, "must", "mustWatch", batch_size=6)
        read_stats["must_batches"] = sum(1 for k in raw_store if k.startswith("must_"))

        thin_list: list[str] = []
        for key, _ in THIN_WATCH_KEYS:
            for h in (meta.get(key) or {}).get("accounts") or []:
                nh = norm_handle(h)
                if nh and nh.lower() not in seen_watch_handles:
                    thin_list.append(nh)
        thin_tweets = batch_search(thin_list, "thinWatch", "thinWatch", batch_size=14)
        read_stats["thin_batches"] = sum(1 for k in raw_store if k.startswith("thinWatch_"))

        # 3. 6 Thin-Lane Independent Keywords (equal effort, -is:retweet)
        lane_reads: dict[str, bool] = {}
        for lane, q in KW_THIN_IMPROVED.items():
            qid = f"kwthin_{lane}"
            try:
                resp = client.advanced_search(q, product="Latest", label=qid)
                raw_store[qid] = {"lane": lane, "resp": resp}
                lane_reads[lane] = True
                read_stats["kw_thin"] += 1
            except Exception as exc:
                raw_store[qid] = {"lane": lane, "resp": {"_error": str(exc)[:160]}}
                lane_reads[lane] = False
                errors.append(f"{qid}: {str(exc)[:120]}")

        # 4. All 5 Core-Lane Keywords (-is:retweet)
        for lane, q in KW_CORE_IMPROVED.items():
            qid = f"kwcore_{lane}"
            try:
                resp = client.advanced_search(q, product="Latest", label=qid)
                raw_store[qid] = {"lane": lane, "resp": resp}
                lane_reads[f"kwCore_{lane}"] = True
                read_stats["kw_core"] += 1
            except Exception as exc:
                raw_store[qid] = {"lane": lane, "resp": {"_error": str(exc)[:160]}}
                lane_reads[f"kwCore_{lane}"] = False
                errors.append(f"{qid}: {str(exc)[:120]}")

        # 5. Rotated Mentions (thin + core)
        mentions_this = list(meta.get("mentionsNext") or ["Starknet", "Tape/电路", "GIWA"])
        mentions_rest = list(meta.get("mentionsNextRest") or ["打新"])
        for lane in mentions_this[:3] + mentions_rest[:1]:
            prim = (MENTION_OFFICIAL.get(lane) or ["Starknet"])[0]
            qid = f"men_{lane}"
            q = f"@{prim} (mint OR launch OR testnet OR soon OR live) -is:retweet"
            try:
                resp = client.advanced_search(q, product="Latest", label=qid)
                raw_store[qid] = {"lane": lane, "resp": resp}
                read_stats["mentions"] += 1
            except Exception as exc:
                raw_store[qid] = {"lane": lane, "resp": {"_error": str(exc)[:160]}}
                errors.append(f"{qid}: {str(exc)[:120]}")

        # Save raw keyword file
        raw_file.write_text(json.dumps(raw_store, ensure_ascii=False), encoding="utf-8")

    prom_cmd = [
        sys.executable,
        str(HERE / "promote_keyword_candidates.py"),
        "--round-dir", str(work_dir),
        "--raw", str(raw_file),
        "--library", str(data_path),
        "--tiers", "ABCDE",
        "--max", "0",
    ]
    prom_res = subprocess.run(prom_cmd, capture_output=True, text=True, check=False)
    prom_json = work_dir / "keyword_promoted.json"
    prom_data = json.loads(prom_json.read_text(encoding="utf-8")) if prom_json.exists() else {}
    promoted = prom_data.get("promoted") or []

    # Pre-filter well-known L1s / exchanges / news / media before burning candidate slots
    non_project_skip = {
        "ethereum", "solana", "suinetwork", "zcash", "aztecnetwork", "algorand",
        "bsc_daily", "solanafloor", "coinstoreexc", "ama_protocol", "primordialaa",
        "trujista", "defi_just", "bitcoinfrogs", "ainftcom", "route2fi", "no",
    }

    smart_hits, smart_stats = smart_follow_diff(client, known_handles)
    read_stats["smart_follows"] = smart_stats["calls"]

    # Bucket A: SmartFollow + Discord + BSC OnChain (isolated quota so they NEVER crowd out keyword lanes!)
    bucket_non_kw: dict[str, dict] = {}
    for sh in smart_hits:
        nh = norm_handle(sh["handle"])
        hl = nh.lower()
        if nh and hl not in known_handles and hl not in non_project_skip:
            bucket_non_kw[hl] = {
                "handle": "@" + nh,
                "source": f"SmartFollow(@{sh['tracker']})",
                "evidence": [sh.get("bio") or ""],
                "bucket": "non_kw",
            }

    dc_path = Path(args.discord_json) if args.discord_json else (ROOT.parent / "_discord_peek_latest.json")
    dc_added = 0
    if dc_path.is_file():
        try:
            dc_items = json.loads(dc_path.read_text(encoding="utf-8-sig"))
            if isinstance(dc_items, dict):
                dc_items = dc_items.get("items") or dc_items.get("cards") or []
            for it in dc_items:
                if not isinstance(it, dict):
                    continue
                nh = norm_handle(it.get("handle") or it.get("xUrl") or "")
                if not nh:
                    continue
                hl = nh.lower()
                if hl in known_handles or hl in bucket_non_kw or hl in non_project_skip:
                    continue
                fol_str = re.sub(r"[^0-9]", "", str(it.get("followers") or "0"))
                fol_dc = int(fol_str) if fol_str else 0
                if fol_dc > 20000:
                    continue
                bucket_non_kw[hl] = {
                    "handle": "@" + nh,
                    "source": f"Discord({it.get('channel') or '#alpha-1'})",
                    "evidence": [str(it.get("description") or "")[:200]],
                    "bucket": "non_kw",
                }
                dc_added += 1
        except Exception as exc:
            errors.append(f"discord_json: {str(exc)[:100]}")
    read_stats["discord_leads"] = dc_added

    for oc in fetch_onchain_leads(known_handles):
        hl = oc["handle"].lower()
        if hl not in bucket_non_kw and hl not in known_handles and hl not in non_project_skip:
            bucket_non_kw[hl] = {"handle": "@" + oc["handle"], "source": oc["source"], "evidence": [str(oc.get("title") or "")], "bucket": "non_kw"}

    # Bucket B: Keyword Promoted (high-signal Tiers A/B/E + SnippetRef first, then Tier C/D, preserving lane round-robin!)
    bucket_kw: dict[str, dict] = {}
    kw_strong = [p for p in promoted if str(p.get("tier") or "") in ("A", "B", "E")]
    kw_weak = [p for p in promoted if str(p.get("tier") or "") not in ("A", "B", "E")]
    for p in kw_strong:
        nh = norm_handle(p["handle"])
        hl = nh.lower()
        if nh and hl not in known_handles and hl not in bucket_non_kw and hl not in bucket_kw and hl not in non_project_skip:
            bucket_kw[hl] = {
                "handle": "@" + nh,
                "source": f"KW_Tier{p.get('tier')}({','.join(p.get('lanes', []))})",
                "evidence": p.get("evidence") or [],
                "bucket": "kw",
            }
    for p in promoted:
        for snip in p.get("snippets") or []:
            for mh in re.findall(r"@([A-Za-z0-9_]{3,15})", snip):
                hl = mh.lower()
                if hl not in known_handles and hl not in bucket_non_kw and hl not in bucket_kw and hl not in non_project_skip:
                    bucket_kw[hl] = {
                        "handle": "@" + mh,
                        "source": f"SnippetRef({p['handle']})",
                        "evidence": [snip[:200]],
                        "bucket": "kw",
                    }
    for p in kw_weak:
        nh = norm_handle(p["handle"])
        hl = nh.lower()
        if nh and hl not in known_handles and hl not in bucket_non_kw and hl not in bucket_kw and hl not in non_project_skip:
            bucket_kw[hl] = {
                "handle": "@" + nh,
                "source": f"KW_Tier{p.get('tier')}({','.join(p.get('lanes', []))})",
                "evidence": p.get("evidence") or [],
                "bucket": "kw",
            }
    for tw in uf_tweets + thin_tweets + must_tweets:
        txt = tw.get("text") or ""
        for m in re.findall(r"(?:x|twitter)\.com/([A-Za-z0-9_]{1,15})", txt, re.I):
            hl = m.lower()
            if hl not in known_handles and hl not in bucket_non_kw and hl not in bucket_kw and hl not in non_project_skip and hl not in {"i", "intent", "home", "search"}:
                bucket_kw[hl] = {
                    "handle": "@" + m,
                    "source": f"WatchLink(@{tw.get('handle')})",
                    "evidence": [txt[:200]],
                    "bucket": "kw",
                }

    cand_sources = {**bucket_non_kw, **bucket_kw}

    # 6. Enrich & Filter BEFORE counting against quota (guarantees live DeepSeek slots are NOT wasted on >60k / old personal accounts)
    review_info: dict[str, dict] = {}
    review_tweets: dict[str, dict] = {}
    live_targets: list[str] = []
    live_non_kw: list[str] = []
    live_kw: list[str] = []
    skipped_404: list[str] = []
    skipped_big: list[str] = []
    skipped_old_personal: list[str] = []
    probed_keys: list[str] = []
    project_bio_re = re.compile(r"\b(mint|launch|launchpad|protocol|chain|nft|dex|token|evm|pow|miner|mining|pad|defi|agent|zk|rollup|l1|l2|waitlist|whitelist|cas20|cas-20|rwa|stablecoin|bep-?702|bep-?703|compliant asset|bnbchain|bsc)\b|发币|挖矿|打新|协议|官号", re.I)

    def _probe_bucket(bucket_dict: dict[str, dict], live_cap: int, probe_cap: int, out_live: list[str]) -> None:
        probed = 0
        for k, entry in bucket_dict.items():
            if len(out_live) >= live_cap or probed >= probe_cap:
                break
            probed += 1
            probed_keys.append(k)
            h = norm_handle(entry["handle"])
            try:
                ui = client.user_info(h, label=f"cand_info_{h}")
                review_info[h] = ui
                uu = ui.get("data", ui) if isinstance(ui, dict) else {}
                if isinstance(uu, dict) and "user" in uu:
                    uu = uu["user"]
                if not uu or uu.get("unavailable") or ui.get("status") == "error":
                    skipped_404.append(h)
                    continue
                fol = int(uu.get("followers") or 0)
                if fol > 60000:
                    skipped_big.append(f"@{h}({fol})")
                    continue
                created_yr = 9999
                m_yr = re.match(r"(\d{4})", str(uu.get("createdAt") or ""))
                if m_yr:
                    created_yr = int(m_yr.group(1))
                tw_cnt = int(uu.get("tweets") or uu.get("statusesCount") or 0)
                bio_s = str(uu.get("description") or "")
                if created_yr < 2024 and tw_cnt > 5000 and not project_bio_re.search(bio_s):
                    skipped_old_personal.append(f"@{h}({created_yr})")
                    continue
                ut = client.user_tweets(h, label=f"cand_tw_{h}")
                review_tweets[h] = ut
                out_live.append(h)
                live_targets.append(h)
            except Exception as exc:
                review_info[h] = {"_error": str(exc)[:120]}
                skipped_404.append(h)

    _probe_bucket(bucket_non_kw, live_cap=10, probe_cap=18, out_live=live_non_kw)
    _probe_bucket(bucket_kw, live_cap=args.max_candidates, probe_cap=max(40, args.max_candidates * 2), out_live=live_kw)
    target_keys = [norm_handle(h).lower() for h in live_targets]
    sources_file = work_dir / "cand_sources.json"
    sources_file.write_text(
        json.dumps({cand_sources[k]["handle"]: cand_sources[k]["source"] for k in target_keys if k in cand_sources}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )

    (work_dir / "review_info.json").write_text(json.dumps(review_info, ensure_ascii=False), encoding="utf-8")
    (work_dir / "review_tweets.json").write_text(json.dumps(review_tweets, ensure_ascii=False), encoding="utf-8")

    # Build timeline text via repo's build_cand_timeline.py
    if live_targets:
        subprocess.run(
            [
                sys.executable,
                str(HERE / "build_cand_timeline.py"),
                "--round-dir", str(work_dir),
                "--tweets", str(work_dir / "review_tweets.json"),
                "--info", str(work_dir / "review_info.json"),
                "--sources", str(sources_file),
            ],
            capture_output=True, text=True, check=False,
        )

    info_txt = (work_dir / "cand_info.txt").read_text(encoding="utf-8") if (work_dir / "cand_info.txt").exists() else ""
    tweets_txt = (work_dir / "cand_tweets.txt").read_text(encoding="utf-8") if (work_dir / "cand_tweets.txt").exists() else ""
    rule_text = (ROOT / "ADMISSION_RULE.md").read_text(encoding="utf-8").strip()

    # Chunk DeepSeek calls (max 10 per chunk) so thinking/json never truncates
    all_decisions: list[dict] = []
    ds_notes: list[str] = []
    for i in range(0, len(live_targets), 10):
        chunk = live_targets[i:i + 10]
        decs, notes = screen_batch_with_ds(rule_text, chunk, info_txt, tweets_txt)
        all_decisions.extend(decs)
        ds_notes.extend(notes)

    # Save decisions for deterministic enforce_admission_after_ds.py audit
    ds_txt_lines = []
    for dec in all_decisions:
        h = "@" + norm_handle(dec.get("handle", ""))
        st = str(dec.get("status") or "watch").lower()
        cat = dec.get("category") or "打新"
        rsn = str(dec.get("reason") or "").replace("\n", " ")
        ds_txt_lines.append(f"{h} | {st} | {cat} | {rsn}")
    ds_out_path = work_dir / "ds_out.txt"
    ds_out_path.write_text("\n".join(ds_txt_lines) + "\n", encoding="utf-8")

    enforce_report = work_dir / "enforce_admission.json"
    if all_decisions:
        subprocess.run(
            [
                sys.executable,
                str(HERE / "enforce_admission_after_ds.py"),
                "--decisions", str(ds_out_path),
                "--evidence", str(work_dir / "review_info.json"),
                "--evidence", str(work_dir / "review_tweets.json"),
                "--library", str(data_path),
                "--report", str(enforce_report),
            ],
            capture_output=True, text=True, check=False,
        )
    enf_data = json.loads(enforce_report.read_text(encoding="utf-8")) if enforce_report.exists() else {}
    overrides = {norm_handle(r["handle"]).lower(): r for r in (enf_data.get("overrides") or [])}

    # Build normalized new candidate cards
    elysium_keep_out = {x.lower() for x in (meta.get("elysiumKeepOut") or [])}
    admitted_cards: list[dict] = []
    admitted_ids: list[str] = []
    watch_list: list[str] = []
    reject_list: list[str] = []

    for dec in all_decisions:
        h_clean = norm_handle(dec.get("handle", ""))
        hl = h_clean.lower()
        if not h_clean or hl in known_handles:
            continue
        st = str(dec.get("status") or "watch").lower()
        ov = overrides.get(hl)
        if ov:
            st = "admit"
            dec["reason"] = f"[机械兜底覆盖] {ov.get('result', '')} | 原判: {dec.get('reason', '')}"

        if st != "admit":
            label = f"@{h_clean}（{dec.get('reason', '')}）"
            if st == "watch":
                watch_list.append(label)
            else:
                reject_list.append(label)
            continue

        # Normalize category & enforce keep-out / infra rules
        raw_cat = str(dec.get("category") or "打新").strip()
        cat = raw_cat if raw_cat in VALID_CATEGORIES else CAT_MAP.get(raw_cat.lower(), "打新")
        name = str(dec.get("name") or h_clean).strip()
        if name.lower() in elysium_keep_out or hl in elysium_keep_out:
            cat = "台子/Meme"

        ui = review_info.get(h_clean) or {}
        uu = ui.get("data", ui) if isinstance(ui, dict) else {}
        if isinstance(uu, dict) and "user" in uu:
            uu = uu["user"]
        bio_l = str((uu.get("description") if isinstance(uu, dict) else "") or "").lower()
        if ("nft marketplace" in bio_l or "nft launchpad" in bio_l or "infrastructure" in bio_l) and "squeek" not in hl:
            watch_list.append(f"@{h_clean}（命中基础设施/Marketplace 规则兜底转 watch | DS原判: {dec.get('reason', '')}）")
            continue

        cid = slugify(h_clean, name)
        if cid in known_ids or cid in {c["id"] for c in admitted_cards}:
            cid = f"{cid}-r{round_n}"

        fol = int(uu.get("followers") or 0) if isinstance(uu, dict) else 0
        tw_cnt = int(uu.get("tweets") or uu.get("statusesCount") or 0) if isinstance(uu, dict) else 0

        sc = dec.get("scores") if isinstance(dec.get("scores"), dict) else {}
        norm_scores = {}
        for sk in ("early", "actionable", "novelty", "risk", "overall"):
            val = sc.get(sk, 65)
            try:
                v_int = int(round(float(val)))
                if v_int <= 10 and sk in sc and max(float(x) for x in sc.values() if isinstance(x, (int, float))) <= 10:
                    v_int *= 10
                norm_scores[sk] = max(0, min(100, v_int))
            except Exception:
                norm_scores[sk] = 65

        x_url = f"https://x.com/{h_clean}"
        links = {"x": x_url, "twitter": x_url}
        web = str(dec.get("website") or "").strip()
        if web.startswith("http"):
            links["website"] = web

        # Hard ban focus=True unless toy PoW squeekchain
        is_focus = "squeek" in hl
        card = {
            "id": cid,
            "name": name,
            "handle": "@" + h_clean,
            "twitter": "@" + h_clean,
            "focus": is_focus,
            "lzVerified": bool(dec.get("lzVerified")) if cat == "LayerZero" else False,
            "hasTwitter": True,
            "newThisRound": True,
            "round": round_n,
            "firstSeen": now_str,
            "addedAt": now_str,
            "lastChecked": now_str,
            "updatedAt": now_str,
            "source": cand_sources.get(hl, {}).get("source", f"R{round_n} ImprovedScout"),
            "chain": str(dec.get("chain") or ""),
            "category": cat,
            "zoneHint": cat,
            "status": "upcoming",
            "statusNote": str(dec.get("reason") or ""),
            "links": links,
            "followers": fol,
            "xFollowers": fol,
            "xTweets": tw_cnt,
            "scores": norm_scores,
            "tags": (["Elysium生态"] if cat == "Elysium 生态" else [cat]) + [f"R{round_n}-improved"],
            **({"ecosystem": "Elysium"} if cat == "Elysium 生态" else {}),
            "highlights": list(dec.get("highlights") or [])[:3],
            "drawbacks": list(dec.get("drawbacks") or [])[:3],
            "summary": str(dec.get("summary") or dec.get("reason") or ""),
            "blurb": str(dec.get("blurb") or dec.get("summary") or dec.get("reason") or ""),
            "whatsNew": str(dec.get("whatsNew") or dec.get("reason") or ""),
            "dsNote": f"R{round_n} ADMISSION_RULE+deepseek-flash+enforce_after_ds",
            **({"schedule": {"le2h": True, "window": str(dec.get("launchWindow") or "≤2h")}} if dec.get("isLe2h") else {}),
        }
        admitted_cards.append(card)
        admitted_ids.append(cid)
        known_ids.add(cid)
        known_handles.add(hl)

    soft_debt = probe_soft_debt()
    onchain_res = run_onchain_and_le2h_check(data, admitted_cards, now)
    me1 = client.account_me()
    bal_after = me1.get("balance_total")

    # Rotate mentionsNext & silentNext
    thin_cycle = ["Tape/电路", "GIWA", "DogeEVM", "LayerZero", "BTC", "Starknet"]
    try:
        idx = thin_cycle.index(mentions_this[-1]) + 1 if mentions_this else 0
    except ValueError:
        idx = 0
    mentions_next = [thin_cycle[(idx + k) % len(thin_cycle)] for k in range(3)]
    rest_cycle = ["打新", "挖矿", "台子/Meme", "GO盘", "Elysium"]
    try:
        ridx = rest_cycle.index(mentions_rest[0]) + 1 if mentions_rest else 0
    except ValueError:
        ridx = 0
    mentions_next_rest = [rest_cycle[ridx % len(rest_cycle)]]

    summary_out = {
        "round": round_n,
        "at": now_str,
        "provider": client.stats().get("provider", "twxapi -> getxapi"),
        "providerStats": client.stats(),
        "balanceBefore": bal_before,
        "balanceAfter": bal_after,
        "twxCreditsRemaining": me1.get("twx_credits_remaining"),
        "spendUsdEst": round(client.spend_usd, 4),
        "clientCalls": client.calls,
        "readStats": read_stats,
        "smartFollowStats": smart_stats,
        "onchainAndLe2h": onchain_res,
        "laneReads": lane_reads,
        "ufCursor": {"start": uf_start, "next": uf_next, "kept": len(uf_shard), "wrap": uf_wrap},
        "keywordPromoted": prom_data.get("keywordPromoted", 0),
        "keywordPromotedNonNft": prom_data.get("keywordPromotedNonNft", 0),
        "promotedByLane": prom_data.get("promotedByLane", {}),
        "candidatesLiveScreened": len(live_targets),
        "keywordSentToDs": len(live_kw),
        "nonKwSentToDs": len(live_non_kw),
        "probedTotal": len(probed_keys),
        "skipped404": skipped_404,
        "skippedBig": skipped_big,
        "skippedOldPersonal": skipped_old_personal,
        "dsNotes": ds_notes,
        "enforceOverrides": len(overrides),
        "admitted": [{"id": c["id"], "name": c["name"], "handle": c["handle"], "category": c["category"], "reason": c["statusNote"]} for c in admitted_cards],
        "watch": watch_list,
        "reject": reject_list,
        "softDebt": soft_debt,
        "errors": errors,
        "workDir": str(work_dir),
    }

    if not args.dry_run_write:
        # Clear previous newThisRound flags on cards
        for c in data.get("candidates") or []:
            if isinstance(c, dict) and c.get("newThisRound") is True:
                c["newThisRound"] = False
        data["candidates"].extend(admitted_cards)

        meta["previousRound"] = prev_round
        meta["round"] = round_n
        meta["updated"] = now_str
        meta["updatedAt"] = now.isoformat()
        meta["newThisRound"] = admitted_ids
        meta["roundNAdded"] = admitted_ids
        meta[f"round{round_n}Added"] = admitted_ids
        meta["candidateCount"] = len(data["candidates"])
        meta[f"ufCursorR{round_n}"] = {
            "start": uf_start,
            "startHandle": uf_shard[0] if uf_shard else None,
            "kept": len(uf_shard),
            "next": uf_next,
            "nextHandle": uf[uf_next] if uf and uf_next < len(uf) else None,
            "wrap": uf_wrap,
            "at": now_str,
            "note": f"R{round_n}: 改进版批量 from: 查询覆盖 UF shard {uf_start}-{uf_start + len(uf_shard) - 1}",
        }
        meta["mentionsNext"] = mentions_next
        meta["mentionsNextRest"] = mentions_next_rest
        meta["notify"] = len(admitted_ids) > 0
        for wk in ("cantonPadWatch", "glazeWatch", "tokenWorksPlaygroundWatch"):
            if isinstance(meta.get(wk), dict):
                meta[wk]["lastChecked"] = now_str

        data_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        slim_cnt, slim_bytes, _, _ = sync_docs_panel(ROOT)
        summary_out["docsSynced"] = {"candidates": slim_cnt, "bytes": slim_bytes}

        # Write RESULT_R{round_n}.md (never include secrets)
        admit_lines = "\n".join(
            f"- {c['id']}｜{c['name']}｜{c['handle']}｜{c['category']}｜focus:{str(c['focus']).lower()}｜links.x={c['links']['x']}｜{c['statusNote']}"
            for c in admitted_cards
        ) or "- 无新增收录"
        result_md = f"""# RESULT R{round_n}

- 时间：{now_str}
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: {client.calls}（SmartFollow {read_stats.get('smart_follows', 0)}、UF 批量 {read_stats['uf_batches']} 次覆盖 50 号、Must {read_stats['must_batches']}、ThinWatch 批量 {read_stats['thin_batches']}、六薄栏独立 KW {read_stats['kw_thin']}、五核心栏 KW {read_stats['kw_core']}、Mentions {read_stats['mentions']} + 候选复核 {len(target_keys) * 2}）
- GetXAPI: balance_total {bal_before} -> {bal_after} | spendUsdEst≈{client.spend_usd:.4f}
- smartFollow: {json.dumps(smart_stats, ensure_ascii=False)}
- onchainAndLe2h: {json.dumps(onchain_res, ensure_ascii=False)}
- ufCursor: {uf_start} -> {uf_next} (kept={len(uf_shard)})
- laneReads: {json.dumps(lane_reads, ensure_ascii=False)}
- keywordPromoted={prom_data.get('keywordPromoted', 0)} nonNft={prom_data.get('keywordPromotedNonNft', 0)} | keywordSentToDs={len(live_kw)} | nonKwSentToDs={len(live_non_kw)} (probed={len(probed_keys)})
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides={len(overrides)})
- dsNote: {' ; '.join(ds_notes)} | dsFallback=false
- docsSynced: true (candidates={slim_cnt}, bytes={slim_bytes})

## 新收录 ({len(admitted_cards)} 张)

{admit_lines}

## 观察 / 拒绝

- watch ({len(watch_list)}): {', '.join(watch_list) or '无'}
- reject ({len(reject_list)}): {', '.join(reject_list) or '无'}
- 404/失效 ({len(skipped_404)}): {', '.join('@'+x for x in skipped_404) or '无'}
- 软债探测：{json.dumps(soft_debt, ensure_ascii=False)}
- 下一轮轮换 (R{round_n + 1})：ufNext={uf_next}, mentionsNext={mentions_next}, mentionsNextRest={mentions_next_rest}
"""
        (ROOT / f"RESULT_R{round_n}.md").write_text(result_md, encoding="utf-8")
        if args.push and parent_sha:
            commit_msg = f"R{round_n} improved-scout: {len(admitted_cards)} new card(s) ({', '.join(admitted_ids) or 'none'}); ${client.spend_usd:.4f} / {client.calls} calls"
            new_sha = github_api_push(
                ROOT,
                parent_sha,
                ["data.json", "docs/data.json", f"RESULT_R{round_n}.md", "scripts/run_improved_round.py"],
                commit_msg,
                round_n=round_n,
            )
            summary_out["pushSha"] = new_sha[:7]

        tg_ok, tg_msg = send_telegram_alert(
            round_n,
            admitted_cards,
            onchain_res.get("le2hHits") or [],
            onchain_res.get("openedOnchain") or [],
            watch_list=watch_list,
        )
        summary_out["telegram"] = {"sent": tg_ok, "detail": tg_msg}

    (work_dir / "round_summary.json").write_text(json.dumps(summary_out, ensure_ascii=False, indent=2), encoding="utf-8")
    # Prune old temp folders beyond the latest 3
    old_tmps = sorted(ROOT.parent.glob("_early_scout_r*_tmp"), key=lambda p: p.stat().st_mtime, reverse=True)
    for stale in old_tmps[3:]:
        shutil.rmtree(stale, ignore_errors=True)
    print(json.dumps(summary_out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
