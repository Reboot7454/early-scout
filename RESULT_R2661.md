# RESULT R2661

- 时间：2026-12-09 02:46 CST
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: a365740
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）
- GetXAPI：25 个栏位计划中 24 次成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）；静号 user/search “Starknet mint” 5 次 HTTP 429 → deferred。spendUsdEst ≈ $0.024，balance_total 39.199（开跑 39.223）
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径，同 R2660）；silentCap 2
- ufCursor: 50 @PlayMooLand → 100 @Banditdotbot（50 号）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]

## 新收录

- 无。meta.newThisRound = []（上一轮 cosmine、deadorinals 已清）。

观察但未收录：
- @StarknetQuanta：DS 首筛 admit；独立复核官网 starkquanta.com 02:49 CST 仍写 “Preview mode — Factory Deployment Ready”，Genesis drop 仍 “Launching Soon”，无开铸时间；与 R2655 观察记录一致，官号 20:53 CST 后无新帖；DS 复核判 watch，维持
- @rottoaiagent：仅创始人 @MihailoBozic 回复 “thanks for showing love on the launch!! here's your free access to rotto”，属 AI 应用，未见代币/mint/链上发行；官网 rotto.com Vercel 429；DS 复核 watch
- @mutual_sol：仅第三方 @ekinoks_26 点评，官方未公布 mint 价格与份额；DS 首筛/复核 watch
- @qpadstarknet / @leptonpad：多为第三方喊单；leptonpad 仅第三方称 12/12；维持
- @giwapunk：GIWA UP 联动免费 mint 抽奖，仍 “bringing … to GIWA mainnet”，主网未启动；维持
- @corpus_protocol / @GenLayer / @clanker_world / @abliondotai / @harmwork_ / @TecnoCoin / @SlayOnStarknet / @0nefarmer / @AINFTcom：DS 首筛 watch：第三方列举/任务互推/部署用户代币/已上线无新窗口；维持

## 旧卡

- The Eyes：官号最新仍 00:00 CST “6 HOURS.” → 官方约 12-09 06:00 CST；不在 ≤2h。
- Hushkin：02:00 CST 已开 public；R2653 已通知，不重推。
- The Ape Den：02:06 CST SOLD OUT；R2642 已通知，不重推。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## silentAccounts

- ran: true（GetXAPI Starknet 轮换：mentions 1 次成功 20 帖；user/search “Starknet mint” 5 次 429，deferred）
- seen/sentToReview/admitted/skipped: 18/0/0/18（仅 mentions）

## notify

false — 无真新收录；无新的、此前未通知的 ≤2h 官方窗口。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2661）
- discordPeekDeferred: true（无浏览器）
