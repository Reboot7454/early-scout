#!/usr/bin/env python3
"""Promote project handles found by the keyword lanes into the DeepSeek candidate set.

Why: since about R2758 the DeepSeek shortlist (cand_sources.json) was built only from
the previous round's watchlist, Discord and the follow graph. The keyword-lane search
(GetXAPI kwcore_* / kwthin_* / men_*: 打新, 挖矿, 台子/Meme, GO盘, Elysium, LayerZero,
BTC, GIWA, Tape/电路, DogeEVM, Starknet) did run, but the project accounts it found
never reached screening, so new cards drifted to NFT / inscription whitelist only.
Example R2764: 挖矿 19 unknown posts, 台子/Meme 20 unknown posts, 0 of them screened.
@Bank_of_eth (挖矿 reviewer) linked official @Tecnocoindev; 台子/Meme list posts by
@ahmedrazaeth / @KYY_NFT_ named @Fateondotfun, @eternamarkets, @Icarus_Fi, @AnthroAnts.

What it does (offline, read-only on inputs, never writes data.json):
  * reads the round's saved keyword results: <round-dir>/getxapi_raw.json (raw
    GetXAPI responses: author bio, entities.user_mentions, quoted_tweet, isReply)
    and/or <round-dir>/rows.json (flat rows: lane/qid/h/txt/urls);
  * only keyword-lane queries are used (qid prefix kwcore_ / kwthin_ / men_);
    UF / 必盯 user-tweets are ignored (those accounts are already watched);
  * extracts PROJECT handles with evidence tiers, preferring the official project
    account named in the post over the poster:
      A 帖内官方 X 链接   urls x.com/<handle> / "X: @handle" / "Twitter: @handle"
      B 清单条目         "1. @handle ..." / "@handle – desc" / "Follow @handle"
                         in a list/watchlist post ("early projects", "watchlist"...)
      C 引用的官号帖     quoted_tweet author != poster
      D 项目介绍式提及   non-reply post, @handle as subject ("@handle is a ...",
                         "@handle launchpad", "building @handle")
      E 发帖号自述       the poster itself, only if its bio reads like a project
                         account (not KOL / content creator / reviewer) and the
                         post talks about its own product in first person or the
                         poster handle matches the product name
    Reply-prefix @mentions (the people being replied to) are never project evidence.
    A poster that is a reviewer / list / recap account is never promoted as the
    project when the post points at other accounts.
  * drops handles already in the data.json library (candidate cards: id, handle,
    twitter, links.x/twitter), reserved X paths, and big platform / chain accounts
    (Enter_Elysium, GIWA_by_Upbit, Starknet, DogeOS, RobinhoodApp, ...);
  * marks NFT-looking projects (nft / pfp / collection / ordinals inscription) so
    the RESULT can report non-NFT promotions separately;
  * flags projects that a review names with only a website / GitHub (no X handle),
    e.g. Nember, PowMachina, WINEX, Zycord, AMEIXA, as unresolvedProjects.

Output: <round-dir>/keyword_promoted.json and keyword_promoted.txt. Prints
`keywordPromoted=<n> nonNft=<m>` for RESULT.

Usage:
  python3 scripts/promote_keyword_candidates.py --round-dir _rNNNN_x \
      [--raw _rNNNN_x/getxapi_raw.json] [--rows _rNNNN_x/rows.json] \
      [--library data.json] [--min-tier D] [--max 40]
"""
import argparse
import json
import os
import re
import sys
from collections import OrderedDict, defaultdict

KW_PREFIXES = ("kwcore_", "kwthin_", "men_")
LANE_PRIORITY = ["挖矿", "台子/Meme", "CAS20", "GO盘", "Elysium", "LayerZero", "BTC", "GIWA", "Tape/电路", "DogeEVM", "Starknet", "打新"]
TIER_ORDER = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}
TIER_LABEL = {
    "A": "帖内官方 X 链接",
    "B": "清单条目",
    "C": "引用的官号帖",
    "D": "项目介绍式提及",
    "E": "发帖号自述",
    "F": "帖内 status 链接的作者（弱）",
    "G": "周报/■ 条目（弱）",
}
TIER_ORDER["F"] = 5
TIER_ORDER["G"] = 6

