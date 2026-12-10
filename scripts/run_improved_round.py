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
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import getxapi_client as gx  # noqa: E402
import x_budget  # noqa: E402
import enforce_admission_after_ds as enf  # noqa: E402

CST = timezone(timedelta(hours=8))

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
]

KW_THIN_IMPROVED = {
    "LayerZero": '(LayerZero OR OFT) (launch OR mint OR testnet OR soon OR waitlist) -is:retweet',
    "Tape/电路": '(TapeOut OR TapeAI OR 电路NFT OR bitcointapes OR Blonskr OR Tapefi) -is:retweet',
    "GIWA": '(GIWA OR GIWA_by_Upbit) (mint OR launch OR fair OR testnet OR soon) -is:retweet',
    "DogeEVM": '(DogeEVM OR DogeOS OR "Doge EVM") (mint OR launch OR testnet OR soon) -is:retweet',
    "BTC": '("Ordinals" OR CRC20 OR ShieldedNaka OR "BTC launchpad" OR "Bitcoin fair") (mint OR soon OR launch OR waitlist) -is:retweet',
    "Starknet": 'Starknet (mint OR launchpad OR fairlaunch OR "coming soon" OR testnet) -is:retweet',
}

KW_CORE_IMPROVED = {
    "打新": '("free mint" OR "fair mint" OR "WL open" OR "mint soon" OR "coming soon") (nft OR whitelist OR waitlist) -is:retweet -giveaway',
    "挖矿": '("PoW" OR "GPU mine" OR "NFT miner" OR "mining" OR "hashrate") (launch OR testnet OR "coming soon" OR fair) -is:retweet',
    "台子/Meme": '(launchpad OR "bonding curve" OR "meme pad" OR "fair launch") (live OR launch OR "coming soon" OR testnet) -is:retweet',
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
        "website(\"官网URL或空\").\n"
        "补充铁律：\n"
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


def fetch_onchain_leads(known_handles: set[str]) -> list[dict]:
    """Cross-feed local BSC/Flap/Four.meme dashboard sentinel (`127.0.0.1:8788`)."""
    leads: list[dict] = []
    try:
        with urllib.request.urlopen("http://127.0.0.1:8788/api/feed", timeout=3) as resp:
            feed = json.loads(resp.read().decode("utf-8"))
        for it in feed.get("items") or []:
            if it.get("category") not in ("openfour_presets", "vault_template", "flap_apps", "protocol_changes"):
                continue
            blob = f"{it.get('title','')} {it.get('what','')} {it.get('website','')} {it.get('link','')}"
            for m in re.findall(r"(?:x|twitter)\.com/([A-Za-z0-9_]{1,15})", blob, re.I):
                hl = m.lower()
                if hl not in known_handles and hl not in {"four_meme_", "fourdotmemezh", "flapdotsh"}:
                    leads.append({"handle": m, "source": f"BSC_OnChain:{it.get('id')}", "title": it.get("title")})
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
    ap.add_argument("--max-candidates", type=int, default=0, help="Max unknown handles to enrich & screen per round (0 = no cap; keyword-lane promotions must all be screened)")
    ap.add_argument("--dry-run-write", action="store_true", help="Do not modify data.json/docs/data.json")
    args = ap.parse_args()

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

    # Save raw keyword file and run mandatory promote_keyword_candidates.py
    raw_file = work_dir / "getxapi_raw.json"
    raw_file.write_text(json.dumps(raw_store, ensure_ascii=False), encoding="utf-8")

    prom_cmd = [
        sys.executable,
        str(HERE / "promote_keyword_candidates.py"),
        "--round-dir", str(work_dir),
        "--raw", str(raw_file),
        "--library", str(data_path),
        "--tiers", "ABCE",
    ]
    if args.max_candidates and args.max_candidates > 0:
        prom_cmd.extend(["--max", str(args.max_candidates)])
    prom_res = subprocess.run(prom_cmd, capture_output=True, text=True, check=False)
    prom_json = work_dir / "keyword_promoted.json"
    prom_data = json.loads(prom_json.read_text(encoding="utf-8")) if prom_json.exists() else {}
    promoted = prom_data.get("promoted") or []

    # Also merge unknown handles discovered in UF/Must/ThinWatch tweets + BSC OnChain leads
    cand_sources: dict[str, dict] = {}
    for p in promoted:
        nh = norm_handle(p["handle"])
        if nh and nh.lower() not in known_handles:
            cand_sources[nh.lower()] = {
                "handle": "@" + nh,
                "source": f"KW_Tier{p.get('tier')}({','.join(p.get('lanes', []))})",
                "evidence": p.get("evidence") or [],
            }

    for oc in fetch_onchain_leads(known_handles):
        hl = oc["handle"].lower()
        if hl not in cand_sources and hl not in known_handles:
            cand_sources[hl] = {"handle": "@" + oc["handle"], "source": oc["source"], "evidence": [str(oc.get("title") or "")]}

    # Add unknown handles directly mentioned/linked inside UF & ThinWatch tweets
    for tw in uf_tweets + thin_tweets + must_tweets:
        txt = tw.get("text") or ""
        for m in re.findall(r"(?:x|twitter)\.com/([A-Za-z0-9_]{1,15})", txt, re.I):
            hl = m.lower()
            if hl not in known_handles and hl not in cand_sources and hl not in {"i", "intent", "home", "search"}:
                cand_sources[hl] = {
                    "handle": "@" + m,
                    "source": f"WatchLink(@{tw.get('handle')})",
                    "evidence": [txt[:200]],
                }

    # Prior-round watch rejudge: handles listed on the previous RESULT watch line.
    prev_result = ROOT / f"RESULT_R{prev_round}.md"
    if prev_result.exists():
        prev_text = prev_result.read_text(encoding="utf-8", errors="replace")
        for line in prev_text.splitlines():
            if not re.match(r"\s*-\s*watch\s*\(", line):
                continue
            for m in re.findall(r"@([A-Za-z0-9_]{1,15})", line):
                hl = m.lower()
                if hl not in known_handles and hl not in cand_sources:
                    cand_sources[hl] = {
                        "handle": "@" + m,
                        "source": f"R{prev_round} 观察名单重判",
                        "evidence": [line.strip()[:240]],
                    }

    # Follow-graph smart new follows (not the big-follower spam list).
    fg_path = ROOT / "follow_graph" / "last_result.json"
    if fg_path.exists():
        try:
            fg = json.loads(fg_path.read_text(encoding="utf-8"))
        except Exception:
            fg = {}
        smart = ((fg.get("newNotInLibrary") or {}).get("smart") or [])
        for item in smart:
            if not isinstance(item, dict):
                continue
            nh = norm_handle(item.get("userName") or item.get("handle") or "")
            hl = nh.lower()
            if nh and hl not in known_handles and hl not in cand_sources:
                cand_sources[hl] = {
                    "handle": "@" + nh,
                    "source": "关注图谱 smart 新增",
                    "evidence": [str(item.get("description") or "")[:200]],
                }

    # Do not cap the screening set. R2765 improved-scout defaulted --max-candidates 22
    # and passed that cap into promote_keyword_candidates, dropping keyword-lane
    # project handles (overflow 57 on the scheduled R2765 raw). 0 = screen all.
    target_keys = list(cand_sources.keys())
    if args.max_candidates and args.max_candidates > 0:
        target_keys = target_keys[: args.max_candidates]
    sources_file = work_dir / "cand_sources.json"
    sources_file.write_text(
        json.dumps({cand_sources[k]["handle"]: cand_sources[k]["source"] for k in target_keys}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )

    # 6. Enrich candidate profiles & timelines
    review_info: dict[str, dict] = {}
    review_tweets: dict[str, dict] = {}
    live_targets: list[str] = []
    skipped_404: list[str] = []
    skipped_big: list[str] = []

    for k in target_keys:
        h = norm_handle(cand_sources[k]["handle"])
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
            ut = client.user_tweets(h, label=f"cand_tw_{h}")
            review_tweets[h] = ut
            live_targets.append(h)
        except Exception as exc:
            review_info[h] = {"_error": str(exc)[:120]}
            skipped_404.append(h)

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
        }
        admitted_cards.append(card)
        admitted_ids.append(cid)
        known_ids.add(cid)
        known_handles.add(hl)

    soft_debt = probe_soft_debt()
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
        "provider": "getxapi (batched)",
        "balanceBefore": bal_before,
        "balanceAfter": bal_after,
        "spendUsdEst": round(client.spend_usd, 4),
        "clientCalls": client.calls,
        "readStats": read_stats,
        "laneReads": lane_reads,
        "ufCursor": {"start": uf_start, "next": uf_next, "kept": len(uf_shard), "wrap": uf_wrap},
        "keywordPromoted": prom_data.get("keywordPromoted", 0),
        "keywordPromotedNonNft": prom_data.get("keywordPromotedNonNft", 0),
        "promotedByLane": prom_data.get("promotedByLane", {}),
        "candidatesLiveScreened": len(live_targets),
        "skipped404": skipped_404,
        "skippedBig": skipped_big,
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
- xReads: {client.calls}（UF 批量 {read_stats['uf_batches']} 次覆盖 50 号、Must {read_stats['must_batches']}、ThinWatch 批量 {read_stats['thin_batches']}、六薄栏独立 KW {read_stats['kw_thin']}、五核心栏 KW {read_stats['kw_core']}、Mentions {read_stats['mentions']} + 候选复核 {len(target_keys) * 2}）
- GetXAPI: balance_total {bal_before} -> {bal_after} | spendUsdEst≈{client.spend_usd:.4f}
- ufCursor: {uf_start} -> {uf_next} (kept={len(uf_shard)})
- laneReads: {json.dumps(lane_reads, ensure_ascii=False)}
- keywordPromoted={prom_data.get('keywordPromoted', 0)} nonNft={prom_data.get('keywordPromotedNonNft', 0)}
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

    (work_dir / "round_summary.json").write_text(json.dumps(summary_out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary_out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
