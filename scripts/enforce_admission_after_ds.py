#!/usr/bin/env python3
"""Deterministic post-screen override, run AFTER DeepSeek screening (every round).

Background: R2759 sent DeepSeek the restored admission rule (ADMISSION_RULE.md,
user 2026-12-10 12:12 CST) verbatim, yet DeepSeek still left @superslimes on watch
because it had "no mint time / whitelist-open action". This script is the
mechanical backstop for that failure.

Rule implemented (ADMISSION_RULE.md):
  admit needs only (1) the project's own official X account and (2) very early and
  still participable. Missing mint/presale clock is NOT a reason to refuse.
  The official account's own preview (mint soon, coming soon, free mint, whitelist,
  waitlist, drops soon, opening soon, grab wl, soon on, on the way, ...) counts.
  Exclude: already launched / mint ended, personal account, game, infrastructure,
  third-party-only mentions, old projects.

What it does:
  For every candidate DeepSeek put in watch/reject:
    * skip if already in the library (data.json candidates);
    * skip if the DS reason or the official account's own evidence shows an
      exclusion (mint ended / launched / personal / game / infrastructure /
      third-party only / old);
    * override to admit only if the watch/reject reason is a clock/evidence
      style reason (no mint time, no clock, 简介无 mint 预告, 前轮 watch, ...)
      AND the official account's OWN bio / location / OWN (non-retweet) posts
      contain preview language.
  Retweets are never counted as the account's own preview.

Fixes 2026-12-10 (after R2760 / R2761):
  * Hole 1: "DS reason: bio-only / 0 posts" no longer blocks an override when the
    official account's OWN bio / location (or an own non-retweet post) contains
    preview language. 0 posts is not "no official self-description" when the bio
    itself is the preview. Infrastructure / studio DS reasons still exclude
    (e.g. @aevionlabs "Project 001 — Coming soon", @qwaddlepad, @buisb_ai).
  * Hole 2: no override to admit when the DS reason, or an own non-retweet post
    that is not followed by a newer own preview post, shows the participation
    window already closed (final snapshot, comment/WL locks in, deadline passed,
    已截止, 快照已过, closed applications). R2760 @h00dr00st is the example.
  * Hole 3 (R2762 @quantumratsnft): a bare "soon" no longer counts as preview
    language. Only preview phrases count: mint soon, coming soon, drops soon,
    dropping soon, opening soon, launch(ing) soon, soon on <X>, free mint,
    whitelist/waitlist/allowlist open, applications open/live, grab wl, vip list,
    on the way, secure your spots, 即将…, 敬请期待. A narrative closer "More soon",
    "Winners announced soon", "see you soon" is not a preview, and a bio
    "Coming On ?" is not "coming soon".
  It prints every override and every blocked near-miss, and writes a report JSON.
  It does NOT write data.json. The round executor adds the overridden cards.

Usage:
  python3 scripts/enforce_admission_after_ds.py \
      --decisions _rNNNN_x/ds_out_off.txt [--decisions other_ds.json ...] \
      --evidence _rNNNN_x/review_info.json --evidence _rNNNN_x/review_tweets.json \
      [--library data.json] [--report out.json] [--extra extra_evidence.json]

Decisions formats accepted:
  {"admit":[{handle,reason}], "watch":[...], "reject":[...]}
  [{"handle":..., "decision":"watch|reject|admit", "reason":...}, ...]
Evidence formats accepted (merged by handle):
  {handle: {"data": {description, location, ...}}}         (user/info)
  {handle: {"tweets": [...]}}  or  {handle: {"tweets": {"tweets": [...]}}}
  {handle: {"info": {"data": {...}}, "tweets": {...}}}     (leftovers_x.json)
  [{"handle":..., "bio":..., "profile":...}, ...]         (pending255.json)
"""
import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

