# RESULT R2667

- 时间：2026-12-09 04:36 CST（触发 2026-12-09 04:23 CST）
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: （推送后回填）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：24/25 个栏位读成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 user/search 429×5 deferred + 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）+ 3 次 user/tweets（@Quantum_koala01、@TheEyesBTC、@Pairdfamily）。余额差 ≈ $0.027，balance_total 39.035（开跑 39.062）
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径，同 R2666）；silentCap 2
- ufCursor: 350 @Fox3RH → 400 @HoodiesRH（50 号，350-399）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions Elysium；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["打新"]

## 新收录

- 无。上一轮 newThisRound 已为空；meta.newThisRound = []。

## ≤2h 窗口

- Quantum Koala（@Quantum_koala01）：WL 12-09 05:00 CST，Public 12-09 07:00 CST。官号时间线最新仍为 12-08 22:16 CST 转发推迟帖，无改期。R2664 已通知 → 不重复。
- The Eyes（@TheEyesBTC）：官方 12-09 06:00 CST。官号最新 12-09 04:12 CST 帖无时间，无改期。R2665 已通知 → 不重复。

观察但未收录：
- @Pairdfamily（Paird Protocol）：官号 12-09 04:18 CST “Paird Protocol and token go live tomorrow on @Enter_Elysium”；无合约、无具体钟点、无可回链官网（资料栏网站空；paird.family 仅 “Private preview. Enter the access code.”）；不满足 Elysium「Announced+明确部署」；库内 meta.skippedAdmitsR2394 曾记“无独立官网，不收录”。DS 首筛 admit，DS 复核 finalAdmit=[] → 继续观察。
- @qpadstarknet：仅第三方喊单称 Starknet launchpad，$QPAD 已有市值；无官号帖
- @rottoaiagent：产品发布后评论区送免费访问，非代币打新
- @gollge（HERD）：申请约 16 小时后截止；HERD 库内已有
- @leptonpad / @giwapunk / @0xMysthend（$MADANG） / @abliondotai：仅第三方提及或已上线

## silentAccounts

- ran: true（mentions 成功；user/search deferred）
- seen/sentToReview/admitted/skipped: 29/0/0/29

## notify

false — 无真新收录；两个 ≤2h 窗口均已通知过且官号无改期。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2667）
- discordPeekDeferred: true（无浏览器）
