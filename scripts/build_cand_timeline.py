#!/usr/bin/env python3
"""Build the per-candidate DeepSeek evidence text (cand_info.txt / cand_tweets.txt).

Reusable replacement for the temp `_rNNNN_x/cand_evidence.py` copies (R2760, R2761,
R2762 were identical except for the round folder). Those copies had two flaws:

  * header `== @h 时间线 21 条` counted ALL timeline items, retweets included, while
    only the account's own (non-retweet) posts were listed;
  * only the newest 7 own posts were listed (`own[:7]`), so an older own post with
    preview language could be missing (R2759 @superslimes: header "21 条", 6 own
    posts listed, the 12-04 00:08 CST "Then it's SLIME TIME … VIP LIST" post absent).

This script:
  * header states total / own / retweet counts and how many own posts are listed;
  * lists the newest N own (non-retweet) posts (default 7) PLUS every older own
    (non-retweet) post that contains official preview language, marked
    `[较早预告帖]`. Preview language is the same matcher as
    scripts/enforce_admission_after_ds.py (imported), so a bare "soon" such as
    "More soon" does not count.
  * retweets are never listed as own posts.
It only reads saved files and writes the two text files. No network, no data.json.

Usage:
  python3 scripts/build_cand_timeline.py --round-dir _rNNNN_x \
      [--tweets _rNNNN_x/review_tweets.json ...] [--info _rNNNN_x/review_info.json ...] \
      [--sources _rNNNN_x/cand_sources.json] [--newest 7] \
      [--out-info _rNNNN_x/cand_info.txt] [--out-tweets _rNNNN_x/cand_tweets.txt]

Earlier --tweets/--info files win for a handle (same as the temp copies, which put
the current round first). If --sources is missing, every handle in the tweets/info
files is used.
"""
import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import getxapi_client as gx  # noqa: E402
import enforce_admission_after_ds as enf  # noqa: E402

CST = timezone(timedelta(hours=8))


def pcst(s):
    return enf.parse_time(s).astimezone(CST) if enf.parse_time(s) else None


def is_retweet(t):
    txt = t.get("text") or ""
    return txt.startswith("RT @") or bool(t.get("retweeted_tweet"))


def load_map(files):
    m = {}
    for f in files:
        if f and os.path.exists(f):
            for k, v in json.load(open(f, encoding="utf-8")).items():
                m.setdefault(k.lower().lstrip("@"), (f, v))
    return m


def profile_line(u):
    if isinstance(u, dict) and u.get("_error"):
        return f"user/info ERR {u['_error']}"
    uu = u.get("data", u) if isinstance(u, dict) else {}
    if isinstance(uu, dict) and "user" in uu:
        uu = uu["user"]
    if not uu:
        return "user/info 未拉取"
    c = uu.get("createdAt") or ""
    cd = pcst(c)
    cds = cd.strftime("%Y-%m-%d") if cd else c
    bio = " ".join((uu.get("description") or "").split())[:300]
    following = uu.get("following")
    url = (uu.get("url") or "").strip()
    extra = []
    if following is not None:
        extra.append(f"fwing={following}")
    if url:
        extra.append(f"url={url}")
    extra_s = ("|" + "|".join(extra)) if extra else ""
    return (f"name={uu.get('name')}|fol={uu.get('followers')}{extra_s}|"
            f"tw={uu.get('tweets', uu.get('statusesCount'))}|created={cds}|"
            f"loc={uu.get('location')}|bio={bio}")


def fmt_post(t, tag=""):
    d = pcst(t.get("createdAt") or "")
    ds = d.strftime("%m-%d %H:%M CST") if d else ""
    txt = " ".join((t.get("text") or "").split())[:420]
    media_parts = []
    for m in (t.get("media") or []):
        if not isinstance(m, dict):
            continue
        mt = m.get("type") or "media"
        vi = m.get("video_info") or {}
        dur = vi.get("duration_millis")
        if dur:
            media_parts.append(f"{mt}:{int(dur)//1000}s")
        else:
            media_parts.append(str(mt))
    if not media_parts:
        for m in ((t.get("entities") or {}).get("media") or []):
            if isinstance(m, dict) and m.get("type"):
                media_parts.append(str(m["type"]))
    meta_bits = []
    if media_parts:
        meta_bits.append("media=" + ",".join(media_parts))
    vc = t.get("viewCount")
    lc = t.get("likeCount")
    rc = t.get("retweetCount")
    if any(x is not None for x in (vc, lc, rc)):
        meta_bits.append(f"v={vc or 0}/l={lc or 0}/rt={rc or 0}")
    meta_s = (" [" + " ".join(meta_bits) + "]") if meta_bits else ""
    return f"   {tag}{ds}|@{t.get('handle')}|{txt}{meta_s}"


