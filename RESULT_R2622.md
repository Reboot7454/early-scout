# RESULT R2622

- round: 2622
- at: 2026-12-08 05:59 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid 白名单/GTD 仍处 R2615 已通知的同一窗口（01:39:31–14:27 CST）。QLOCK 免费铸仍为 R2620 已通知的 04:26 CST 官帖。@District49xyz 05:53 CST 宣布 District 49 (D49) launches December 8, 09:00 UTC（=17:00 CST），FREE mint 1 per wallet；已有卡 district-49（R1528），距 17:00 CST 约 11 小时，不是 ≤2h，不推。
- newThisRound: []
- firstTimeLe2h: []
- le2hCurrent: []
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。本轮判断与文案为本地兜底。
- discordPeekDeferred: true
- docsSynced: true
- tenLanes: true（薄栏独立 KW 本轮 deferred；官号/薄栏 user/tweets 覆盖 LZ/Tape/GIWA/Doge/BTC/Starknet；厚表已抽样）
- provider: getxapi
- note: 本轮为 GetXAPI 例行扫 R2622（仍在 2026-12-08 08:00 CST 前窗口）。未调用共享 Grok Bot X 工具。未改 evening_reserve（维持 80）。

## X / GetXAPI quota
- sharedRemaining: 0（重置 2026-12-08 08:00 CST；本轮未调用共享 X 工具）
- getxapi.balance_total_before: 39.706
- getxapi.balance_total_after: 39.668
- getxapi.spendUsdEst: 0.038（按账户 balance_total 差额）
- getxapi.calls: 38 次 user/tweets（成功 31，404 ×7：pizzaxone / pickhash_bnb / JustGivingPad / boostockxyz / Puppet_pro / DividingSpoils / ShinobRH）+ advanced_search 打新 5 次 429
- tweetAttempts: 38
- searchAttempts: 5
- remainingBefore: 39706
- remaining: 39668
- xReads: 38
- softCap: 40
- minSpend: 20
- mode: ample-getxapi
- evening_reserve: 维持脚本默认 80
- primaryPath: user/tweets + official HTTP
- kwDeferred: true（advanced_search 打新连续 5 次 429，硬退避 5s/15s/30s/60s 后仍失败，其余关键词 lane 立即 deferred）

## laneReads
- LayerZero KW: false（search 429 deferred；官号 LayerZero_Core 已读）
- Tape/电路 KW: false（deferred；TapeAIAgent / Blonskr / TapeOutWorld 已读）
- GIWA KW: false（deferred；GIWA_by_Upbit 已读）
- DogeEVM KW: false（deferred；DogeOS / LaikaSuperApp 已读）
- BTC KW: false（deferred；ShieldedNaka 已读）
- Starknet KW: false（deferred；Starknet / HOKORI_QUANTUM 已读）
- kwCore打新: false（deferred；本轮先试打新关键词，仍 429）

## cursors
- ufCursor: start=1733 @pizzaxone → next=1753 @elysiumverse（UF_LEN=3018；计划分片 50 至 1783 @RimeGlow；实际 user/tweets 连续子集 20：pizzaxone、pickhash_bnb、brewpadlat、JustGivingPad、Thedawgzrh、0utdotfun、eserchain、boostockxyz、kinetraagent、securityum_xyz、lontralaunchxyz、playraidfolk、hwandotio、Zero_Kitties、nave_hl、thejenslax、foodcoinpf、Puppet_pro、Zunki_xyz、DividingSpoils；404：pizzaxone / pickhash_bnb / JustGivingPad / boostockxyz / Puppet_pro / DividingSpoils 已写入 NF_skip）。cursor 仅按实际连续读取前进，不跳过未读号 1753–1782。
- fatCursors: agentPad 914 @x0xlive 已读，914 为表尾，下一位置 wrap 到 0 @BuildNBuild_ai；bnAgent 312 @agentcity_bsc → 313 @ElysAgentAI；elysium 221 @District49xyz → 222 @holymolyfun；freeMint 411 @pickhash_bnb（UF 404）及 412 @playraidfolk、413 @Zero_Kitties（UF 已读）、414 @ShinobRH（厚表 404）→ 415 @theflyingcareco。

## silentAccounts
- ran: false
- seen/sentToReview/admitted/skipped: 0
- reason: advanced_search 429 已 deferred，未再打 user/search
- plannedLane: LayerZero（scripts/silent_accounts.py plan --round 2622，index=4，userQuery「LayerZero OFT」）

## admits / updates
- 新收录：无。
- 观察但未收录：@District49xyz 05:53 CST「District 49 (D49) launches December 8, 09:00 UTC」+ FREE mint 1 per wallet + 引擎 2.0。已有卡 district-49（R1528），已刷新 whatsNew 与 upcomingLaunchAt=2026-12-08 17:00 CST。不是 ≤2h。
- @Zero_Kitties 12-07 01:59 CST「mint is LIVE on Robinhood Chain」免费铸：已有卡，开后已超过 2 小时，刷新为 live，不重推。
- @hwandotio 今日帖为韩国溢价结算说明，非新 mint。
- @x0xlive 03:55 CST holder drops live，非新铸造窗。
- quantomgrid：同窗续盯，白名单/GTD 仍 LIVE，截止 14:27 CST；R2615 已按首次 ≤2h 通知，不重推。
- qlock：最新官帖仍为 04:26 CST 免费铸；R2620 已通知，不重推。
- Canton/Glaze/TokenWorks 软债已刷（canton.network 200、belikejose.cc 200、playground.token.works 200、glazecorp.io 仍 429）。
- NF_skip 新增：pizzaxone、pickhash_bnb、JustGivingPad、boostockxyz、Puppet_pro、DividingSpoils、ShinobRH。

## push
- pushSha: fb0ba47（R2622: GetXAPI scout, no new admits）
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
