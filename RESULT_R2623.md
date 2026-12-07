# RESULT R2623

- round: 2623
- at: 2026-12-08 06:38 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid 白名单/GTD 仍处 R2615 已通知的同一窗口（01:39:31–14:27 CST）。QLOCK 免费铸仍为 R2620 已通知的 04:26 CST 官帖。District 49 2026-12-08 17:00 CST FREE mint（已有卡 district-49）距现在约 10.4 小时，不是 ≤2h。
- newThisRound: []
- firstTimeLe2h: []
- le2hCurrent: []
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。判断与文案为本地兜底。
- discordPeekDeferred: true
- docsSynced: true
- provider: getxapi
- note: 本轮为 GetXAPI 例行扫 R2623（仍在 2026-12-08 08:00 CST 前窗口）。未调用共享 Grok Bot X 工具。未改 evening_reserve（维持 80）。复用/改造 R2622 脚本为 _r2623_plan.py / _r2623_xpull.py / _r2623_sitecheck.py / _r2623_apply.py，数据 _r2623_x/。

## X / GetXAPI quota
- sharedRemaining: 0（重置 2026-12-08 08:00 CST；本轮未调用共享 X 工具）
- getxapi.balance_total_before: 39.668
- getxapi.balance_total_after: 39.630
- getxapi.spendUsdEst: 0.038（按账户 balance_total 差额）
- getxapi.calls: 38 次 user/tweets（成功 31，404 ×7：elysiumverse / GTAFiPad / pillowbookRH / PepeCodeCracker / omenpad / PunchInBNB / BuildNBuild_ai）+ advanced_search 11 次 429（LayerZero 5 次含硬退避，其余薄栏 KW 各 1 次，kwCore 打新 1 次）+ user/search 1 次 429 + user/mentions 3 次 429
- tweetAttempts: 38
- searchAttempts: 11（advanced_search）
- remainingBefore: 39668
- remaining: 39630
- xReads: 38
- softCap: 40
- minSpend: 20
- mode: ample-getxapi
- evening_reserve: 维持脚本默认 80
- primaryPath: user/tweets + official HTTP
- kwDeferred: true（按硬顺序先跑薄栏 KW：LayerZero advanced_search 连续 5 次 429，硬退避 5s/15s/30s/60s 后仍失败；其后 Tape/电路、GIWA、DogeEVM、BTC、Starknet 各探 1 次仍 429，不再空转退避）

## laneReads
- userFollowWatch 分片: true（20 个 kept，位置 1753–1773）
- 必盯/≤2h: true（quantumgrid21 / qlocks_nft / quantum_punks / Enter_Elysium + 薄栏官号）
- LayerZero KW: false（advanced_search 429 ×5 deferred；官号 LayerZero_Core 已读）
- Tape/电路 KW: false（429 deferred；TapeAIAgent / Blonskr / TapeOutWorld 已读）
- GIWA KW: false（429 deferred；GIWA_by_Upbit 已读）
- DogeEVM KW: false（429 deferred；DogeOS / LaikaSuperApp 已读）
- BTC KW: false（429 deferred；ShieldedNaka 已读）
- Starknet KW: false（429 deferred；Starknet / HOKORI_QUANTUM 已读）
- 静号补漏: false（user/search「Elysium mint」429 deferred，ran=false）
- kwCore打新: false（advanced_search 1 次 429 deferred）
- 薄栏 mentions: false（user/mentions LayerZero_Core / TapeAIAgent / GIWA_by_Upbit 均 429）
- 其余 mentions / Discord Peek: deferred

## cursors
- ufCursor: start=1753 @elysiumverse → next=1774 @asciipad（UF_LEN=3018；计划分片 50 至 1804 @0padfun；实际 user/tweets 连续子集 20 个 kept，位置 1753–1773 止于 @plumbers_wtf，其中 1754 @ShinobRH 已在 NF_skip 未再读；404：elysiumverse / GTAFiPad / pillowbookRH / PepeCodeCracker / omenpad / PunchInBNB 已写入 NF_skip）。cursor 仅按实际连续读取前进，不跳过未读号 1774–1803。
- fatCursors: agentPad 0 @BuildNBuild_ai（404）→ 1 @orbitagentid；bnAgent 313 @ElysAgentAI → 314 @CherylB83488；elysium 222 @holymolyfun → 223 @ElysiumAgent；freeMint 415–419 在 UF 子集已读（417 PunchInBNB 404），420 @coinfinfun 厚表已读 → 421 @forgepass_。

## silentAccounts
- ran: false
- seen/sentToReview/admitted/skipped: 0
- reason: GetXAPI user/search「Elysium mint」429，记 deferred
- plannedLane: Elysium（scripts/silent_accounts.py plan --round 2623，index=5）

## admits / updates
- 新收录：无。
- @plumbers_wtf（UF 子集）：12-08 06:07–06:16 CST 多为社区 RT（8,888 PLUNGERS 先 FREE MINT、5,555 PLUMBERS 后 PAID MINT），官号最新原创帖 12-04 01:45 CST，未见铸造钟点。已有卡 plumbers-plungers（R1816），不新收。
- @LayerZero_Core 12-08 01:24 CST Safe 扩展到 Zero；00:16 CST vPerps on Vision Makers（ATLAS）——非打新。
- @Starknet 12-08 01:30 CST Starknet coins 上 Pumpfun 可交易——非新 mint。
- @Enter_Elysium 12-08 04:23 CST RT LiquidV $LIQDV reserved on HyperCore——已有卡 liquidv（R1620）。
- quantomgrid：同窗续盯，白名单/GTD 仍 LIVE，截止 14:27 CST；R2615 已通知，不重推。
- qlock：最新官帖仍为 04:26 CST 免费铸；R2620 已通知，不重推。
- district-49：17:00 CST launches，距约 10.4 小时，不推。
- Canton/Glaze/TokenWorks 软债已刷（canton.network 200、belikejose.cc 200、playground.token.works 200、glazecorp.io 仍 429）。
- NF_skip 新增：elysiumverse、GTAFiPad、pillowbookRH、PepeCodeCracker、omenpad、PunchInBNB、BuildNBuild_ai。

## push
- pushSha: 8cfd7b8（R2623: GetXAPI scout, no new admits）
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