RESERVED_X = {
    "i", "intent", "home", "search", "share", "hashtag", "explore", "settings",
    "messages", "notifications", "compose", "login", "signup", "tos", "privacy",
    "about", "download", "jobs", "privacy", "account",
}

# Big platforms / chains / exchanges / media: never a "new early project" by themselves.
PLATFORM_HANDLES = {
    h.lower() for h in """
    Enter_Elysium Kinetiq_xyz GIWA_by_Upbit Official_Upbit Starknet StarknetFndn StarkWareLtd
    DogeOS LayerZero_Core RobinhoodApp RobinhoodCrypto vladtenev johannkerbrat binance BNBCHAIN
    opensea base arbitrum injective Polymarket HyperliquidX sushiswap CoWSwap fraxfinance Morpho
    Blizzard_Ent Warcraft discord X wublockchain12 BitcoinMagazine DocumentingBTC KaitoAI
    justinsuntron WrappedBTC EliBenSasson myBraavos ready__x MyDogeCTO MyDoge MyDogeUpdate
    fireblocks coinbase kraken okx bybit BitgetWallet uniswap Uniswap pancakeswap
    cz_binance binancezh BinanceWallet heyibinance
    """.split()
}

REVIEWER_BIO = re.compile(
    r"\b(kol|content creator|content maker|influencer|alpha hunter|airdrop hunter|reviewer|"
    r"analyst|researcher|trader|ambassador|news|recap|daily|insider|promot|marketing|"
    r"community manager|community builder|writer|degen|gems?)\b|评测|日报|资讯|布道",
    re.I,
)
PROJECT_BIO = re.compile(
    r"\b(launchpad|launch pad|protocol|network|chain|layer\s?[12]|l1|l2|dex|exchange|perps?|"
    r"miner|mining|pow|proof[- ]of[- ]work|platform|app|marketplace|wallet|bridge|oft|"
    r"official|ecosystem|pad|meme|token|nft|collection|fair[- ]launch|defi|ai agents?|"
    r"cas20|cas-?20|rwa|stablecoin|compliant asset|bep-?702|bep-?703)\b|"
    r"发币|台子|挖矿|协议|官方",
    re.I,
)
REVIEW_POST = re.compile(
    r"found another|daily early projects|brand new early projects|watchlist|weekly recap|"
    r"early gems|worth keeping an eye|let me tell|review|deep dive|breakdown|thread\b|"
    r"\bmeet [A-Z]|早报|盘点|整理",
    re.I,
)
LIST_POST = re.compile(
    r"early projects|watchlist|brand new|projects? to (?:watch|keep)|gems|list of|"
    r"top \d+|\d+ (?:brand new |early )?projects|盘点|清单",
    re.I,
)
FIRST_PERSON = re.compile(
    r"\b(introducing|we built|we are building|we're building|we launched|we are launching|"
    r"we're launching|we(?:'ve| have) built|our (?:launchpad|protocol|miner|chain|app|platform|token|engine)|"
    r"building\s+(?:the\s+|a\s+|an\s+)?(?:first\s+|new\s+)?(?:cas20|launchpad|protocol|dex|meme|platform)|"
    r"announcing)\b|我们",
    re.I,
)
NFT_HINT = re.compile(
    r"\b(nfts?|pfp|pfps|collection|ordinals?|inscriptions?|free mint|wl spots?|whitelist spots?)\b|铭文",
    re.I,
)

