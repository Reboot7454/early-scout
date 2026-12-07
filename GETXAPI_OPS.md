# GetXAPI ops (no secrets)

- Base: https://api.getxapi.com
- Key file: `/home/box/agent-data/secrets/getxapi.key` (chmod 600) or env `GETXAPI_KEY`
- Client: `scripts/getxapi_client.py`
- Fetch helper: `scripts/run_getxapi_scout_fetch.py` (prefer fixing to user/tweets-first when search 429s)
- Until 2026-12-08 08:00 CST: GetXAPI only for radar; no shared X tools
- From 08:00 CST: shared 1000/day; reserve GetXAPI for after shared exhaustion
- Do not set evening_reserve=250 unless user approves
- Never commit the API key