CST = timezone(timedelta(hours=8))
ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- preview language
PREVIEW_PATTERNS = [
    r"mint\s*soon", r"coming\s*soon", r"drops?\s*soon", r"dropping\s*soon",
    r"opening\s*soon", r"launch(?:ing)?\s*soon", r"soon\s+on\b",
    # "coming on @Chain" is an official launch preview (Lion Hood bio
    # "Roaring Lions coming on @Robinhoodapp"). Require the @ so a bare
    # "Coming On ?" (R2762 @quantumratsnft bio) still does not count.
    r"coming\s+on\s+@",
    # Official mint-date announcement with a calendar date, e.g.
    # "Mint Date: 26th December 2026". "mint date TBA" does not match.
    r"mint\s*date\s*[:：]?\s*\d",
    # NOTE: no bare r"\bsoon\b". R2762 @quantumratsnft was overridden to admit only
    # because its narrative own post ended with "More soon" (bio "Coming On ?").
    # A bare "soon" without mint/coming/launch/drop/opening/whitelist context is not
    # an official preview (fix 2026-12-10 after R2762).
    r"free\s*mint", r"freemint", r"grab\s*(?:your\s*)?wl\b", r"\bwl\s*(?:is\s*)?open",
    r"whitelist\s*(?:is\s*)?(?:open|live)", r"waitlist\s*(?:is\s*)?(?:open|live)",
    r"allowlist\s*(?:is\s*)?(?:open|live)", r"applications?\s*(?:is\s*|are\s*)?(?:open|live)",
    r"vip\s*list", r"on\s+the\s+way", r"secure\s+your\s+spots?",
    r"即将(?:开|发|上|来|mint|铸造|开舱|开售)", r"敬请期待", r"免费\s*(?:mint|铸造|mint)",
    r"白名单(?:开放|开启)",
]
PREVIEW_RE = re.compile("|".join(f"(?:{p})" for p in PREVIEW_PATTERNS), re.I)

# Bare whitelist/waitlist/allowlist words: only count when they are part of a
# phrase, not a tag list like "nfts || gtds • fcfs • allowlist • waitlist".
BARE_LIST_RE = re.compile(r"\b(?:whitelist|waitlist|allowlist)\b", re.I)
TAG_SEPARATORS_RE = re.compile(r"[•|/·｜]")

# ---------------------------------------------------------------- exclusions
ENDED_RE = re.compile(
    r"mint\s*(?:已)?结束|mint\s*ended|mint\s*(?:is\s*)?(?:over|closed|sold\s*out)|"
    r"sold\s*out|售罄|已售罄|mint\s*complete|minted\s*out|全部打入池子|"
    r"已发币|已上线|token\s*(?:is\s*)?live|\$\w+\s+is\s+live|已开铸|开铸了|"
    r"mint\s*(?:is\s*)?live|public\s*mint\s*(?:is\s*)?live|\bminted\b|已铸造",
    re.I,
)
REASON_EXCLUSIONS = [
    ("mint ended / launched", re.compile(r"mint\s*结束|已结束|售罄|sold\s*out|已发币|已上线|已开铸|开铸|launched|上线了|mint\s*ended|mint\s*(?:is\s*)?live|public\s*mint|申请\s*/\s*快照已过|快照已过|已过|无开放入口", re.I)),
    ("personal", re.compile(r"个人号|personal", re.I)),
    ("game", re.compile(r"游戏|\bgame\b|gaming", re.I)),
    ("infrastructure", re.compile(r"基础设施|台子|launchpad|marketplace|发射台|rollup|\bL2\b|交易所|swap|defi|交易项目|预测市场|永续|服务|工作室|\bstudio\b", re.I)),
    ("unclear project nature", re.compile(r"属性与打新窗口不明|项目性质不明", re.I)),
    ("bio-only / 0 posts", re.compile(r"0\s*帖|仅\s*bio|无官方动作", re.I)),
    ("third-party only", re.compile(r"第三方|third[- ]party|路人|仅由第三方|社区号|聚合", re.I)),
    ("old project", re.compile(r"老项目|old\s*project", re.I)),
]
# Reasons that are "only because of missing clock / missing preview / prior watch".
CLOCK_REASON_RE = re.compile(
    r"mint\s*时间|钟点|具体时间|无时间|缺时间|时间未|未给出任何\s*mint|"
    r"无\s*mint\s*预告|简介无|没有.*预告|无参与信息|缺可参与入口|"
    r"白名单开放动作|前轮\s*watch|继续观察|仍观察|观察|"
    r"no\s*(?:mint\s*)?(?:time|clock|date)|missing\s*(?:mint\s*)?(?:time|clock)|"
    # "官号 0 帖，仅 bio …": bio-only is an evidence-style refusal, not an exclusion,
    # when the bio itself carries the official preview (fixed 2026-12-10 after R2761).
    r"0\s*帖|仅\s*bio|无官方动作|无官号(?:发布|发帖)",
    re.I,
)

