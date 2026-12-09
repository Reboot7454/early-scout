#!/usr/bin/env python3
"""Discord-independent follow-graph lane for early-scout.

Replicates the other Discord's follow-monitor bots (Spidey Bot / X Follow
Monitor / Captain Hook) with the paid GetXAPI:
  * smart trackers  -> GET twitter/user/following?userName=<tracker>
      same signal as #smart-accounts-tracker / #alpha-1: "@tracker followed @target"
  * big accounts    -> GET twitter/user/followers?userName=<big>
      same signal as #alpha-3-new-accounts: "New follower of @binance"

Each run diffs the returned lists against the saved snapshot in
follow_graph/snapshot.json and writes follow_graph/last_result.json.
The first successful read of a source only builds that source's baseline.

Safe for per-round use: never raises to the caller (always exit 0), never
prints the API key, does not write data.json, uses a lock so two runs do not
clobber the snapshot, and writes files atomically.

Usage:
  python3 scripts/follow_graph_scan.py            # scan + diff + update snapshot
  python3 scripts/follow_graph_scan.py --dry-run  # scan + diff, do not update snapshot
"""
from __future__ import annotations

import json
import os
import sys
import time
import fcntl
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "follow_graph"
SNAP = OUT / "snapshot.json"
RESULT = OUT / "last_result.json"
LOCK = OUT / ".lock"
KEY = Path("/home/box/agent-data/secrets/getxapi.key")
CST = timezone(timedelta(hours=8))

SMART = ["huseyin1tekin", "TheVoldron", "Degen_Hardy", "Alphaseeker21", "Afrectz",
         "paigubobi", "knowerofmarkets", "cuysheffield", "yekim_o", "miketomoon",
         "joethebeast1221", "j0hnwang", "blade_", "Pha_ruq1", "0xIT4I", "0xFelix",
         # 2026-12-09 18:25 CST user accepted: #alpha-1-backup smart trackers
         "bagkonanft", "kido201196"]
BIG = ["binance", "robinhoodapp", "ethereum", "solana", "ponsdotfamily", "robinhoodcrypto",
       # 2026-12-09 18:25 CST user accepted: #alpha-3 big accounts missing from graph
       "opensea", "layerzero_core"]
PAGES_SMART = 3
PAGES_BIG = 2
HTTP_TIMEOUT = 25
RETRIES = 2
WORKERS = 4


def now_cst() -> str:
    return datetime.now(CST).strftime("%Y-%m-%d %H:%M CST")


def _key() -> str:
    env = (os.environ.get("GETXAPI_KEY") or "").strip()
    if env:
        return env
    return KEY.read_text().strip()


def get(path: str, key: str) -> dict:
    last = None
    for attempt in range(RETRIES + 1):
        try:
            req = urllib.request.Request("https://api.getxapi.com/" + path,
                                         headers={"Authorization": "Bearer " + key})
            with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa: BLE001
            last = e
            if attempt < RETRIES:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(str(last)[:160])


def _extract_list(j: dict, kind: str) -> list:
    for k in (kind, "users", "data"):
        v = j.get(k)
        if isinstance(v, list):
            return v
        if isinstance(v, dict):
            for kk in (kind, "users"):
                if isinstance(v.get(kk), list):
                    return v[kk]
    return []


def pages(kind: str, user: str, n: int, key: str) -> tuple[list[dict], list[str], int]:
    out: list[dict] = []
    errs: list[str] = []
    cursor = None
    calls = 0
    for _ in range(n):
        p = f"twitter/user/{kind}?userName={urllib.parse.quote(user)}"
        if cursor:
            p += "&cursor=" + urllib.parse.quote(str(cursor))
        calls += 1
        try:
            j = get(p, key)
        except Exception as e:  # noqa: BLE001
            errs.append(f"{user}: {str(e)[:120]}")
            break
        lst = _extract_list(j if isinstance(j, dict) else {}, kind)
        out.extend(u for u in lst if isinstance(u, dict))
        if not j.get("has_more") or not j.get("next_cursor"):
            break
        cursor = j["next_cursor"]
        time.sleep(0.3)
    return out, errs, calls


def _uname(u: dict) -> str:
    return str(u.get("userName") or u.get("username") or u.get("screen_name") or "").lstrip("@")


def slim(u: dict) -> dict:
    return {"userName": _uname(u), "name": u.get("name"),
            "description": (u.get("description") or u.get("bio") or "")[:200],
            "url": u.get("url"), "followers": u.get("followers") or u.get("followers_count"),
            "tweets": u.get("tweets") or u.get("statusesCount"),
            "createdAt": u.get("createdAt") or u.get("created_at")}