X_URL = re.compile(
    r"(?:https?://)?(?:www\.|mobile\.)?(?:x|twitter)\.com/([A-Za-z0-9_]{1,15})(?:/(status(?:es)?)/\d+)?/?(?=$|[?#\s\"'\)\]])",
    re.I,
)
X_LABEL = re.compile(
    r"(?:\bX|Twitter|推特|𝕏)\s*[:：]\s*(?:(?:https?://)?(?:www\.)?(?:x|twitter)\.com/)?@?([A-Za-z0-9_]{1,15})\b",
    re.I,
)
MENTION = re.compile(r"(?<![\w/])@([A-Za-z0-9_]{1,15})\b")
NUM_ITEM = re.compile(
    r"(?:^|[\s\|])(?:\d{1,2}\s*[\.\)、:：]|[①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳]|[-•▸>])\s*@([A-Za-z0-9_]{1,15})\b"
)
SQUARE_ITEM = re.compile(r"(?:^|[\s\|])[▪■]\s*@([A-Za-z0-9_]{1,15})\b")
RECAP_POST = re.compile(r"weekly recap|周报|\brecap\b", re.I)
DASH_ITEM = re.compile(r"(?:^|\s)@([A-Za-z0-9_]{1,15})\s*[–—\-]\s+\S")
FOLLOW_CTA = re.compile(r"\b(?:follow)\s+@([A-Za-z0-9_]{1,15})\b|关注\s*@([A-Za-z0-9_]{1,15})\b", re.I)
SUBJECT = re.compile(
    r"(?:^|\s)@([A-Za-z0-9_]{1,15})\s+(?:is|are|just|has|have|will|launched|launching|built|building|"
    r"introduces|introduced|announced|opened|released)\b",
    re.I,
)
SUBJECT_NOUN = re.compile(
    r"(?:^|\s)@([A-Za-z0-9_]{1,15})\s+(?:launchpad|protocol|miner|mining|chain|pad|dex|exchange|"
    r"network|marketplace|wallet|app|platform)\b",
    re.I,
)
REPLY_PREFIX = re.compile(r"^\s*(?:@[A-Za-z0-9_]{1,15}\s*)+")


def norm(h):
    if not h:
        return ""
    h = str(h).strip()
    m = re.search(r"(?:x|twitter)\.com/(\w+)", h, re.I)
    if m:
        h = m.group(1)
    return h.lstrip("@").strip()


def valid_handle(h):
    return bool(h) and re.fullmatch(r"[A-Za-z0-9_]{1,15}", h) is not None and h.lower() not in RESERVED_X


def load_json(p):
    if p and os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return None


def library_handles(data):
    cards = set()
    if not isinstance(data, dict):
        return cards
    for c in data.get("candidates") or []:
        if not isinstance(c, dict):
            continue
        if isinstance(c.get("id"), str):
            cards.add(c["id"].lower())
        for k in ("handle", "twitter"):
            v = c.get(k)
            if isinstance(v, str) and v.strip():
                cards.add(norm(v).lower())
        links = c.get("links")
        if isinstance(links, dict):
            for v in links.values():
                if isinstance(v, str):
                    for h in re.findall(r"(?:x|twitter)\.com/(\w+)", v, re.I):
                        if h.lower() not in RESERVED_X:
                            cards.add(h.lower())
    return cards


def lane_of_qid(qid, plan_lanes):
    if qid in plan_lanes:
        return plan_lanes[qid]
    for p in KW_PREFIXES:
        if qid.startswith(p):
            return qid[len(p):]
    return qid


def posts_from_raw(raw, plan_lanes):
    posts = []
    for qid, v in (raw or {}).items():
        if not qid.startswith(KW_PREFIXES):
            continue
        resp = v.get("resp") if isinstance(v, dict) else None
        if not isinstance(resp, dict) or resp.get("_error"):
            continue
        for t in resp.get("tweets") or []:
            if not isinstance(t, dict):
                continue
            a = t.get("author") if isinstance(t.get("author"), dict) else {}
            ent = t.get("entities") if isinstance(t.get("entities"), dict) else {}
            urls = []
            for u in ent.get("urls") or []:
                if isinstance(u, dict):
                    urls.append(u.get("expanded_url") or u.get("url") or "")
            mentions = [m.get("screen_name") for m in ent.get("user_mentions") or [] if isinstance(m, dict)]
            q = t.get("quoted_tweet") if isinstance(t.get("quoted_tweet"), dict) else None
            qa = ""
            qt = ""
            if q:
                qauth = q.get("author") if isinstance(q.get("author"), dict) else {}
                qa = qauth.get("userName") or qauth.get("username") or ""
                qt = q.get("text") or ""
            posts.append({
                "qid": qid,
                "lane": lane_of_qid(qid, plan_lanes),
                "id": str(t.get("id") or ""),
                "author": norm(a.get("userName") or a.get("username") or t.get("userName") or ""),
                "authorBio": a.get("description") or "",
                "authorName": a.get("name") or "",
                "authorSite": a.get("website") or "",
                "text": t.get("text") or "",
                "urls": urls,
                "mentions": [norm(m) for m in mentions if m],
                "isReply": bool(t.get("isReply")),
                "replyTo": t.get("inReplyToUsername") or "",
                "quotedAuthor": norm(qa),
                "quotedText": qt,
                "createdAt": t.get("createdAt") or "",
            })
    return posts


