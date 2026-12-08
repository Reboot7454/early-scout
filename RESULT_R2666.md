# RESULT R2666

- 时间：2026-12-09 04:13 CST（触发 2026-12-09 04:05 CST）
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: f164227
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：25/25 个栏位读成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 user/search 1（连续 429 三次，第 4 次成功）+ 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）+ 2 次 user/tweets（@Quantum_koala01、@TheEyesBTC）核对已知窗口。spendUsdEst ≈ $0.027，balance_total 39.062（开跑 39.089）
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径，同 R2665）；silentCap 2
- ufCursor: 300 @hahastage → 350 @Fox3RH（50 号，300-349）。meta.userFollowWatch.cursor=1354 为旧字段，与近轮 RESULT 分片索引不一致，本轮按近轮 RESULT 的 handle（R2665 next 300 @hahastage）定位；meta.ufCursor 已同步为 start 300 / next 350。
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions GO盘；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["Elysium"]

## 新收录

- 无。已清上一轮 newThisRound（goton）；meta.newThisRound = []。

## ≤2h 窗口

- Quantum Koala（@Quantum_koala01）：WL 12-09 05:00 CST（距本轮约 0 小时 46 分），Public 12-09 07:00 CST。官号时间线最新仍为 12-08 22:16 CST 转发推迟帖，无改期/开闸新变化。R2664 已通知 → 不重复。
- The Eyes（@TheEyesBTC）：官号时间线最新仍 12-09 03:00 CST “ONE FINAL REMINDER. 3 HOURS TO GO…” → 官方 12-09 06:00 CST（距本轮约 1 小时 46 分），无改期。R2665 已通知 → 不重复。

观察但未收录：
- @elyscope_ai：仅 ElysiumDaily 04:00 CST 日报罗列（$ESCOPE AI agent），无官号帖/窗口；库内无；DS 复核 watch
- @ArcaIndex：日报称 tokenised stocks/RWA 已在 Elysium 上线，无官方公告、无打新窗口；库内无；DS 复核 watch
- @Sonar_Trade / @unseendotmoney / @motiondotxyz：仅第三方 Elysium 日报罗列，无官号帖/窗口；库内无；DS 复核 watch
- @xwickD / @gu_labs：个人号（bio “building stuff for @gu_labs”，网站 gu.exchange）04:02 CST 讲 Elysium index/multipool，非项目官号；DS 复核 watch
- @NecroLockDotFun：03:55 CST “Necrolock now launches on 6 chains … Elysium (beta)”；库内已有
- @Lucywwwai：订阅制上线倒计时 12 小时，非代币打新
- solslot.com (via @MatthewSHintz)：个人号预告约一周后开放购买，无项目官方 X
- @ZeroKnownHQ / @T0dotfun T888：仅他人评论提及构想 / 个人部署 ZRC20（T0 库内）
- @CrawlScan_ / @Ordcraft_World / @mutual_sol / @TecnoCoin 等：维持观察，无官方新信号

## silentAccounts

- ran: true（GetXAPI LayerZero 轮换：user/search “LayerZero OFT” 连续 429 三次，第 4 次成功 11 用户（多为 0 帖空壳）；mentions 1 次成功 20 帖）
- seen/sentToReview/admitted/skipped: 11/0/0/11

## notify

false — 无真新收录；两个 ≤2h 窗口均已通知过且官号无改期。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2666；docs 为 slim 面板镜像，保留卡片与根 data.json 逐卡一致）
- discordPeekDeferred: true（无浏览器）
