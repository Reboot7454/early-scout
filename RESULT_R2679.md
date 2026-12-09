# RESULT R2679

- 时间：2026-12-09 08:31 CST
- provider: getxapi（共享 X 未调用；08:18 CST scripts/x_budget.py 读到共享 remaining 19，near-exhausted；08:00 CST 重置后未补满，按用户 2026-12-08 22:22 CST 授权全部栏位走付费 GetXAPI，按 ample 力度扫）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：28 次成功读 = 24 次栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 Tape/电路 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions Starknet/Tape/电路/GIWA 3 + 其余 mentions GO盘 1）+ 4 次 user/tweets（@TheEyesBTC、@Quantum_koala01、@KitzyClubz、@glasslaunch）。静号 user/search “TapeOut” 主轮 429 x5、重试再 429 x5（退避 5/15/30/60s）→ deferred。余额 38.716 → 38.688，差 ≈ $0.028，balance_total 38.688
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 950 @bianjiayou → 1000 @Play_Quan（50 号，950-999，4 条 from: 查询，全部一次成功）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘（按 meta.mentionsNext / mentionsNextRest）；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]（两组交替）
- kwDeferred: ["silent user/search TapeOut（429 x10）"]

## 新收录

- **dotaipack — DotAIPack ($PACK)（@dotaipack），打新，BNB Chain**
  - 官号（2026-12-02 15:37 CST 建号，22 粉，13 帖，蓝标；资料栏网站 http://dotaipack.fun）12-09 08:00 CST 帖 “Genesis Era is LIVE on BNB Smart Chain … Every .ai Agent ID: claim your 1 FREE pack now … 30-day fair mint just opened on-chain — rip your first pack with Binance Agentic Wallet”（https://x.com/dotaipack/status/2130452524784296179）。
  - 官网 https://dotaipack.fun/ 200，标题 “DotAIPack ($PACK) — Experimental .ai On-Chain Protocol on BNB Smart Chain (Chain ID 56)”；前端 rpc.js 列 BSC 合约 token 0x4bfa04FA…32eE、minter 0xF15C8cAA…B73（Chainlink VRF v2.5）；执行端 BSC RPC 实读 minter.mintOpened()=1，mintEndsAt=2027-01-08 07:59 CST；页面 “$PACK On-Chain Mint Progress 248,640,000 / 600,000,000 41.44%”。官网无 x.com 回链。
  - 库内此前无此项目（库内 dotai-pad @dotaipad “.AI (Agent ID LaunchPad)” 为另一项目）。DS 首筛 admit、DS 复核 finalAdmit 均含 @dotaipack。focus=false，candidate.round=2679。
- 观察但未收录：
  - @ScalarHL（Elysium 永续背书发射台，官网称 “Live on Elysium” 并回链 @ScalarHL，但 “Token Address: coming soon”、前端无合约；官号 12-09 05:48 CST 建号、1 粉；DS 首筛 admit、复核改观察）
  - @PollenXYZ（Pollen Market，Elysium Uniswap v4 hook 发射台；官网 pollenmarket.xyz 的 twitter:site 指向 @pollenmarketxyz，非 @PollenXYZ，官号身份未证实）
  - @horos_elysium（“Coming soon on Elysium”，无部署/钟点）
  - @JangdokFi、@qpadstarknet、@trench_warrior3、@leptonpad、@pecunfinance（本轮无新证据，维持上轮观察）

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新帖仍 07:00 CST 费用说明，无新帖；无改期/提前。R2675 已通知进入 ≤2h → 不重复。
- Quantum Koala（@Quantum_koala01）Public 12-09 07:00 CST：已开闸（07:01 CST “Public mint is LIVE”），无改期。R2664 已通知 → 不重复。
- KitzyClubz GTD 12-09 22:00 CST：不在 ≤2h，无改期。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号无新帖；不在 ≤2h。
- 库内候选 schedule 时间字段在 now～+2h 之间仅 theeyesbtc publicAtCST 09:00 CST → 无新进入 ≤2h。
- DotAIPack Genesis 30 天公平铸造 12-09 08:00 CST 已开（作为新收录随本轮通知）。

## silentAccounts

- ran: true（Tape/电路 轮换 index 6：silent mentions 成功 20 帖；user/search “TapeOut” 429 x10 → deferred）
- seen/sentToReview/admitted/skipped: 7/0/0/7（{"already_in_library": 1, "profile_unresolved": 6}）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 08:31 CST

## notify

true — 新收录 DotAIPack ($PACK)（@dotaipack）。

```
【早期打新雷达 R2679】
新收录 DotAIPack ($PACK)（@dotaipack，打新 / BNB Chain）：BNB Chain 上以 .ai 身份为核心的实验性链上开包协议（Chainlink VRF）；Genesis Era 30 天公平铸造 12-09 08:00 CST 开闸，每个 .ai Agent ID 可免费领 1 包。BSC RPC 实读 minter.mintOpened()=1，mint 至 2027-01-08 07:59 CST，页面进度约 41%。官号 12-02 建号、22 粉，官网未回链官推，注意防仿站。
≤2h：The Eyes Public 12-09 09:00 CST（R2675 已通知，无改期）。
面板：https://reboot7454.github.io/early-scout/
```

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2679，含 dotaipack）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: PENDING
