# RESULT R2665

- 时间：2026-12-09 04:00 CST
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: （推送后回填）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）
- GetXAPI：25/25 个栏位读成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 user/search 1（连续 429 三次，第 4 次成功）+ 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）+ 2 次 user/tweets（@Quantum_koala01、@TheEyesBTC）核对已知窗口。spendUsdEst ≈ $0.027，balance_total 39.089（开跑 39.116）
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径，同 R2664）；silentCap 2
- ufCursor: 250 @GIWAForge → 300 @hahastage（50 号）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions 台子/Meme；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["GO盘"]

## 新收录

- **goton（@gotonfun，Elysium 生态）**：kwCore Elysium 命中官号 12-09 03:17 CST “goton is live on @Enter_Elysium … Every launch sits in a locked @Uniswap v4 pool paired with HYPE from the first block. No curve. No rug. No admin key.”。官网 goton.fun HTTP 200，回链 x.com/gotonfun；前端默认 Elysium 主网 chainId 99901，V4 factory / memeHook / router 在 Elysium 主网 eth_getCode 有代码。官号蓝V、19 粉、2026-12-03 开号。库内无。DS 首筛与独立复核均判 admit。focus=false，links.x 已写。meta.newThisRound = ["goton"]。

## ≤2h 窗口

- Quantum Koala（@Quantum_koala01）：WL 12-09 05:00 CST（距本轮约 0 小时 59 分），Public 12-09 07:00 CST。官号时间线最新仍为 12-08 22:16 CST 转发推迟帖，无改期/开闸新变化。R2664 已通知 → 不重复。
- The Eyes（@TheEyesBTC）：官号时间线最新仍 03:00 CST “ONE FINAL REMINDER. 3 HOURS TO GO…” → 官方 12-09 06:00 CST；本轮 2026-12-09 04:00 CST 已过 04:00 CST（距约 1 小时 59 分），**首次进入 ≤2h，此前未通知**。

观察但未收录：
- @CrawlScan_：官号 03:37 CST “DEEP SCAN IS NOW LIVE ON ELYSIUM”，代币扫描/分析工具，非打新项目；DS 复核 watch
- @tetsuoai / @tama_eacc：仅第三方 @pvysol 03:50 CST 称 “New Multi-Chain Coin Launchpad”，无官号帖；库内无；DS 复核 watch
- @Nyraa_xyz / @perpmoxyz / @0xDeployer(basemint) / @SlayOnStarknet：仅第三方提及，无官号帖/窗口；DS 复核 watch
- @LatchedPad：第三方 @AlphaSeeker21 03:49 CST 喊单 $LATCH；库内已有（R2396 LatchPad）
- @emergeen / @MossAI_Official / @TRYDdotFUN 等：维持观察，无官方新信号

## silentAccounts

- ran: true（GetXAPI GO盘 轮换：user/search “GO launch” 连续 429 三次，第 4 次成功 20 用户；mentions 1 次成功 20 帖）
- seen/sentToReview/admitted/skipped: 23/0/0/23

## notify

true — 真新收录 goton（@gotonfun，Elysium 生态）；The Eyes 官方 06:00 CST 本轮首次进入 ≤2h（此前未通知）。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2665）
- discordPeekDeferred: true（无浏览器）
