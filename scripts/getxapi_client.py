#!/usr/bin/env python3
"""Durable GetXAPI client for early-scout.

Auth: Bearer token from GETXAPI_KEY env, or /home/box/agent-data/secrets/getxapi.key
(never print or log the key). Base URL https://api.getxapi.com

Standard reads cost ~$0.001 each. Plan credits are spent first (server-side).
This module tracks local call counts / estimated spend for RESULT accounting.
"""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

CST = timezone(timedelta(hours=8))
BASE = "https://api.getxapi.com"
DEFAULT_KEY_PATH = Path("/home/box/agent-data/secrets/getxapi.key")
COST_STANDARD = 0.001
MIN_INTERVAL_S = 1.15  # GetXAPI often returns retry_after≈1 on burst


class GetXAPIError(RuntimeError):
    def __init__(self, message: str, status: int | None = None, body: Any = None):
        super().__init__(message)
        self.status = status
        self.body = body


def _load_key() -> str:
    env = (os.environ.get("GETXAPI_KEY") or "").strip()
    if env:
        return env
    if DEFAULT_KEY_PATH.is_file():
        return DEFAULT_KEY_PATH.read_text(encoding="utf-8").strip()
    raise GetXAPIError("GETXAPI_KEY missing (env and secret file)")


def _scrub(obj: Any) -> Any:
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            lk = str(k).lower()
            if any(s in lk for s in ("key", "token", "secret", "authorization", "password")):
                continue
            out[k] = _scrub(v)
        return out
    if isinstance(obj, list):
        return [_scrub(x) for x in obj]
    return obj


@dataclass
class GetXAPIClient:
    """Thin REST client with pacing + spend ledger (no secrets in ledger)."""

    key_path: Path = DEFAULT_KEY_PATH
    min_interval_s: float = MIN_INTERVAL_S
    max_retries: int = 4
    timeout_s: float = 45.0
    _key: str = field(default="", repr=False)
    _last_call_at: float = 0.0
    calls: int = 0
    spend_usd: float = 0.0
    ledger: list[dict] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self._key:
            env = (os.environ.get("GETXAPI_KEY") or "").strip()
            if env:
                self._key = env
            elif self.key_path.is_file():
                self._key = self.key_path.read_text(encoding="utf-8").strip()
            else:
                raise GetXAPIError("GETXAPI_KEY missing (env and secret file)")

    def _pace(self) -> None:
        gap = time.monotonic() - self._last_call_at
        if gap < self.min_interval_s:
            time.sleep(self.min_interval_s - gap)

    def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict | None = None,
        cost: float = COST_STANDARD,
        label: str = "",
    ) -> dict:
        q = urllib.parse.urlencode({k: v for k, v in (params or {}).items() if v is not None})
        url = f"{BASE}{path}" + (f"?{q}" if q else "")
        last_err: Exception | None = None
        for attempt in range(self.max_retries + 1):
            self._pace()
            req = urllib.request.Request(
                url,
                method=method.upper(),
                headers={"Authorization": f"Bearer {self._key}", "Accept": "application/json"},
            )
            try:
                with urllib.request.urlopen(req, timeout=self.timeout_s) as resp:
                    raw = resp.read().decode("utf-8", errors="replace")
                    data = json.loads(raw) if raw else {}
                self._last_call_at = time.monotonic()
                self.calls += 1
                self.spend_usd = round(self.spend_usd + float(cost), 6)
                self.ledger.append(
                    {
                        "at": datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST"),
                        "label": label or path,
                        "path": path,
                        "status": 200,
                        "cost": cost,
                        "attempt": attempt,
                    }
                )
                return data if isinstance(data, dict) else {"data": data}
            except urllib.error.HTTPError as e:
                self._last_call_at = time.monotonic()
                body_txt = ""
                try:
                    body_txt = e.read().decode("utf-8", errors="replace")
                except Exception:
                    body_txt = ""
                body: Any
                try:
                    body = json.loads(body_txt) if body_txt else {}
                except Exception:
                    body = {"raw": body_txt[:500]}
                # free account endpoints / failed billed requests: do not always charge
                retry_after = 1.0
                if isinstance(body, dict):
                    try:
                        retry_after = float(body.get("retry_after") or 1)
                    except Exception:
                        retry_after = 1.0
                if e.code == 429 and attempt < self.max_retries:
                    time.sleep(max(retry_after, self.min_interval_s))
                    last_err = GetXAPIError(f"429 {path}", status=429, body=_scrub(body))
                    continue
                # record failed attempt without inventing a secret
                self.ledger.append(
                    {
                        "at": datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST"),
                        "label": label or path,
                        "path": path,
                        "status": e.code,
                        "cost": 0.0,
                        "attempt": attempt,
                        "error": str(e)[:160],
                    }
                )
                raise GetXAPIError(f"HTTP {e.code} {path}", status=e.code, body=_scrub(body)) from e
            except Exception as e:
                last_err = e
                if attempt < self.max_retries:
                    time.sleep(self.min_interval_s * (attempt + 1))
                    continue
                raise GetXAPIError(f"request failed {path}: {e}") from e
        raise GetXAPIError(f"request failed {path}: {last_err}")

    # ---- account (free) ----
    def account_me(self) -> dict:
        return _scrub(self._request("GET", "/account/me", cost=0.0, label="account_me"))

    def remaining_calls_est(self) -> int:
        me = self.account_me()
        bal = float(me.get("balance_total") or 0)
        return max(0, int(bal / COST_STANDARD))

    # ---- tweets ----
    def advanced_search(self, q: str, *, product: str = "Latest", cursor: str | None = None, label: str = "") -> dict:
        params = {"q": q, "product": product}
        if cursor:
            params["cursor"] = cursor
        return self._request(
            "GET",
            "/twitter/tweet/advanced_search",
            params=params,
            cost=COST_STANDARD,
            label=label or f"search:{q[:48]}",
        )

    def search_tweets(self, q: str, **kwargs: Any) -> dict:
        return self.advanced_search(q, **kwargs)

    # ---- users ----
    def user_info(self, user_name: str, *, label: str = "") -> dict:
        return self._request(
            "GET",
            "/twitter/user/info",
            params={"userName": user_name.lstrip("@")},
            cost=COST_STANDARD,
            label=label or f"user_info:{user_name}",
        )

    def user_tweets(self, user_name: str, *, cursor: str | None = None, label: str = "") -> dict:
        params: dict[str, str] = {"userName": user_name.lstrip("@")}
        if cursor:
            params["cursor"] = cursor
        return self._request(
            "GET",
            "/twitter/user/tweets",
            params=params,
            cost=COST_STANDARD,
            label=label or f"user_tweets:{user_name}",
        )

    def user_search(self, query: str, *, cursor: str | None = None, label: str = "") -> dict:
        # Docs/examples differ; live API requires `q` (not `query`).
        params: dict[str, str] = {"q": query}
        if cursor:
            params["cursor"] = cursor
        return self._request(
            "GET",
            "/twitter/user/search",
            params=params,
            cost=COST_STANDARD,
            label=label or f"user_search:{query}",
        )

    def user_mentions(self, user_name: str, *, cursor: str | None = None, label: str = "") -> dict:
        params: dict[str, str] = {"userName": user_name.lstrip("@")}
        if cursor:
            params["cursor"] = cursor
        return self._request(
            "GET",
            "/twitter/user/mentions",
            params=params,
            cost=COST_STANDARD,
            label=label or f"mentions:{user_name}",
        )

    def stats(self) -> dict:
        return {
            "provider": "getxapi",
            "calls": self.calls,
            "spendUsdEst": self.spend_usd,
            "ledgerCount": len(self.ledger),
        }


