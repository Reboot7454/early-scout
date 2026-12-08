# RESULT_USER_TID73 — 用户点名：TID-73 / TIDE 挂挖矿必盯 + 补关键词

时间：2026-12-08 20:02 CST（Asia/Shanghai）。用户选择：「加挖矿必盯 + 补关键词」。

## 改动
- `data.json` → `meta.miningWatch.accounts` 追加 `@Zachary_Jo8526`（现 130 个）
- `data.json` → `meta.miningWatch.candidateIds` 追加 `tid-73`
- `data.json` → `meta.miningWatch.userTid73` 备注本次用户点名
- `data.json` → `meta.userFollowWatch.accounts` 追加 `@Zachary_Jo8526`（末尾 index 3019，现 3020 个）；`candidateIds` 追加 `tid-73`
  - UF `cursor`=1354、`ufCursor`=2440 未改动
- `agentMiningWatch` 未改
- 新增候选卡 `tid-73`：TID-73 (TIDE)，handle @Zachary_Jo8526，category=挖矿，status=watching，focus=false，newThisRound=false
  - 官网 https://tid73.xyz ；GitHub https://github.com/Zacharyjophy/tid-73
  - 官帖 https://x.com/Zachary_Jo8526/status/2130236954465984809
  - 主网资产（用户提供）0xA5e5D8239144c7dFf50A5e75C414b9AC79C44b8f ；注明未审计、2026-12-08 当天多次重部署，需核对当前 CA
  - `round`=2636（沿用最近已有候选轮次；若写 2639 会新增一个轮号，使 docs 面板「最近 120 轮」窗口滑掉 bunnyos）
- `scripts/x_budget.py` KW_CORE["挖矿"]：
  - 旧：`GPU PoW mine OR NFT miner OR mint miner`
  - 新：`GPU PoW mine OR NFT miner OR mint miner OR TID-73 OR tid73 OR tid73.xyz OR "TIDE mine"`
- `ROUTINE_PROMPT.txt` 没有写死的挖矿 KW 示例，未改
- `docs/data.json` 已用 `bash scripts/sync_docs_panel.sh` 同步：cands=540，新增 tid-73，无旧卡被移出

## 注意
- 未通知用户、未做任何交易。
