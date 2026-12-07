# RESULT R2624

- round: 2624
- at: 2026-12-08 07:17 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid 白名单/GTD 仍处 R2615 已通知的同一窗口（01:39:31–14:27 CST）。QLOCK 免费铸仍为 R2620 已通知的 04:26 CST 官帖。District 49 2026-12-08 17:00 CST FREE mint（已有卡 district-49）距现在约 9.7 小时，不是 ≤2h。
- newThisRound: []
- firstTimeLe2h: []
- le2hCurrent: []
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。判断与文案为本地兜底。
- discordPeekDeferred: true
- docsSynced: true
- provider: getxapi
- note: 本轮为 GetXAPI 例行扫 R2624（仍在 2026-12-08 08:00 CST 前窗口）。未调用共享 Grok Bot X 工具。未改 evening_reserve（维持 80）。复用 R2623 脚本为 _r2624_plan.py / _r2624_xpull.py / _r2624_sitecheck.py / _r2624_apply.py，数据 _r2624_x/。

## X / GetXAPI quota
- sharedRemaining: 0（重置 2026-12-08 08:00 CST；本轮未调用共享 X 工具）
- getxapi.balance_total_before: 39.63
- getxapi.balance_total_after: 39.59（含拉取后 2 次 @bitsbrc 复核：user/tweets + user/info）
- getxapi.spendUsdEst: 0.04（按账户 balance_total 差额）
- getxapi.calls: 38 次 user/tweets（成功 33，404 ×5：Hedgepad / StinkyPenguinL0 / hotlaunchpad / crimsondotfun / ElysiumAgent）+ 2 次 @bitsbrc 复核 + advanced_search 11 次 429（LayerZero 5 次含硬退避 5s/15s/30s/60s，其余薄栏 KW 各 1 次，kwCore 打新 1 次）+ user/search 1 次 429 + user/mentions 3 次 429
- tweetAttempts: 38
- searchAttempts: 11（advanced_search）
- remainingBefore: 39630
- remaining: 39590
- xReads: 38（另 probe 2）
- softCap: 40
- minSpend: 20
- mode: ample-getxapi
- evening_reserve: 维持脚本默认 80
- primaryPath: user/tweets + official HTTP
- kwDeferred: true（按硬顺序先跑薄栏 KW：LayerZero advanced_search 连续 5 次 429，硬退避后仍失败；其后 Tape/电路、GIWA、DogeEVM、BTC、Starknet 各探 1 次仍 429，不再空转退避）

## laneReads
- userFollowWatch 分片: true（20 个，位置 1774–1793）
- 必盯/≤2h: true（quantumgrid21 / qlocks_nft / quantum_punks / Enter_Elysium + 薄栏官号）
- LayerZero KW: false（advanced_search 429 ×5 deferred；官号 LayerZero_Core 已读）
- Tape/电路 KW: false（429 deferred；TapeAIAgent / Blonskr / TapeOutWorld 已读）
- GIWA KW: false（429 deferred；GIWA_by_Upbit 已读）
- DogeEVM KW: false（429 deferred；DogeOS / LaikaSuperApp 已读）
- BTC KW: false（429 deferred；ShieldedNaka 已读）
- Starknet KW: false（429 deferred；Starknet / HOKORI_QUANTUM 已读）
- 静号补漏: false（user/search「TapeOut」429 deferred，ran=false）
- kwCore打新: false（advanced_search 1 次 429 deferred）
- 薄栏 mentions: false（user/mentions LayerZero_Core / TapeAIAgent / GIWA_by_Upbit 均 429）
- 其余 mentions / Discord Peek: deferred

## cursors
- ufCursor: start=1774 @asciipad → next=1794 @Motherlode_fun（UF_LEN=3018；计划分片 50 至 1824 @audacitycorp；实际 user/tweets 连续子集 20 个，位置 1774–1793 止于 @pobbscai；404：Hedgepad / StinkyPenguinL0 / hotlaunchpad / crimsondotfun 已写入 NF_skip）。cursor 仅按实际连续读取前进，不跳过未读号 1794–1823。
- fatCursors: agentPad 1 @orbitagentid → 2 @agentpandaonbnb；bnAgent 314 @CherylB83488 → 315 @Pikachanft；elysium 223 @ElysiumAgent（404，已写入 NF_skip）→ 224 @Hyperfarmfun；freeMint 421 @forgepass_ → 422 @HoodTurtleRH。

## silentAccounts
- ran: false
- seen/sentToReview/admitted/skipped: 0
- reason: GetXAPI user/search「TapeOut」429，记 deferred
- plannedLane: Tape/电路（scripts/silent_accounts.py plan --round 2624，index=6）

## admits / updates
- 新收录：无。
- 线索 @bitsbrc（Bits，BTC brc-20 ordinals，blue，5116 粉，4 帖，2026-11-25 建号，资料栏无网站）：UF 子集 @giphydotfun 12-08 05:56 CST 转发其 Google 表单申请帖「First 999 addy」「You have 24 hours Apply… Limited spots」。@bitsbrc 自身 4 帖（12-07 07:42 / 17:39 / 21:53 CST、12-08 05:54 CST）均为 Google 表单或 bc1 地址征集（Free mint、First 3999 free mint、Claim 31900 sats）。库内无 bitsbrc。仅第三方 Google 表单、无官网互证，本地兜底判断暂不收录、不推；记为下轮复核线索（已在 giphyfun 卡 whatsNew 记录）。
- @T0dotfun（UF 子集）：12-08 03:46 CST「10% of $T0 is minted」；$T0 铭文铸造自 12-08 01:00 CST 开放。已有卡 tzero-launchpad（R4），开后 >2h，不新收。
- quantomgrid：同窗续盯，白名单/GTD 仍 LIVE，截止 14:27 CST；R2615 已通知，不重推。
- qlock：最新官帖仍为 04:26 CST 免费铸；R2620 已通知，不重推。
- district-49：17:00 CST launches，距约 9.7 小时，不推。
- 本轮所有已读账号均无 06:15 CST 之后的新帖。
- Canton/Glaze/TokenWorks 软债已刷（canton.network 200、belikejose.cc 200、playground.token.works 200、glazecorp.io 仍 429）。
- NF_skip 新增：Hedgepad、StinkyPenguinL0、hotlaunchpad、crimsondotfun、ElysiumAgent。

## push
- pushSha: decab81（R2624: GetXAPI scout, no new admits）
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