def from_query(handles: list[str], *, qlen_max: int = 512) -> list[str]:
    """Build from: OR batches, keeping query length under qlen_max."""
    clean = []
    seen = set()
    for h in handles:
        h = str(h or "").strip().lstrip("@")
        if not h or h.lower() in seen:
            continue
        seen.add(h.lower())
        clean.append(h)
    batches: list[str] = []
    cur: list[str] = []
    length = 0
    for h in clean:
        piece = f"from:{h}"
        add = len(piece) + (4 if cur else 0)  # " OR "
        if cur and length + add > qlen_max:
            batches.append(" OR ".join(f"from:{x}" for x in cur))
            cur = [h]
            length = len(piece)
        else:
            cur.append(h)
            length += add
    if cur:
        batches.append(" OR ".join(f"from:{x}" for x in cur))
    return batches


def normalize_tweet(t: dict) -> dict:
    author = t.get("author") if isinstance(t.get("author"), dict) else {}
    handle = (
        author.get("userName")
        or author.get("username")
        or author.get("screen_name")
        or t.get("userName")
        or ""
    )
    handle = str(handle).lstrip("@")
    tid = str(t.get("id") or t.get("id_str") or "")
    text = t.get("text") or t.get("full_text") or ""
    created = t.get("createdAt") or t.get("created_at") or t.get("time") or ""
    url = f"https://x.com/{handle}/status/{tid}" if handle and tid else ""
    return {
        "id": tid,
        "text": text,
        "createdAt": created,
        "handle": handle,
        "name": author.get("name") or "",
        "followers": (author.get("followers") or author.get("followers_count") or (author.get("public_metrics") or {}).get("followers_count")),
        "url": url,
        "entities": t.get("entities") or {},
    }


def tweets_from_response(data: dict) -> list[dict]:
    raw = data.get("tweets") or data.get("data") or []
    if not isinstance(raw, list):
        return []
    out = []
    for t in raw:
        if isinstance(t, dict):
            out.append(normalize_tweet(t))
    return out


def users_from_response(data: dict) -> list[dict]:
    raw = data.get("users") or data.get("data") or []
    if isinstance(data.get("user"), dict) and not raw:
        raw = [data["user"]]
    if not isinstance(raw, list):
        # some payloads nest under result
        if isinstance(data.get("result"), dict) and isinstance(data["result"].get("users"), list):
            raw = data["result"]["users"]
        else:
            return []
    out = []
    for u in raw:
        if not isinstance(u, dict):
            continue
        handle = (u.get("userName") or u.get("username") or u.get("screen_name") or "").lstrip("@")
        metrics = u.get("public_metrics") if isinstance(u.get("public_metrics"), dict) else {}
        out.append(
            {
                "handle": handle,
                "name": u.get("name") or "",
                "bio": u.get("description") or u.get("bio") or "",
                "url": u.get("url") or u.get("website") or "",
                "followers": u.get("followers") or u.get("followers_count") or metrics.get("followers_count"),
                "statuses": u.get("statusesCount") or u.get("statuses_count") or metrics.get("tweet_count"),
                "createdAt": u.get("createdAt") or u.get("created_at") or "",
                "id": str(u.get("id") or u.get("id_str") or ""),
            }
        )
    return out


if __name__ == "__main__":
    # smoke: account only (free). Never print key.
    c = GetXAPIClient()
    me = c.account_me()
    print(
        json.dumps(
            {
                "ok": True,
                "balance_total": me.get("balance_total"),
                "plan_credits_remaining": me.get("plan_credits_remaining"),
                "credits_remaining": me.get("credits_remaining"),
                "plan_name": me.get("plan_name"),
                "remainingCallsEst": int(float(me.get("balance_total") or 0) / COST_STANDARD),
                "stats": c.stats(),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