# ---------------------------------------------------------------- closed window
# A participation window that already closed. Used on the DS reason and on the
# official account's own (non-retweet) posts. R2760: @h00dr00st was overridden to
# admit from the older 12-04 "application is Open" / "FREE MINT" posts although
# the DS reason said "GTD 申请与快照已于 12-06 截止" and later own posts said
# "Final snapshot in 8hrs" (12-06) and "Comment locks in 12 hrs" (12-08).
CLOSED_WINDOW_RE = re.compile(
    r"\bfinal\s*snapshot\b|"
    r"\b(?:comments?|wl|whitelist|applications?|spots?|entr(?:y|ies)|submissions?|registration)\s+(?:will\s+)?locks?\s+in\b|"
    r"\blocks?\s+in\s+(?:in\s+)?\d+\s*(?:h|hr|hrs|hour|hours|m|min|mins|minutes|d|day|days)\b|"
    r"\bsnapshot\s*(?:is\s*)?(?:done|closed|taken|complete)\b|"
    r"\bdeadline\s*(?:has\s*)?(?:passed|closed)\b|"
    r"\b(?:applications?|whitelist|allowlist|registration|wl|window|sale)\s*(?:is\s*|are\s*|has\s*)?closed\b|"
    r"已截止|截止了|已于[^，,。]{0,15}截止|快照已(?:过|完成|结束)|申请\s*/\s*快照已过|申请已关|评论.{0,6}锁定",
    re.I,
)
BIO_ONLY_LABEL = "bio-only / 0 posts"


def norm(h):
    return str(h or "").strip().lstrip("@").lower()


def load_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def parse_decisions(paths):
    out = {}
    for p in paths:
        d = load_json(p)
        rows = []
        if isinstance(d, dict):
            for bucket in ("admit", "watch", "reject"):
                for c in d.get(bucket) or []:
                    if isinstance(c, dict):
                        rows.append((bucket, c))
        elif isinstance(d, list):
            for c in d:
                if isinstance(c, dict):
                    rows.append((str(c.get("decision") or "").lower(), c))
        for bucket, c in rows:
            h = norm(c.get("handle"))
            if not h:
                continue
            dec = bucket if bucket in ("admit", "watch", "reject") else str(c.get("decision") or "").lower()
            rec = {"handle": c.get("handle"), "decision": dec, "reason": c.get("reason") or "",
                   "name": c.get("name") or c.get("projectName") or "", "src": str(p)}
            # keep the strictest? keep all; prefer later file only if same decision
            out.setdefault(h, []).append(rec)
    return out


def _tweets_list(v):
    if isinstance(v, dict):
        x = v.get("tweets", v)
        if isinstance(x, dict):
            x = x.get("tweets", [])
        return x if isinstance(x, list) else []
    return v if isinstance(v, list) else []


def _is_retweet(t):
    txt = t.get("text") or ""
    return txt.startswith("RT @") or bool(t.get("retweeted_tweet"))


def collect_evidence(paths):
    ev = {}

    def slot(h):
        return ev.setdefault(norm(h), {"bio": [], "location": [], "own": [], "rt": 0, "statusesCount": None})

    for p in paths:
        d = load_json(p)
        items = []
        if isinstance(d, dict):
            items = list(d.items())
        elif isinstance(d, list):
            items = [(x.get("handle"), x) for x in d if isinstance(x, dict)]
        for h, v in items:
            if not h or not isinstance(v, dict):
                continue
            s = slot(h)
            # profile
            prof = None
            if isinstance(v.get("info"), dict):
                prof = v["info"].get("data", v["info"])
            elif isinstance(v.get("data"), dict):
                prof = v["data"]
            elif "description" in v:
                prof = v
            if isinstance(prof, dict):
                if isinstance(prof.get("user"), dict):
                    prof = prof["user"]
                if prof.get("description"):
                    s["bio"].append(prof["description"])
                if prof.get("location"):
                    s["location"].append(prof["location"])
                if prof.get("statusesCount") is not None:
                    s["statusesCount"] = prof.get("statusesCount")
            if v.get("bio"):
                s["bio"].append(v["bio"])
            if v.get("profile"):
                s["bio"].append(v["profile"])
            for t in _tweets_list(v.get("tweets")) if "tweets" in v else []:
                if not isinstance(t, dict):
                    continue
                if _is_retweet(t):
                    s["rt"] += 1
                else:
                    key = t.get("id") or (t.get("createdAt"), t.get("text"))
                    if key in s.setdefault("_ownKeys", set()):
                        continue
                    s["_ownKeys"].add(key)
                    s["own"].append({"id": t.get("id"), "createdAt": t.get("createdAt"), "text": t.get("text") or ""})
    return ev


