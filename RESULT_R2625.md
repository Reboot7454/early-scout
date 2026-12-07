# RESULT R2625

- round: 2625
- at: 2026-12-08 07:54 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid 白名单/GTD 仍处 R2615 已通知的同一窗口（截止 14:27 CST）。QLOCK 免费铸仍为 R2620 已通知的 04:26 CST 官帖。District 49 2026-12-08 17:00 CST FREE mint（已有卡 district-49）距现在约 9 小时，不是 ≤2h。
- alertMessage: ""
- newThisRound: []
- firstTimeLe2h: []
- le2hCurrent: []
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。判断与文案为本地兜底。
- discordPeekDeferred: true
- docsSynced: true
- provider: getxapi
- note: 本轮为 GetXAPI 例行扫 R2625（仍在 2026-12-08 08:00 CST 前窗口）。未调用共享 Grok Bot X 工具。未改 evening_reserve（维持 80）。复用 R2624 脚本为 _r2625_plan.py / _r2625_xpull.py / _r2625_sitecheck.py / _r2625_apply.py，数据 _r2625_x/。

## X / GetXAPI quota
- sharedRemaining: 0（重置 2026-12-08 08:00 CST；本轮未调用共享 X 工具）
- getxapi.balance_total_before: 39.59
- getxapi.balance_total_after: 39.552
- getxapi.spendUsdEst: 0.038（按账户 balance_total 差额）
- getxapi.calls: 38 次 user/tweets（成功 31，404 ×7：Motherlode_fun / dozelatch / dogstarter / ElysiaSealed / volume_live / agentpandaonbnb / HoodTurtleRH）+ advanced_search 11 次 429（LayerZero 5 次含硬退避 5s/15s/30s/60s，其余薄栏 KW 各 1 次，kwCore 打新 1 次）+ user/search 1 次 429（静号「GIWA launch」）+ user/mentions 3 次 429
- tweetAttempts: 38
- searchAttempts: 11（advanced_search）
- remainingBefore: 39590
- remaining: 39552
- xReads: 38
- softCap: 40
- minSpend: 20
- mode: ample-getxapi
- evening_reserve: 维持脚本默认 80
- primaryPath: user/tweets + official HTTP
- kwDeferred: true（按硬顺序先跑薄栏 KW：LayerZero advanced_search 连续 5 次 429，硬退避后仍失败；其后 Tape/电路、GIWA、DogeEVM、BTC、Starknet 各探 1 次仍 429，不再空转退避）

## laneReads
- userFollowWatch 分片: true（20 个，位置 1794–1813）
- 必盯/≤2h: true（quantumgrid21 / qlocks_nft / quantum_punks / Enter_Elysium + 薄栏官号）
- LayerZero KW: false（advanced_search 429 ×5 deferred；官号 LayerZero_Core 已读）
- Tape/电路 KW: false（429 deferred；TapeAIAgent / Blonskr / TapeOutWorld 已读）
- GIWA KW: false（429 deferred；GIWA_by_Upbit 已读）
- DogeEVM KW: false（429 deferred；DogeOS / LaikaSuperApp 已读）
- BTC KW: false（429 deferred；ShieldedNaka 已读）
- Starknet KW: false（429 deferred；Starknet / HOKORI_QUANTUM 已读）
- 静号补漏: false（user/search「GIWA launch」429 deferred，ran=false）
- kwCore打新: false（advanced_search 1 次 429 deferred）
- 薄栏 mentions: false（user/mentions LayerZero_Core / TapeAIAgent / GIWA_by_Upbit 均 429）
- 其余 mentions / Discord Peek: deferred

## cursors
- ufCursor: start=1794 @Motherlode_fun → next=1814 @radiance_meme（UF_LEN=3018；计划分片 50 至 1844 @elysiumfamily_；实际 user/tweets 连续子集 20 个，位置 1794–1813 止于 @volume_live；404：Motherlode_fun / dozelatch / dogstarter / ElysiaSealed / volume_live 已写入 NF_skip）。cursor 仅按实际连续读取前进，不跳过未读号 1814–1843。
- fatCursors: agentPad 2 @agentpandaonbnb（404，已写入 NF_skip）→ 3 @Seethebsc；bnAgent 315 @Pikachanft → 316 @EncoreCards；elysium 224 @Hyperfarmfun → 225 @aethermeme；freeMint 422 @HoodTurtleRH（404，已写入 NF_skip）→ 423 @Gloopix_。

## silentAccounts
- ran: false
- seen/sentToReview/admitted/skipped: 0
- reason: GetXAPI user/search「GIWA launch」429，记 deferred；silent plan 第二条 search_posts_all 同属搜索端点（advanced_search 已连续 429），未再空转
- plannedLane: GIWA（scripts/silent_accounts.py plan --round 2625，index=7）

## admits / updates
- 新收录：无。
- 本轮所有已读账号均无上一轮（07:17 CST）之后的新帖；最新帖为 @HOKORI_QUANTUM 12-08 05:40 CST 转发。
- UF 子集：已读账号最新帖多为 11 月；@FUSED_OFFICIALS 最新 12-07 17:46 CST，@giwagmi 最新 12-05 18:30 CST；@0padfun / @sifrswap 0 帖。无新 mint/open 信号。
- 线索 @bitsbrc：本轮未重读、未额外搜索，无新证据，维持 R2624 不收录。
- quantomgrid：同窗续盯，白名单/GTD 仍 LIVE，截止 14:27 CST；R2615 已通知，不重推。
- qlock：最新官帖仍为 04:26 CST 免费铸；R2620 已通知，不重推。
- district-49：17:00 CST launches，距约 9 小时，不推。
- Canton/Glaze/TokenWorks 软债已刷（canton.network 200、belikejose.cc 200、playground.token.works 200、glazecorp.io 仍 429）。
- NF_skip 新增：Motherlode_fun、dozelatch、dogstarter、ElysiaSealed、volume_live、agentpandaonbnb、HoodTurtleRH。

## push
- pushSha: f27016a（R2625: GetXAPI scout, no new admits）；后续补记提交见 git log
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