def atomic_write(path: Path, text: str) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def scan(snap: dict, key: str) -> tuple[dict, dict, list[str], dict, int]:
    new = {"smart": [], "big": []}
    errors: list[str] = []
    baseline_sources: list[str] = []
    calls = 0
    jobs = [("smart", "following", t, PAGES_SMART) for t in SMART] + \
           [("big", "followers", b, PAGES_BIG) for b in BIG]
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(pages, kind, user, n, key): (grp, user) for grp, kind, user, n in jobs}
        results = {}
        for f, (grp, user) in futs.items():
            try:
                results[(grp, user)] = f.result()
            except Exception as e:  # noqa: BLE001
                results[(grp, user)] = ([], [f"{user}: {str(e)[:120]}"], 0)
    for grp, kind, user, n in jobs:
        users, errs, c = results[(grp, user)]
        calls += c
        errors += errs
        names = {_uname(u).lower(): slim(u) for u in users if _uname(u)}
        old = set(x.lower() for x in snap.setdefault(grp, {}).get(user, []) if isinstance(x, str))
        if not names:
            # nothing read (error or empty) -> keep old snapshot untouched
            continue
        if not old:
            baseline_sources.append(f"{grp}:{user}")
        else:
            for h, s in names.items():
                if h not in old:
                    if grp == "smart":
                        new["smart"].append({"tracker": user, **s})
                    else:
                        new["big"].append({"followedBig": user, **s})
        snap[grp][user] = sorted(old | set(names))
    return snap, new, errors, {"baselineSources": baseline_sources}, calls


def library_index() -> tuple[set, set]:
    """Return (card handles, watch-only handles) from data.json, lowercase."""
    cards, watch = set(), set()
    try:
        d = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return cards, watch
    for c in d.get("candidates") or []:
        if not isinstance(c, dict):
            continue
        for k in ("handle", "twitter"):
            v = c.get(k)
            if isinstance(v, str) and v:
                h = v.lower().rstrip("/").split("/")[-1].lstrip("@")
                if h:
                    cards.add(h)
        links = c.get("links")
        if isinstance(links, dict):
            for v in links.values():
                if isinstance(v, str) and ("x.com/" in v or "twitter.com/" in v):
                    cards.add(v.lower().rstrip("/").split("/")[-1].lstrip("@"))
    for wk, wv in (d.get("meta") or {}).items():
        if isinstance(wv, dict) and isinstance(wv.get("accounts"), list):
            for a in wv["accounts"]:
                if isinstance(a, str):
                    watch.add(a.lower().lstrip("@"))
    return cards, watch - cards


def main() -> int:
    dry = "--dry-run" in sys.argv
    OUT.mkdir(exist_ok=True)
    res: dict = {"at": now_cst(), "ok": False, "dryRun": dry}
    lockf = open(LOCK, "w")
    try:
        try:
            fcntl.flock(lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            res.update({"error": "another follow_graph_scan run holds the lock; skipped"})
            return 0
        try:
            snap = json.loads(SNAP.read_text(encoding="utf-8")) if SNAP.exists() else {"smart": {}, "big": {}}
        except Exception as e:  # noqa: BLE001
            res.update({"error": f"snapshot unreadable: {str(e)[:120]}"})
            return 0
        try:
            key = _key()
        except Exception as e:  # noqa: BLE001
            res.update({"error": f"GetXAPI key unavailable: {type(e).__name__}"})
            return 0
        snap, new, errors, extra, calls = scan(snap, key)
        cards, watch = library_index()
        for grp in ("smart", "big"):
            for item in new[grp]:
                h = str(item.get("userName") or "").lower()
                item["inLibraryCard"] = h in cards
                item["inWatchOnly"] = h in watch
        fresh_smart = [x for x in new["smart"] if not x["inLibraryCard"]]
        fresh_big = [x for x in new["big"] if not x["inLibraryCard"]]
        snap["updatedAt"] = now_cst()
        if not dry:
            atomic_write(SNAP, json.dumps(snap, ensure_ascii=False))
        res.update({
            "ok": True,
            "baseline": bool(extra["baselineSources"]) and not (new["smart"] or new["big"]),
            "baselineSources": extra["baselineSources"],
            "calls": calls,
            "newSmartFollows": new["smart"],
            "newBigFollowers": new["big"],
            "newNotInLibrary": {"smart": fresh_smart, "big": fresh_big},
            "counts": {"newSmart": len(new["smart"]), "newBig": len(new["big"]),
                       "newSmartNotInLibrary": len(fresh_smart), "newBigNotInLibrary": len(fresh_big)},
            "snapshotSizes": {"smart": {k: len(v) for k, v in snap.get("smart", {}).items()},
                              "big": {k: len(v) for k, v in snap.get("big", {}).items()}},
            "errors": errors,
        })
        return 0
    except Exception as e:  # noqa: BLE001  never break the round
        res.update({"ok": False, "error": f"{type(e).__name__}: {str(e)[:200]}"})
        return 0
    finally:
        try:
            atomic_write(RESULT, json.dumps(res, ensure_ascii=False, indent=1))
        except Exception:  # noqa: BLE001
            pass
        try:
            print(json.dumps({k: res.get(k) for k in ("at", "ok", "baseline", "baselineSources", "calls", "counts", "errors", "error") if k in res}, ensure_ascii=False))
        except Exception:  # noqa: BLE001
            pass
        try:
            fcntl.flock(lockf, fcntl.LOCK_UN)
            lockf.close()
        except Exception:  # noqa: BLE001
            pass


if __name__ == "__main__":
    sys.exit(main())