def library_handles(path):
    if not path or not Path(path).exists():
        return set()
    d = load_json(path)
    hs = set()
    for c in d.get("candidates") or []:
        for k in ("handle", "twitter"):
            if c.get(k):
                hs.add(norm(c[k]))
        lx = (c.get("links") or {}).get("x") or (c.get("links") or {}).get("twitter") or ""
        m = re.search(r"(?:x|twitter)\.com/([A-Za-z0-9_]+)", lx)
        if m:
            hs.add(m.group(1).lower())
    return hs


def parse_time(s):
    if not s:
        return None
    for fmt in ("%a %b %d %H:%M:%S %z %Y", "%Y-%m-%dT%H:%M:%S.%fZ", "%Y-%m-%dT%H:%M:%SZ"):
        try:
            dt = datetime.strptime(str(s), fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt
        except Exception:
            pass
    return None


def preview_hits(text, allow_bare_list):
    hits = [m.group(0) for m in PREVIEW_RE.finditer(text or "")]
    if allow_bare_list:
        hits += [m.group(0) for m in BARE_LIST_RE.finditer(text or "")]
    return hits


def judge(h, decisions, ev, lib):
    res = {"handle": "@" + h, "dsDecisions": [{"decision": d["decision"], "reason": d["reason"], "src": d["src"]} for d in decisions]}
    non_admit = [d for d in decisions if d["decision"] in ("watch", "reject")]
    if any(d["decision"] == "admit" for d in decisions) and not non_admit:
        res["result"] = "keep (DS admit)"
        return res
    # If one DS pass said admit but a later pass said watch/reject, the later
    # non-admit is what kept it out of the library; judge that non-admit.
    if not non_admit:
        res["result"] = "skip (no watch/reject decision)"
        return res
    if h in lib:
        res["result"] = "skip (already in library)"
        return res
    e = ev.get(h) or {"bio": [], "location": [], "own": [], "rt": 0}
    own_texts = [t["text"] for t in e["own"]]
    bio_texts = list(dict.fromkeys(e["bio"]))
    loc_texts = list(dict.fromkeys(e["location"]))

    # ---- own preview evidence: own (non-retweet) posts; the account's OWN bio /
    # location. Bio counts even when the account has 0 posts: the bio itself can
    # be the official preview (GoblinVerse "Coming soon on @ethereum", Holdryn
    # "3500 free mint ... launching soon", Premonkeys "Opening soon", Mutro
    # "3333 freemints"). A bare tag list ("gtds • fcfs • allowlist • waitlist")
    # is not a preview.
    hits = []
    own_preview_times = []
    for t in e["own"]:
        ph = preview_hits(t["text"], allow_bare_list=False)
        for x in ph:
            hits.append({"where": "own post", "id": t.get("id"), "createdAt": t.get("createdAt"), "phrase": x})
        if ph:
            own_preview_times.append(parse_time(t.get("createdAt")))
    own_post_count = len(own_texts)
    bio_preview = False
    for label, texts in (("bio", bio_texts), ("location", loc_texts)):
        for tx in texts:
            tag_list = len(TAG_SEPARATORS_RE.findall(tx)) >= 2
            found = preview_hits(tx, allow_bare_list=False)
            if not tag_list and own_post_count > 0:
                found += [x for x in preview_hits(tx, allow_bare_list=True) if x not in found]
            for x in found:
                hits.append({"where": label, "phrase": x})
                bio_preview = True
    res["ownPosts"] = own_post_count
    res["retweets"] = e["rt"]

    # ---- exclusions from DS reason
    excl = []
    bio_only_flag = False
    for d in non_admit:
        for label, rx in REASON_EXCLUSIONS:
            if rx.search(d["reason"] or ""):
                if label == BIO_ONLY_LABEL:
                    bio_only_flag = True
                    continue
                excl.append(f"DS reason: {label}")
    if bio_only_flag:
        if bio_preview or hits:
            res["bioOnlyWaived"] = "official bio/location itself has preview language; 0 posts is not 'no official self-description'"
        else:
            excl.append(f"DS reason: {BIO_ONLY_LABEL}")
    # ---- exclusions from the account's own posts (mint ended / launched)
    for t in own_texts:
        m = ENDED_RE.search(t)
        if m:
            excl.append(f"own post: ended/launched 「{m.group(0)}」")
            break
    # ---- closed participation window (DS reason, or a later own post)
    closed = []
    for d in non_admit:
        m = CLOSED_WINDOW_RE.search(d["reason"] or "")
        if m:
            closed.append(f"DS reason: window closed 「{m.group(0)}」")
    closed_posts = []
    for t in e["own"]:
        m = CLOSED_WINDOW_RE.search(t["text"])
        if m:
            closed_posts.append((parse_time(t.get("createdAt")), t, m.group(0)))
    if closed_posts:
        known_prev = [x for x in own_preview_times if x is not None]
        latest_prev = max(known_prev) if known_prev else None
        for ct, t, phrase in closed_posts:
            # A closed-window own post blocks unless a strictly newer own post
            # carries a fresh preview (window reopened).
            if latest_prev is not None and ct is not None and latest_prev > ct:
                res.setdefault("closedWindowSuperseded", []).append(
                    f"own post {t.get('createdAt')} 「{phrase}」 older than newer own preview")
                continue
            closed.append(f"own post {t.get('createdAt')}: window closed 「{phrase}」")
    if closed:
        excl.extend(closed)
    if excl:
        res["result"] = "no override (excluded: " + "; ".join(dict.fromkeys(excl)) + ")"
        return res

    # reason must be a clock / missing-preview / prior-watch / bio-only style reason
    clockish = [d for d in non_admit if CLOCK_REASON_RE.search(d["reason"] or "")]
    if not clockish:
        res["result"] = "no override (DS reason is not a missing-clock / prior-watch reason)"
        return res

    if not hits:
        why = "no own preview (own bio / own non-retweet posts have no preview language)"
        if e["rt"] and not own_post_count:
            why += f"; timeline is retweets only ({e['rt']} RT)"
        res["result"] = "no override (" + why + ")"
        return res
    seen = set(); uniq = []
    for x in hits:
        k = (x["where"], x["phrase"].lower())
        if k not in seen:
            seen.add(k); uniq.append(x)
    # show bio/location hits first so a bio-only preview is visible in the log
    uniq.sort(key=lambda x: 0 if x["where"] in ("bio", "location") else 1)
    res["previewHits"] = uniq[:6]
    res["result"] = "OVERRIDE watch/reject -> admit"
    res["override"] = True
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--decisions", action="append", required=True)
    ap.add_argument("--evidence", action="append", default=[])
    ap.add_argument("--library", default=str(ROOT / "data.json"))
    ap.add_argument("--report", default=None)
    ap.add_argument("--only", action="append", default=[], help="limit printed rows to these handles")
    a = ap.parse_args()

    decisions = parse_decisions(a.decisions)
    ev = collect_evidence(a.evidence)
    lib = library_handles(a.library)
    rows = []
    for h, ds in decisions.items():
        rows.append(judge(h, ds, ev, lib))
    overrides = [r for r in rows if r.get("override")]
    only = {norm(x) for x in a.only}
    for r in rows:
        if only and norm(r["handle"]) not in only:
            continue
        if r["result"].startswith("keep") or r["result"].startswith("skip (no"):
            continue
        extra = ""
        if r.get("previewHits"):
            extra = " | preview: " + ", ".join(f"{x['where']}:「{x['phrase']}」" for x in r["previewHits"])
        print(f"{r['handle']}: {r['result']}{extra}")
    print(f"enforce_admission_after_ds: candidates={len(rows)} overrides={len(overrides)} "
          f"overrideHandles={[r['handle'] for r in overrides]}")
    if a.report:
        Path(a.report).write_text(json.dumps({
            "generatedAtCST": datetime.now(CST).strftime("%Y-%m-%d %H:%M CST"),
            "decisions": a.decisions, "evidence": a.evidence, "library": a.library,
            "overrides": overrides, "rows": rows,
        }, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