def build(handles, info, tw, newest):
    out_info, out_tw = [], []
    for h, s in handles.items():
        ie = info.get(h.lower().lstrip("@"))
        prof = profile_line(ie[1]) if ie else "user/info 未拉取"
        out_info.append(f"@{h}|{prof}|{s}" if s else f"@{h}|{prof}")
        e = tw.get(h.lower().lstrip("@"))
        if not e:
            out_tw.append(f"== @{h} 时间线未拉取")
            continue
        f, v = e
        if isinstance(v, dict) and v.get("_error"):
            out_tw.append(f"== @{h} 时间线 ERR {v['_error']}")
            continue
        ts = gx.tweets_from_response(v) if isinstance(v, dict) else (v if isinstance(v, list) else [])
        own, rts = [], 0
        seen = set()
        for t in ts:
            if not isinstance(t, dict):
                continue
            if is_retweet(t):
                rts += 1
                continue
            k = t.get("id") or (t.get("createdAt"), t.get("text"))
            if k in seen:
                continue
            seen.add(k)
            own.append(t)
        own.sort(key=lambda t: pcst(t.get("createdAt") or "") or datetime(2000, 1, 1, tzinfo=CST), reverse=True)
        top = own[:newest]
        older_preview = [t for t in own[newest:] if enf.preview_hits(t.get("text") or "", allow_bare_list=False)]
        omitted = len(own) - len(top) - len(older_preview)
        hdr = (f"== @{h} 时间线 共 {len(ts)} 条（官号原创 {len(own)} 条，转推 {rts} 条）；"
               f"下列官号原创 最新 {len(top)} 条")
        if older_preview:
            hdr += f" + 较早含预告用语 {len(older_preview)} 条"
        if omitted:
            hdr += f"；另有较早官号原创 {omitted} 条未列（无预告用语）"
        hdr += f" [{f}]"
        out_tw.append(hdr)
        for t in top:
            out_tw.append(fmt_post(t))
        for t in older_preview:
            out_tw.append(fmt_post(t, tag="[较早预告帖] "))
    return out_info, out_tw


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--round-dir", required=True)
    ap.add_argument("--tweets", action="append", default=[])
    ap.add_argument("--info", action="append", default=[])
    ap.add_argument("--sources", default=None)
    ap.add_argument("--newest", type=int, default=7)
    ap.add_argument("--out-info", default=None)
    ap.add_argument("--out-tweets", default=None)
    a = ap.parse_args()
    rd = a.round_dir.rstrip("/")
    tweets = a.tweets or [f"{rd}/review_tweets.json"]
    info = a.info or [f"{rd}/review_info.json"]
    src_path = a.sources or f"{rd}/cand_sources.json"
    tw = load_map(tweets)
    inf = load_map(info)
    if os.path.exists(src_path):
        handles = json.load(open(src_path, encoding="utf-8"))
        if isinstance(handles, list):
            handles = {h: "" for h in handles}
    else:
        handles = {h: "" for h in list(tw) + [h for h in inf if h not in tw]}
    out_info, out_tw = build(handles, inf, tw, a.newest)
    oi = a.out_info or f"{rd}/cand_info.txt"
    ot = a.out_tweets or f"{rd}/cand_tweets.txt"
    Path(oi).write_text("\n".join(out_info), encoding="utf-8")
    Path(ot).write_text("\n".join(out_tw), encoding="utf-8")
    print(f"build_cand_timeline: handles={len(handles)} info={oi} tweets={ot}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
