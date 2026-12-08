# RESULT R2672

- 时间：2026-12-09 06:18 CST（触发 2026-12-09 06:09 CST）
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: PUSHSHA_PLACEHOLDER
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：25/25 个栏位读成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 Starknet user/search 1（首轮 429，重试一次成功，13 用户）+ 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）+ 5 次 user/tweets（@Quantum_koala01、@TheEyesBTC、@JangdokFi、@Quantummapx、@quarkpad）。余额 38.915 → 38.885，差 ≈ $0.030，balance_total 38.885
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 600 @mochi_agent → 650 @DropMinters（50 号，600-649；uf_0 返回 0 帖但查询成功）。说明：ufCursor.tweetsReadSubset=true / tweetsRead（index 1794-1813）是更早轮次残留字段，与近期分片无关；R2660 起每轮 4 条 from: 查询连续覆盖 50 号分片（0→600），本轮按连续分片从 600 前进到 650，并已将 tweetsReadSubset 置 false 附说明。
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions Elysium；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["GO盘"]
- kwDeferred: 无（重试后全部成功）

## 新收录

- 无。DS 首筛（思考开启，JSON 可解析）admit=[]；DS 复核 finalAdmit=[]。
- 上一轮 newThisRound（quantummap）已清除；meta.newThisRound = []。

观察但未收录：
- @trade_nyx（NYX Protocol，nyxprotocol.trade）：官号 12-09 06:11 CST “$NYX has NOT launched yet …”，无钟点、无合约
- @trench_warrior3 / “Safe Zone on Starknet”：12-09 06:12 CST 单帖，账号像 bot（11-28 建号，54 粉），未见 Safe Zone 官方推特
- $HERON（Elysium/Montra）：仅第三方 @Kenzo13RO 06:09 CST
- $SOLVE：库内旧卡 resolve（R2649）
- @JangdokFi：官号最新仍 04:42 CST X Article；@quarkpad：官号最新仍 01:28 CST 介绍帖；AnewOneFun / @Ordcraft_World / @modelosfinance / @Pairdfamily：维持前轮判断

## ≤2h 窗口

- Quantum Koala（@Quantum_koala01）：官号最新仍 12-09 05:03 CST WL LIVE 帖；Public 12-09 07:00 CST，无改期/提前。R2664 已通知 → 不重复。
- The Eyes（@TheEyesBTC）：WL 12-09 06:00 CST 已开（已过，R2665 已通知）。官号 06:00 CST 帖：“Public mint opens at 5PM PST / 8PM EST, or earlier if the first 10,000 Eyes mint out” → Public 12-09 09:00 CST（距约 2 小时 40 分，不在 ≤2h）；已写入 schedule.publicAtCST。
- KitzyClubz：GTD 12-09 22:00 CST，不在 ≤2h。

## silentAccounts

- ran: true（Starknet 轮换：user/search “Starknet mint” 首轮 429 后重试成功，13 用户；mentions 成功）
- seen/sentToReview/admitted/skipped: 26/0/0/26

## notify

false — 无真新收录；≤2h 窗口均已通知过且无改期。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2672）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
