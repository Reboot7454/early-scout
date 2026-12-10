#!/usr/bin/env python3
"""List Discord raw-capture accounts that are not in the radar library.

Reads /workspace/early-scout/raw/*.json written by the Discord browser capture.
Writes discord_pending_candidates.json next to the repo root.
Does not admit cards and does not call DeepSeek.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw"
OUT = ROOT / "discord_pending_candidates.json"


def library_handles() -> set[str]:
    lib = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    found: set[str] = set()
    for it in lib.get("candidates") or []:
        blob = (
            str(it.get("id", ""))
            + " "
            + str(it.get("handle", ""))
            + " "
            + json.dumps(it.get("links", {}), ensure_ascii=False)
        ).lower()
        for m in re.findall(r"(?:x\.com|twitter\.com)/([A-Za-z0-9_]+)", blob):
            found.add(m.lower())
        if it.get("handle"):
            found.add(str(it["handle"]).lstrip("@").lower())
    return found


def extract_handles(text: str) -> list[str]:
    handles: list[str] = []
    m = re.search(r"@([A-Za-z0-9_]+)\s+followed\s+\|\s+@([A-Za-z0-9_]+)", text)
    if m:
        handles.append(m.group(2))
    m2 = re.search(r"Username \| @([A-Za-z0-9_]+)", text)
    if m2:
        handles.append(m2.group(1))
    if not handles:
        ms = re.findall(r"2026年12月\d+日星期. \| @([A-Za-z0-9_]+)", text)
        handles.extend(ms[:1])
    # alpha-3 "New follower of"
    if "New follower of" in text and not handles:
        ms = re.findall(r"\| @([A-Za-z0-9_]+) \|", text)
        if ms:
            handles.append(ms[0])
    # Condensed catch-up captures (2026-12-10 15:54 CST) dropped the
    # "Username |" label and the pipe between "followed" and the followed @.
    # alpha-1 condensed: "Name | bio | @handle | Followers ..."
    if not handles:
        m3 = re.search(r"\|\s*@([A-Za-z0-9_]+)\s*\|\s*Followers", text)
        if m3:
            handles.append(m3.group(1))
    # smart-accounts condensed: "@watcher followed @project, Name | bio"
    if not handles:
        m4 = re.search(r"@[A-Za-z0-9_]+\s+followed\s+@([A-Za-z0-9_]+)", text)
        if m4:
            handles.append(m4.group(1))
    return handles


def main() -> None:
    lib = library_handles()
    by: dict[str, dict] = {}
    files = 0
    for f in sorted(RAW.glob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        r = d.get("result", d) if isinstance(d, dict) else {}
        store = r.get("store") if isinstance(r, dict) else None
        if not isinstance(store, dict):
            continue
        files += 1
        for v in store.values():
            if not isinstance(v, dict):
                continue
            text = v.get("text") or ""
            t = v.get("t")
            for h in extract_handles(text):
                k = h.lower()
                if k in lib:
                    continue
                prev = by.get(k)
                if prev is None or (t or "") > (prev.get("t") or ""):
                    snippet = " ".join(text.split())
                    by[k] = {
                        "handle": "@" + h,
                        "t": t,
                        "channelFile": f.name,
                        "snippet": snippet[:400],
                    }
    rows = sorted(by.values(), key=lambda x: x.get("t") or "")
    OUT.write_text(json.dumps({"files": files, "pending": len(rows), "candidates": rows}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"rawFiles={files} pendingNotInLibrary={len(rows)} out={OUT}")


if __name__ == "__main__":
    main()