def posts_from_rows(rows, plan_lanes):
    posts = []
    for r in rows or []:
        if not isinstance(r, dict):
            continue
        qid = r.get("qid") or ""
        if not qid.startswith(KW_PREFIXES):
            continue
        txt = r.get("txt") or ""
        posts.append({
            "qid": qid,
            "lane": r.get("lane") or lane_of_qid(qid, plan_lanes),
            "id": "",
            "author": norm(r.get("h")),
            "authorBio": "",
            "authorName": "",
            "authorSite": "",
            "text": txt,
            "urls": list(r.get("urls") or []),
            "mentions": [norm(m) for m in MENTION.findall(txt)],
            "isReply": bool(REPLY_PREFIX.match(txt)),
            "replyTo": "",
            "quotedAuthor": "",
            "quotedText": "",
            "createdAt": r.get("t") or "",
        })
    return posts


NEXT_ITEM = re.compile(r"(?:\d{1,2}\s*[\.\)、]\s*@|(?:^|\s)[•▸>■▪]\s*@|\s@[A-Za-z0-9_]{1,15}\s*[–—\-·]\s)", re.M)


def parse_ts(s):
    from datetime import datetime, timezone
    for fmt in ("%a %b %d %H:%M:%S %z %Y", "%Y-%m-%dT%H:%M:%S.%fZ", "%Y-%m-%dT%H:%M:%SZ"):
        try:
            dt = datetime.strptime(s or "", fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.timestamp()
        except Exception:
            pass
    return 0.0


def reply_prefix_handles(text):
    m = REPLY_PREFIX.match(text or "")
    if not m:
        return set()
    return {h.lower() for h in MENTION.findall(m.group(0))}


def stem(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def author_is_reviewer(p):
    bio = p["authorBio"] or ""
    if REVIEWER_BIO.search(bio) and not PROJECT_BIO.search(bio):
        return True
    if REVIEW_POST.search(p["text"] or ""):
        return True
    return False


def extract(p):
    """Return list of (handle, tier, why, pos) for one post."""
    out = []
    author = p["author"]
    text = p["text"] or ""
    reply_heads = reply_prefix_handles(text)
    if p.get("replyTo"):
        reply_heads.add(norm(p["replyTo"]).lower())
    recap = bool(RECAP_POST.search(text[:300]))

    def add(h, tier, why, pos):
        if valid_handle(h) and h.lower() != author.lower():
            out.append((h, tier, why, pos))

    # A: explicit official X profile link in urls / "X: @handle"
    n_status = sum(1 for u in p["urls"] if (X_URL.search(u or "") and X_URL.search(u or "").group(2)))
    for u in p["urls"]:
        m = X_URL.search(u or "")
        if not m:
            continue
        h = m.group(1)
        if m.group(2):
            if n_status >= 3:
                continue  # digest / 早报 citing many posts
            add(h, "F", f"帖内引用 status 链接 x.com/{h}/status/…", len(text))
        else:
            add(h, "A", f"帖内主页链接 x.com/{h}", len(text))
    for m in X_LABEL.finditer(text):
        add(m.group(1), "A", f"帖内标注 X: @{m.group(1)}", m.start())

    # B: list entries (numbered, bullet, "@handle – desc", line-start "@handle - x | y", follow CTA)
    is_list = bool(LIST_POST.search(text))
    for m in NUM_ITEM.finditer(text):
        h = m.group(1)
        if h.lower() in reply_heads:
            continue
        add(h, "G" if recap else "B", "编号/项目符号清单条目" + ("（周报）" if recap else ""), m.start())
    for m in SQUARE_ITEM.finditer(text):
        h = m.group(1)
        if h.lower() in reply_heads:
            continue
        add(h, "G", "■ 周报条目", m.start())
    dash_all = list(DASH_ITEM.finditer(text))
    for m in dash_all:
        h = m.group(1)
        if h.lower() in reply_heads:
            continue
        line_start = text.rfind("\n", 0, m.start()) + 1
        at_line_start = text[line_start:m.start()].strip() == ""
        if is_list or len(dash_all) >= 2 or at_line_start:
            add(h, "G" if recap else "B", "清单条目「@handle – 介绍」", m.start())
    for m in FOLLOW_CTA.finditer(text):
        h = m.group(1) or m.group(2)
        add(h, "B", f"帖内引导 Follow @{h}", m.start())

    # C: quoted tweet author
    qa = p.get("quotedAuthor") or ""
    if qa and qa.lower() != author.lower():
        add(qa, "C", f"引用了 @{qa} 的帖子", len(text))

    # D: subject-style mention in a non-reply post
    if not p.get("isReply") or not reply_heads:
        for rx, label in ((SUBJECT, "@handle 作主语介绍"), (SUBJECT_NOUN, "@handle + 产品名词")):
            for m in rx.finditer(text):
                h = m.group(1)
                if h.lower() in reply_heads:
                    continue
                add(h, "D", label, m.start())

    # E: poster itself as project (only if the post points at no other project account)
    others = {h.lower() for h, _, _, _ in out if h.lower() not in PLATFORM_HANDLES}
    if author and valid_handle(author) and not others and not p.get("isReply"):
        bio = p["authorBio"] or ""
        reviewer = author_is_reviewer(p)
        project_bio = bool(PROJECT_BIO.search(bio)) and not REVIEWER_BIO.search(bio)
        first = bool(FIRST_PERSON.search(text))
        a_stem = stem(author)
        name_match = False
        if len(a_stem) >= 4:
            for w in re.findall(r"[A-Za-z][A-Za-z0-9\.\-]{3,}", text[:300]):
                ws = stem(w)
                if ws and (ws == a_stem or (len(ws) >= 4 and (a_stem.startswith(ws) or ws.startswith(a_stem)))):
                    name_match = True
                    break
        site = stem(re.sub(r"^https?://(www\.)?", "", p.get("authorSite") or "").split("/")[0].split(".")[0])
        site_match = bool(site) and len(site) >= 4 and (site in a_stem or a_stem in site)
        review_of_other = bool(TITLE_PROJECT.search(text[:400])) and not name_match
        if (not reviewer and project_bio and (first or name_match or site_match)
                and not review_of_other):
            why = []
            if project_bio:
                why.append("发帖号 bio 像项目号")
            if site_match:
                why.append("资料网站与号名一致")
            if first:
                why.append("帖子第一人称介绍自身产品")
            if name_match:
                why.append("帖内产品名与号名一致")
            out.append((author, "E", "；".join(why), 0))
    return out


TITLE_PROJECT = re.compile(
    r"(?:^|\s)(?:\d/\d\s+)?(?:Meet\s+)?([A-Z][A-Za-z0-9]{2,}(?:\s[A-Z][A-Za-z0-9]+)?)\s*\(\$?[A-Z][A-Za-z0-9 \-]{1,24}\)\s*[-–—|:]"
)
SITE_SKIP = re.compile(r"(?:x|twitter)\.com|t\.co|github\.com|bitcointalk|discord|doi\.org|coingecko|producthunt|youtube|t\.me|techenclave", re.I)


GENERIC_NAMES = {"ethereum", "bitcoin", "solana", "starknet", "base", "dogecoin", "kaspa", "monero"}
AMEIXA_STYLE = re.compile(r"(?:^|\s)\d/\d+\s+[^\n]{0,40}?\b([A-Z]{3,}[A-Za-z0-9]*)\s+(?:lets|is|allows)\b")


def unresolved_projects(p, promoted_handles):
    """Review names 'Project ($TICK)' but gives only website/github, no X handle."""
    text = p["text"] or ""
    res = []
    titles = TITLE_PROJECT.findall(text[:400])
    if not titles:
        m = AMEIXA_STYLE.search(text[:300])
        if m:
            titles = [m.group(1)]
    if not titles:
        return res
    x_links = [h for h, _, _ in promoted_handles]
    if x_links:
        return res
    sites = []
    for u in p["urls"]:
        if u and not SITE_SKIP.search(u):
            m = re.match(r"https?://([^/:]+)", u)
            if m:
                sites.append(m.group(1).lower())
    for name in titles[:1]:
        if name.strip().lower() in GENERIC_NAMES:
            continue
        if stem(name) and stem(name) in stem(p["author"]):
            continue  # the poster itself (already tier E candidate)
        res.append({"project": name.strip(), "poster": p["author"], "lane": p["lane"],
                    "websites": sorted(set(sites))[:4], "postTime": p["createdAt"]})
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--round-dir", required=True)
    ap.add_argument("--raw", action="append", default=[])
    ap.add_argument("--rows", action="append", default=[])
    ap.add_argument("--library", default="data.json")
    ap.add_argument("--tiers", default="ABCE",
                    help="evidence tiers to promote (default ABCE; D=项目介绍式提及/多为周报, F=status 引用, G=■ 周报 默认不提升)")
    ap.add_argument("--min-tier", default=None, choices=list("ABCDEFG"),
                    help="legacy: keep tiers A..this one (overrides --tiers)")
    ap.add_argument("--max", type=int, default=0,
                    help="cap promoted handles, best first, round-robin by lane (0 = no cap)")
    ap.add_argument("--out-json", default=None)
    ap.add_argument("--out-txt", default=None)
    args = ap.parse_args()

    rd = args.round_dir
    raws = args.raw or [os.path.join(rd, "getxapi_raw.json")]
    rowss = args.rows or [os.path.join(rd, "rows.json")]
    plan = load_json(os.path.join(rd, "plan.json")) or {}
    plan_lanes = {q.get("id"): q.get("lane") for q in plan.get("queries", []) if isinstance(q, dict)}

    posts = []
    seen_ids = set()
    used = []
    for f in raws:
        raw = load_json(f)
        if raw:
            used.append(f)
            for p in posts_from_raw(raw, plan_lanes):
                key = p["id"] or (p["author"], p["text"][:80])
                if key in seen_ids:
                    continue
                seen_ids.add(key)
                posts.append(p)
    if not posts:
        for f in rowss:
            rows = load_json(f)
            if rows:
                used.append(f)
                for p in posts_from_rows(rows, plan_lanes):
                    key = (p["author"], p["text"][:80])
                    if key in seen_ids:
                        continue
                    seen_ids.add(key)
                    posts.append(p)
    if not posts:
        print("no keyword-lane posts found", file=sys.stderr)

    lib = library_handles(load_json(args.library))
    if args.min_tier:
        allowed = {t for t in TIER_ORDER if TIER_ORDER[t] <= TIER_ORDER[args.min_tier]}
    else:
        allowed = {t.strip().upper() for t in args.tiers if t.strip()}

    cand = OrderedDict()
    skipped_lib = defaultdict(set)
    skipped_platform = set()
    unresolved = []
    lane_posts = defaultdict(int)
    for p in posts:
        lane_posts[p["lane"]] += 1
        found = extract(p)
        for h, tier, why, pos in found:
            hl = h.lower()
            if tier not in allowed:
                continue
            if hl in PLATFORM_HANDLES:
                skipped_platform.add(h)
                continue
            if hl in lib:
                skipped_lib[h].add(p["lane"])
                continue
            c = cand.get(hl)
            if c is None:
                c = cand[hl] = {"handle": "@" + h, "tier": tier, "lanes": [], "evidence": [], "posters": [], "latestPostTs": 0.0,
                                "nftHint": False, "snippets": [], "pos": pos}
            if TIER_ORDER[tier] < TIER_ORDER[c["tier"]]:
                c["tier"] = tier
                c["pos"] = pos
            if p["lane"] not in c["lanes"]:
                c["lanes"].append(p["lane"])
            ev = f"{TIER_LABEL[tier]}：{why}（@{p['author']} {p['createdAt']}）"
            if ev not in c["evidence"]:
                c["evidence"].append(ev)
            if p["author"] and p["author"] not in c["posters"]:
                c["posters"].append(p["author"])
            c["latestPostTs"] = max(c["latestPostTs"], parse_ts(p["createdAt"]))
            # context around the handle for NFT hint
            ctx = p["text"]
            idx = ctx.lower().find(hl)
            if idx >= 0:
                end = idx + len(hl) + 220
                nxt = NEXT_ITEM.search(ctx, idx + len(hl) + 1)
                if nxt:
                    end = min(end, nxt.start())
                ctx = ctx[idx: end]
            elif p.get("quotedAuthor", "").lower() == hl:
                ctx = p.get("quotedText") or ctx
            snip = re.sub(r"\s+", " ", ctx)[:240]
            if snip and snip not in c["snippets"]:
                c["snippets"].append(snip)
            if NFT_HINT.search(ctx) or NFT_HINT.search(p.get("quotedText") or "" if p.get("quotedAuthor", "").lower() == hl else ""):
                c["nftHint"] = True
        unresolved.extend(unresolved_projects(p, [(h, t, w) for h, t, w, _ in found if t == "A"]))

    # rank within a lane: stronger tier first, then newer source post
    ranked = sorted(cand.values(), key=lambda c: (TIER_ORDER[c["tier"]], -c["latestPostTs"], c.get("pos", 0), c["handle"].lower()))
    # round-robin across keyword lanes so one noisy lane (e.g. a digest) cannot
    # crowd out 挖矿 / 台子/Meme projects
    per_lane = OrderedDict()
    for c in ranked:
        per_lane.setdefault(c["lanes"][0] if c["lanes"] else "?", []).append(c)
    lane_order = [l for l in LANE_PRIORITY if l in per_lane] + [l for l in per_lane if l not in LANE_PRIORITY]
    promoted = []
    i = 0
    while len(promoted) < len(ranked):
        progressed = False
        for l in lane_order:
            if i < len(per_lane[l]):
                promoted.append(per_lane[l][i])
                progressed = True
        if not progressed:
            break
        i += 1
    if args.max and args.max > 0:
        overflow = promoted[args.max:]
        promoted = promoted[: args.max]
    else:
        overflow = []

    by_lane = defaultdict(list)
    for c in promoted:
        by_lane[c["lanes"][0] if c["lanes"] else "?"].append(c["handle"])
    non_nft = [c for c in promoted if not c["nftHint"]]

    # dedupe unresolved
    unres = OrderedDict()
    for u in unresolved:
        unres.setdefault(u["project"].lower(), u)

    result = {
        "roundDir": rd,
        "inputs": used,
        "keywordLanePosts": dict(lane_posts),
        "keywordPromoted": len(promoted),
        "keywordPromotedNonNft": len(non_nft),
        "promoted": promoted,
        "promotedByLane": {k: v for k, v in by_lane.items()},
        "overflowBeyondMax": [c["handle"] for c in overflow],
        "skippedAlreadyInLibrary": {("@" + k): sorted(v) for k, v in skipped_lib.items()},
        "skippedPlatformAccounts": sorted("@" + h for h in skipped_platform),
        "unresolvedProjects": list(unres.values()),
        "note": "Promoted = 送 DeepSeek 筛选的候选，不是收录。仍按 ADMISSION_RULE.md 判断；已主网上线的挖矿评测也可送筛，不自动建卡。",
    }
    out_json = args.out_json or os.path.join(rd, "keyword_promoted.json")
    out_txt = args.out_txt or os.path.join(rd, "keyword_promoted.txt")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)

    lines = [f"keywordPromoted={len(promoted)} nonNft={len(non_nft)}  inputs={used}"]
    for lane, hs in by_lane.items():
        lines.append(f"[{lane}] " + ", ".join(hs))
    lines.append("")
    for c in promoted:
        lines.append(f"{c['handle']} | tier {c['tier']} {TIER_LABEL[c['tier']]} | lanes={','.join(c['lanes'])} | nftHint={c['nftHint']}")
        for e in c["evidence"][:3]:
            lines.append("    - " + e)
        for s in c["snippets"][:1]:
            lines.append("    > " + s)
    if unres:
        lines.append("")
        lines.append("unresolvedProjects（评测只给网站/GitHub，没有 X 官号）:")
        for u in unres.values():
            lines.append(f"    - {u['project']} [{u['lane']}] poster=@{u['poster']} sites={u['websites']}")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
