#!/usr/bin/env python3
"""Force the restored admission rule into a DeepSeek screening prompt.

Usage:
  python3 scripts/ensure_admission_rule.py <prompt-file>

Inserts ADMISSION_RULE.md at the front of the prompt when the sentence
「没有具体 mint/预售钟点，不能因此不收录」 is missing.
Exit 0 only if that sentence is present after the check.
Prints admissionRuleApplied=true|false.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULE_PATH = ROOT / "ADMISSION_RULE.md"
NEEDLE = "没有具体 mint/预售钟点，不能因此不收录"


def load_text(path: Path) -> str:
    raw = path.read_text(encoding="utf-8")
    if path.suffix == ".json":
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            return raw
        if isinstance(data, str):
            return data
        if isinstance(data, dict):
            for key in ("prompt", "user", "content", "text"):
                if isinstance(data.get(key), str):
                    return data[key]
            msgs = data.get("messages")
            if isinstance(msgs, list):
                return "\n".join(
                    m.get("content", "") for m in msgs if isinstance(m, dict)
                )
        if isinstance(data, list):
            return "\n".join(
                m.get("content", "") if isinstance(m, dict) else str(m) for m in data
            )
    return raw


def write_back(path: Path, original_raw: str, new_text: str) -> None:
    if path.suffix != ".json":
        path.write_text(new_text, encoding="utf-8")
        return
    try:
        data = json.loads(original_raw)
    except json.JSONDecodeError:
        path.write_text(new_text, encoding="utf-8")
        return
    if isinstance(data, str):
        path.write_text(json.dumps(new_text, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return
    if isinstance(data, dict):
        for key in ("prompt", "user", "content", "text"):
            if isinstance(data.get(key), str):
                data[key] = new_text
                path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                return
        msgs = data.get("messages")
        if isinstance(msgs, list) and msgs and isinstance(msgs[0], dict):
            msgs[0]["content"] = new_text
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            return
    path.write_text(new_text, encoding="utf-8")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: ensure_admission_rule.py <prompt-file>")
    prompt_path = Path(sys.argv[1])
    rule = RULE_PATH.read_text(encoding="utf-8").strip()
    original_raw = prompt_path.read_text(encoding="utf-8")
    text = load_text(prompt_path)
    if NEEDLE in text:
        print("admissionRuleApplied=true")
        print(f"prompt={prompt_path}")
        return
    combined = rule + "\n\n" + text
    write_back(prompt_path, original_raw, combined)
    check = load_text(prompt_path)
    ok = NEEDLE in check
    print("admissionRuleApplied=" + ("true" if ok else "false"))
    print("inserted=true")
    print(f"prompt={prompt_path}")
    if not ok:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
