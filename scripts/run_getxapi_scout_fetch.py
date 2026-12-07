#!/usr/bin/env python3
"""Fetch one early-scout round of X signals via GetXAPI (until shared 1000 resumes).

Does NOT bump meta.round or write data.json. Writes a signals JSON for the
executor to admit / refresh / push.

Usage:
  python3 scripts/run_getxapi_scout_fetch.py [--out /tmp/r2612_signals.json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import getxapi_client as gx  # noqa: E402
import x_budget  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CST = timezone(timedelta(hours=8))
HANDLE_RE = re.compile(r"@([A-Za-z0-9_]{1,15})")

MUST_HANDLES = [
    "Enter_Elysium",
    "quantum_punks",
    "bibiainft",
    "RuninAI_com",
    "Dogeojrw",
    "thecoffeeagents",
    "Jumak_app",
    "coinop_tape",
    "4chanonchain",
    "squeekchain",
    "TapeAIAgent",
    "Blonskr",
    "GIWA_by_Upbit",
    "DogeOS",
    "ShieldedNaka",
    "Starknet",
    "LayerZero_Labs",
]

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

FAT_WATCH_KEYS = [
    ("agentPadWatch", "agentPad", 30),
    ("bnAgentWatch", "bnAgent", 30),
    ("elysiumWatch", "elysium", 30),
    ("freeMintWatch", "freeMint", 30),
]


def now_cst() -> datetime:
    return datetime.now(CST)


def norm_handle(h: str) -> str:
    return str(h or "").strip().lstrip("@")


def load_data() -> dict:
    return json.loads((ROOT / "data.json").read_text(encoding="utf-8"))


def existing_handles(data: dict) -> set[str]:
    out = set()
    for c in data.get("candidates") or []:
        if not isinstance(c, dict):
            continue
        for h in (c.get("handle"), (c.get("links") or {}).get("x"), c.get("twitter")):
            if not h:
                continue
            s = str(h)
            if "x.com/" in s or "twitter.com/" in s:
                s = s.rstrip("/").split("/")[-1]
            s = norm_handle(s)
            if s:
                out.add(s.lower())
    return out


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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/tmp/early_scout_getxapi_signals.json")
    ap.add_argument("--soft-remaining-cap", type=int, default=2500, help="cap fed into x_budget remaining")
    args = ap.parse_args()

    data = load_data()
    meta = data.get("meta") or {}
    round_n = int(meta.get("round") or 0) + 1  # next round
    client = gx.GetXAPIClient()
    me0 = client.account_me()
    bal0 = float(me0.get("balance_total") or 0)
    calls_est = max(0, int(bal0 / gx.COST_STANDARD))
    # Feed x_budget a GetXAPI-derived remaining so we are NOT zero-x when shared 1000 is 0.
    remaining_for_plan = min(calls_est, args.soft_remaining_cap)
    plan = x_budget.plan(remaining_for_plan, now=now_cst())
    # Force SCOUT_ROUND context for silent rotation
    plan_silent = x_budget.silent_rotation(round_n)

    signals = {
        "round": round_n,
        "provider": "getxapi",
        "at": now_cst().strftime("%Y-%m-%d %H:%M:%S CST"),
        "balanceBefore": {
            "balance_total": me0.get("balance_total"),
            "plan_credits_remaining": me0.get("plan_credits_remaining"),
            "credits_remaining": me0.get("credits_remaining"),
            "plan_name": me0.get("plan_name"),
            "remainingCallsEst": calls_est,
        },
        "budget": plan,
        "remainingForPlan": remaining_for_plan,
        "sharedXNote": "shared Grok Bot 1000/day exhausted until 2026-12-08 08:00 CST; GetXAPI is live quota",
        "reads": [],
        "tweets": [],
        "users": [],
        "laneReads": {},
        "cursors": {},
        "errors": [],
        "seenHandles": [],
    }
    known = existing_handles(data)
    seen_handles: set[str] = set()
    soft_cap = int(plan["softCap"])
    alloc = plan["alloc"]
    main_reads_budget = soft_cap  # pace within softCap for main path
    main_reads = 0

    def record_read(kind: str, label: str, q: str, tweets: list, extra: dict | None = None):
        nonlocal main_reads
        entry = {
            "kind": kind,
            "label": label,
            "q": q[:300],
            "nTweets": len(tweets),
            "handles": sorted({t["handle"].lower() for t in tweets if t.get("handle")}),
        }
        if extra:
            entry.update(extra)
        signals["reads"].append(entry)
        for t in tweets:
            signals["tweets"].append({**t, "via": label})
            if t.get("handle"):
                seen_handles.add(t["handle"].lower())
        if kind != "silent":
            main_reads += 1

    def do_search(q: str, *, kind: str, label: str, count_main: bool = True) -> list:
        nonlocal main_reads
        if count_main and main_reads >= main_reads_budget and kind not in ("probe", "silent"):
            signals["errors"].append({"label": label, "error": "softCap reached before call", "q": q[:120]})
            return []
        try:
            data_r = client.advanced_search(q, product="Latest", label=label)
            tweets = gx.tweets_from_response(data_r)
            record_read(kind, label, q, tweets)
            return tweets
        except Exception as e:
            signals["errors"].append({"label": label, "error": str(e)[:200], "q": q[:120]})
            return []

    # 0) probe
    do_search("from:Enter_Elysium", kind="probe", label="probe_Enter_Elysium", count_main=False)
    # probe counted in client.calls but historically sometimes separate; we count it in reads list.
    # Adjust: probe should not consume softCap — record_read already incremented main_reads.
    # Fix by not counting probe toward softCap:
    if signals["reads"] and signals["reads"][-1]["label"] == "probe_Enter_Elysium":
        main_reads = max(0, main_reads - 1)

    # 1) UF shard
    uf = [norm_handle(x) for x in (meta.get("userFollowWatch") or {}).get("accounts") or []]
    uf_cursor_meta = meta.get("ufCursor") or {}
    uf_start = int(uf_cursor_meta.get("next") or uf_cursor_meta.get("start") or 0)
    if uf_cursor_meta.get("frozen") and uf_cursor_meta.get("next") is not None:
        uf_start = int(uf_cursor_meta["next"])
    uf_n = int(alloc.get("ufAccountShard") or 0)
    uf_shard, uf_next, uf_wrap = shard_list(uf, uf_start, uf_n)
    uf_batches = gx.from_query(uf_shard, qlen_max=512)
    # respect alloc.uf batch count, but never skip UF entirely when softCap allows
    uf_batch_limit = max(1, int(alloc.get("uf") or 1)) if uf_shard else 0
    uf_ran = 0
    for i, q in enumerate(uf_batches[:uf_batch_limit]):
        do_search(q, kind="uf", label=f"uf_batch_{i}")
        uf_ran += 1
    # if alloc.uf > batches used and more batches exist within softCap leftover, take more up to alloc.uf
    # (already sliced)
    signals["cursors"]["uf"] = {
        "start": uf_start,
        "startHandle": uf_shard[0] if uf_shard else None,
        "kept": len(uf_shard),
        "next": uf_next,
        "nextHandle": uf[uf_next] if uf and uf_next < len(uf) else (uf[0] if uf and uf_wrap else None),
        "wrap": uf_wrap,
        "batches": uf_ran,
        "UF_LEN": len(uf),
    }

    # 2) must / ≤2h (+ prioritize known live window handles)
    must = []
    for h in MUST_HANDLES:
        hh = norm_handle(h)
        if hh.lower() not in seen_handles:
            must.append(hh)
    # also fold thin-watch priority handles into must space if room — thin watches separate below
    must_batches = gx.from_query(must, qlen_max=512)
    must_limit = max(0, int(alloc.get("mustLe2h") or 0))
    for i, q in enumerate(must_batches[:must_limit]):
        do_search(q, kind="must", label=f"must_batch_{i}")

    # thin watches full read (dedupe vs already-seen)
    thin_unique = []
    thin_seen = set()
    for key, lane in THIN_WATCH_KEYS:
        acc = (meta.get(key) or {}).get("accounts") or []
        for a in acc:
            h = norm_handle(a)
            if not h or h.lower() in thin_seen or h.lower() in seen_handles:
                continue
            thin_seen.add(h.lower())
            thin_unique.append(h)
    thin_batches = gx.from_query(thin_unique, qlen_max=512)
    thin_watch_reads = 0
    for i, q in enumerate(thin_batches):
        if main_reads >= soft_cap:
            break
        do_search(q, kind="thinWatch", label=f"thinWatch_batch_{i}")
        thin_watch_reads += 1
    signals["cursors"]["thinWatch"] = {"unique": len(thin_unique), "batches": thin_watch_reads}

    # fat watch shards
    fat_cursors_in = meta.get("fatCursors") or {}
    fat_cursors_out = {}
    fat_reads = 0
    for key, short, n in FAT_WATCH_KEYS:
        acc = [norm_handle(x) for x in ((meta.get(key) or {}).get("accounts") or [])]
        start = int(fat_cursors_in.get(short) or 0)
        if fat_cursors_in.get("frozen") and short in fat_cursors_in:
            start = int(fat_cursors_in[short])
        shard, nxt, wrap = shard_list(acc, start, n)
        # skip already-read handles this round
        shard = [h for h in shard if h.lower() not in seen_handles]
        batches = gx.from_query(shard, qlen_max=512)
        ran = 0
        for i, q in enumerate(batches[:2]):  # at most 2 batches per fat table
            if main_reads >= soft_cap:
                break
            do_search(q, kind="fatWatch", label=f"fat_{short}_{i}")
            ran += 1
            fat_reads += 1
        fat_cursors_out[short] = nxt
        fat_cursors_out[f"{short}Handle"] = f"@{acc[nxt]}" if acc else None
        fat_cursors_out[f"{short}Ran"] = ran
        fat_cursors_out[f"{short}Wrap"] = wrap
    signals["cursors"]["fat"] = fat_cursors_out

    # 3) thin-lane KW (required except near-exhausted/zero-x)
    lane_reads = {lane: False for lane in x_budget.THIN_LANES}
    for lane, q in (plan.get("kwThinQueries") or x_budget.KW_THIN).items():
        if int(alloc.get("kwThin") or 0) <= 0:
            break
        if main_reads >= soft_cap:
            break
        tw = do_search(q, kind="kwThin", label=f"kwThin_{lane}")
        lane_reads[lane] = True

    # 4) silent (outside softCap)
    silent = {
        "ran": False,
        "seen": 0,
        "sentToReview": 0,
        "admitted": 0,
        "skipped": 0,
        "users": [],
        "lane": plan_silent.get("lane"),
        "index": plan_silent.get("index"),
        "userQuery": plan_silent.get("userQuery"),
        "reads": 0,
    }
    silent_cap = int(plan.get("silentCap") or 0)
    if silent_cap > 0:
        try:
            uresp = client.user_search(plan_silent["userQuery"], label=f"silent_user_{plan_silent['lane']}")
            users = gx.users_from_response(uresp)
            # fallback: if empty shape, try common nest
            if not users and isinstance(uresp, dict):
                for k in ("users", "data", "result"):
                    pass
            silent["users"] = users
            silent["seen"] = len(users)
            silent["ran"] = True
            silent["reads"] = 1
            signals["users"].extend([{**u, "via": "silent_user_search"} for u in users])
            for u in users:
                if u.get("handle"):
                    seen_handles.add(u["handle"].lower())
            if silent_cap >= 2:
                mq = plan_silent.get("mentionQuery")
                if mq:
                    tw = do_search(mq, kind="silent", label=f"silent_mention_{plan_silent['lane']}", count_main=False)
                    silent["reads"] += 1
                    # extract mentioned handles
                    for t in tw:
                        for m in HANDLE_RE.findall(t.get("text") or ""):
                            seen_handles.add(m.lower())
        except Exception as e:
            signals["errors"].append({"label": "silent", "error": str(e)[:200]})
            silent["ran"] = False
            silent["reason"] = str(e)[:160]
    else:
        silent["reason"] = "silentCap=0"
    signals["silent"] = silent

    # 5) core KW — prioritize 打新 first
    core_order = ["打新", "挖矿", "台子/Meme", "GO盘", "Elysium"]
    core_ran = []
    core_deferred = []
    kw_core_left = int(alloc.get("kwCore") or 0)
    for lane in core_order:
        q = (plan.get("kwCoreQueries") or x_budget.KW_CORE).get(lane)
        if not q:
            continue
        if kw_core_left <= 0 or main_reads >= soft_cap:
            core_deferred.append(lane)
            continue
        do_search(q, kind="kwCore", label=f"kwCore_{lane}")
        core_ran.append(lane)
        kw_core_left -= 1
        if lane == "打新":
            lane_reads["kwCore打新"] = True
    signals["coreKwThis"] = core_ran
    signals["coreKwDeferred"] = core_deferred

    # 6) mentions thin then rest
    mentions_this = list(meta.get("mentionsNext") or ["Tape/电路", "GIWA", "DogeEVM"])
    mentions_rest = list(meta.get("mentionsNextRest") or ["打新"])
    mt_left = int(alloc.get("mentionsThin") or 0)
    mr_left = int(alloc.get("mentionsRest") or 0)
    mentions_ran = []
    mentions_deferred = []
    for lane in mentions_this:
        if mt_left <= 0 or main_reads >= soft_cap:
            mentions_deferred.append(lane)
            continue
        handles = MENTION_OFFICIAL.get(lane) or []
        if not handles:
            mentions_deferred.append(lane)
            continue
        # prefer user mentions endpoint on primary official
        primary = handles[0]
        try:
            if main_reads >= soft_cap:
                mentions_deferred.append(lane)
                continue
            data_r = client.user_mentions(primary, label=f"mentionsThin_{lane}_{primary}")
            tweets = gx.tweets_from_response(data_r)
            record_read("mentionsThin", f"mentionsThin_{lane}", f"mentions:{primary}", tweets)
            mentions_ran.append(lane)
            mt_left -= 1
        except Exception as e:
            # fallback advanced search
            q = f"@{primary} (mint OR launch OR launchpad OR is:in) -is:retweet"
            tw = do_search(q, kind="mentionsThin", label=f"mentionsThin_{lane}_search")
            if tw is not None:
                mentions_ran.append(lane)
                mt_left -= 1
            signals["errors"].append({"label": f"mentionsThin_{lane}", "error": str(e)[:160]})
    rest_ran = []
    for lane in mentions_rest:
        if mr_left <= 0 or main_reads >= soft_cap:
            break
        handles = MENTION_OFFICIAL.get(lane) or ["bibiainft"]
        primary = handles[0]
        try:
            data_r = client.user_mentions(primary, label=f"mentionsRest_{lane}_{primary}")
            tweets = gx.tweets_from_response(data_r)
            record_read("mentionsRest", f"mentionsRest_{lane}", f"mentions:{primary}", tweets)
            rest_ran.append(lane)
            mr_left -= 1
        except Exception as e:
            q = f"@{primary} (mint OR launch OR fair) -is:retweet"
            do_search(q, kind="mentionsRest", label=f"mentionsRest_{lane}_search")
            rest_ran.append(lane)
            mr_left -= 1
            signals["errors"].append({"label": f"mentionsRest_{lane}", "error": str(e)[:160]})

    # rotate mentions next
    thin_cycle = ["Tape/电路", "GIWA", "DogeEVM", "LayerZero", "BTC", "Starknet"]
    # next = after current this
    idx = 0
    if mentions_this:
        try:
            idx = thin_cycle.index(mentions_this[-1]) + 1
        except ValueError:
            idx = 0
    mentions_next = []
    for k in range(3):
        mentions_next.append(thin_cycle[(idx + k) % len(thin_cycle)])
    rest_cycle = ["打新", "挖矿", "台子/Meme", "GO盘", "Elysium"]
    ridx = 0
    if mentions_rest:
        try:
            ridx = rest_cycle.index(mentions_rest[0]) + 1
        except ValueError:
            ridx = 0
    mentions_next_rest = [rest_cycle[ridx % len(rest_cycle)]]

    me1 = client.account_me()
    signals["laneReads"] = lane_reads
    signals["mentionsThis"] = mentions_ran
    signals["mentionsRestThis"] = rest_ran
    signals["mentionsDeferred"] = mentions_deferred
    signals["mentionsNext"] = mentions_next
    signals["mentionsNextRest"] = mentions_next_rest
    signals["seenHandles"] = sorted(seen_handles)
    signals["knownLibraryHandles"] = len(known)
    signals["newHandleCandidates"] = sorted(h for h in seen_handles if h not in known)
    signals["mainReads"] = main_reads
    signals["clientStats"] = client.stats()
    signals["balanceAfter"] = {
        "balance_total": me1.get("balance_total"),
        "plan_credits_remaining": me1.get("plan_credits_remaining"),
        "credits_remaining": me1.get("credits_remaining"),
        "remainingCallsEst": int(float(me1.get("balance_total") or 0) / gx.COST_STANDARD),
    }
    signals["xReads"] = {
        "probe": sum(1 for r in signals["reads"] if r["kind"] == "probe"),
        "main": sum(1 for r in signals["reads"] if r["kind"] not in ("probe", "silent")),
        "silent": int(silent.get("reads") or 0),
        "totalClientCalls": client.calls,
        "spendUsdEst": client.spend_usd,
    }

    Path(args.out).write_text(json.dumps(signals, ensure_ascii=False, indent=2), encoding="utf-8")
    # summary to stdout (no secrets)
    summary = {
        "out": args.out,
        "round": round_n,
        "mode": plan.get("mode"),
        "softCap": soft_cap,
        "minSpend": plan.get("minSpend"),
        "mainReads": main_reads,
        "xReads": signals["xReads"],
        "laneReads": lane_reads,
        "newHandleCandidates": len(signals["newHandleCandidates"]),
        "tweetHits": len(signals["tweets"]),
        "errors": len(signals["errors"]),
        "balance_total_before": bal0,
        "balance_total_after": me1.get("balance_total"),
        "ufCursor": signals["cursors"].get("uf"),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
