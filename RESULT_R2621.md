# RESULT R2621

- round: 2621
- at: 2026-12-08 05:29 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid 白名单/GTD 仍处 R2615 已通知的同一窗口（01:39:31–14:27 CST）；开窗后 ≤2h 已于 03:39:31 CST 结束，距截止 14:27 CST 约 9 小时，不是新窗口，不重推。
- newThisRound: []
- firstTimeLe2h: []
- le2hCurrent: []
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。本轮判断与文案为本地兜底。
- discordPeekDeferred: true
- docsSynced: true
- tenLanes: true（薄栏独立 KW 本轮 deferred；官号/薄栏 user/tweets 覆盖 LZ/Tape/GIWA/Doge/BTC/Starknet；厚表已抽样）
- provider: getxapi
- note: 本轮为 GetXAPI 例行扫 R2621。未调用共享 Grok Bot X 工具。未改 evening_reserve（维持 80）。

## X / GetXAPI quota
- sharedRemaining: 0（重置 2026-12-08 08:00 CST；本轮未调用共享 X 工具）
- getxapi.balance_total_before: 39.743
- getxapi.balance_total_after: 39.706
- getxapi.spendUsdEst: 0.037（按账户 balance_total 差额）
- getxapi.calls: 37 次 user/tweets（成功 33，404 ×4：MouthyProtocol / KeeperOnElysium / pxviks / Duckslife9）+ advanced_search LayerZero 5 次 429；account/me 不计费
- tweetAttempts: 37
- searchAttempts: 5
- remainingBefore: 39743
- remaining: 39706
- xReads: 37
- softCap: 40
- minSpend: 20
- mode: ample-getxapi
- evening_reserve: 维持脚本默认 80
- primaryPath: user/tweets + official HTTP
- kwDeferred: true（advanced_search LayerZero 连续 5 次 429，硬退避 5s/15s/30s/60s 后仍失败，其余关键词 lane 立即 deferred）

## laneReads
- LayerZero KW: false（search 429 deferred；官号 LayerZero_Core 已读）
- Tape/电路 KW: false（deferred；TapeAIAgent / Blonskr / TapeOutWorld 已读）
- GIWA KW: false（deferred；GIWA_by_Upbit 已读）
- DogeEVM KW: false（deferred；DogeOS / LaikaSuperApp 已读）
- BTC KW: false（deferred；ShieldedNaka 已读）
- Starknet KW: false（deferred；Starknet / HOKORI_QUANTUM 已读）
- kwCore打新: false（deferred）

## cursors
- ufCursor: start=1712 @Ambrosiadotcom（NF 跳过）→ next=1733 @pizzaxone（UF_LEN=3018；计划分片 50 至 1763 @usemodul；实际 user/tweets 连续子集 20：ambrosiafamily、Proxima_DLT、mizukaironft、Eely_elysium、sasapadfun、bagholderfun、PyreOnchain、MouthyProtocol、addzerosfun、nillyfun、Cyra_Dex、tenjofinance、Reflectum_Atlas、MoonLightZero_、PlayRunevorn、KeeperOnElysium、pxviks、AurumworId、Jetwayfi、Conway_IA；404：MouthyProtocol / KeeperOnElysium / pxviks 已写入 NF_skip）。cursor 仅按实际连续读取前进，不跳过未读号 1733–1762。
- fatCursors: 按实际抽样前进：agentPad 913 @FomLaunch → 914 @x0xlive（表尾，下轮 wrap）；bnAgent 311 @Duckslife9 → 312 @agentcity_bsc（Duckslife9 404，写入 NF_skip）；elysium 220 @kairo_market → 221 @District49xyz；freeMint 410 @pxviks → 411 @pickhash_bnb（pxviks 在 UF 子集已读，404）。

## silentAccounts
- ran: false
- seen/sentToReview/admitted/skipped: 0
- reason: advanced_search 429 已 deferred，未再打 user/search
- plannedLane: GO盘（scripts/silent_accounts.py plan --round 2621，index=3，userQuery「GO launch」）

## admits / updates
- 新收录：无。
- 观察但未收录：@PlayRunevorn 05:04 CST「From ZERO to a new HOOD. The next chapter begins. 🏹 RH」——已有卡 playrunevorn（LayerZero），暗示转向 Robinhood，无 mint/开盘钟点，不新收。@kairo_market 03:00 CST $KAIRO 迁往 Robinhood Chain（已有卡）。@Enter_Elysium 04:23 CST 仍为转发 LiquidV $LIQDV。@sasapadfun 为 meme 雷达/交易推广。
- quantomgrid：同窗续盯，白名单/GTD 仍 LIVE，截止 14:27 CST；R2615 已按首次 ≤2h 通知，不重推。
- qlock：最新官帖仍为 04:26 CST 免费铸；mint 页 200「QLOCK, free mint」；R2620 已通知，不重推。
- Canton/Glaze/TokenWorks 软债已刷（canton.network 200、belikejose.cc 200、playground.token.works 200、glazecorp.io 仍 429）。
- NF_skip 新增：MouthyProtocol、KeeperOnElysium、pxviks、Duckslife9。

## push
- pushSha: e65056c（R2621 GetXAPI scout, no new admits）
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
