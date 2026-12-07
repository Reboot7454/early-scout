# RESULT R2619

- round: 2619
- at: 2026-12-08 04:15 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid 白名单/GTD 仍处 R2615 已通知的同一窗口（01:39:31–14:27 CST）；开窗后 ≤2h 已于 03:39:31 CST 结束，不重推。@Ord_Dropz 04:03 CST 的艺术家小供给「Ghost in the Chaos」（by @bmd4130，16/51，7,077 sats）本地兜底不新收。
- newThisRound: []
- firstTimeLe2h: []
- le2hCurrent: []（QuantomGrid 仍 LIVE 至 14:27 CST，但开窗后 ≤2h 已于 03:39:31 CST 结束，同窗已通知）
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。判断、评分与文案为本地兜底。
- discordPeekDeferred: true
- docsSynced: true
- tenLanes: true（薄栏独立 KW 本轮 deferred；官号/薄栏 user/tweets 覆盖 LZ/Tape/GIWA/Doge/BTC/Starknet；厚表已抽样）
- provider: getxapi
- note: 不覆盖已推的 R2614 量子系列补收与 R2615 已推内容；本轮为 GetXAPI 例行扫 R2619。未调用共享 Grok Bot X 工具。未改 evening_reserve=250（维持 80）。根 data.json 上清掉了量子系列卡片残留的 newThisRound=true 标记（卡片本身保留，round 仍为 2614）。

## X / GetXAPI quota
- sharedRemaining: 0（重置 2026-12-08 08:00 CST；本轮未调用共享 X 工具）
- getxapi.balance_total_before: 39.845
- getxapi.balance_total_after: 39.794
- getxapi.spendUsdEst: 0.051（按账户 balance_total 差额）
- getxapi.calls: 51 次 user/tweets 尝试（成功 46，404 ×5）+ advanced_search 打新 5 次 429；account/me 前后各 1 次不计费
- tweetAttempts: 51（成功 46，404：FreeMemeApp / bagnotary / squeekchain / nibblewage / Ambrosiadotcom）
- searchAttempts: 5
- remainingBefore: 39845
- remaining: 39794
- softCap: 40
- minSpend: 20
- mode: ample-getxapi
- evening_reserve: 未改为 250（用户未批准；维持脚本默认 80）
- primaryPath: user/tweets + official HTTP
- kwDeferred: true（advanced_search 打新连续 5 次 429，硬退避 5s/15s/30s/60s 后仍失败，其余关键词 lane 立即 deferred）

## laneReads
- LayerZero KW: false（search 429 deferred；官号 LayerZero_Core 已读；薄栏补读 PlunderPort 200 但 0 帖）
- Tape/电路 KW: false（deferred；TapeAIAgent / Blonskr / coinop_tape / bitcointapes / TapeOutWorld 已读）
- GIWA KW: false（deferred；GIWA_by_Upbit / YeonPad / Jumak_app 已读；UF 子集含 VordaLaunch）
- DogeEVM KW: false（deferred；DogeOS / LaikaSuperApp 已读）
- BTC KW: false（deferred；ShieldedNaka / quantum_punks / alkanesagentic / 量子系列官号 / crckit_xyz 已读）
- Starknet KW: false（deferred；Starknet / Bramble_fi / HOKORI_QUANTUM 已读）
- kwCore打新: false（deferred，已按指令先试打新再停）

## cursors
- ufCursor: start=1612 @FreeMemeApp → next=1662 @homma_agent（按 handle 定位；UF_LEN=3018；计划 50，实际 user/tweets 子集 8：FreeMemeApp、lodeonelysium、Ringssol、raccoonslimestd、APERTURErh、orvaneperp、bagnotary、VordaLaunch；404：FreeMemeApp / bagnotary 已写入 NF_skip；cursor 前进到计划 next）
- fatCursors: 仅按实际抽样前进：agentPad 909 @Talos_markets → 911 @PandaBuck_（已读 Talos_markets/souffl3launch）；bnAgent 309 @AIMMinerBSC → 310 @AugentFun；elysium 218 @pofflyonchain → 219 @memesurvivor_；freeMint 408 @Ambrosiadotcom → 409 @mizukaironft（Ambrosiadotcom 404，已写入 NF_skip）。

## silentAccounts
- ran: false
- seen/sentToReview/admitted/skipped: 0
- reason: advanced_search 429 已 deferred，未再打 user/search
- plannedLane: 挖矿（scripts/silent_accounts.py plan --round 2619，index=1，userQuery「GPU mine」；全栏轮换，非只搜 Elysium/BNB/Robinhood。因 KW deferred 未跑）

## admits / updates
- 无新收录。
- **quantomgrid**：同窗续盯。白名单/GTD 仍 LIVE，截止 14:27 CST，官网/launchpad 仍 200 且 GTD live/Free。R2615 已按首次 ≤2h 通知；开窗后 ≤2h 已于 03:39:31 CST 结束。本轮不重推。
- 刷新：quantum-punks 公开铸仍 live（开后已 >2h，已通知）；qbit-btc mint live（R2614 已说明，>2h）；pi-mint 窗已于 12-07 21:00 CST 结束且仍 0 份未 finalize；coffee-agents 免费窗已过；schrodinger-cats 仍售罄（04:03 CST 为 Genesis 赠品领取说明）；quantumguys 仍在收钱包、未见开铸钟点；QSI/Qubit Dogs/EQC20 官网 200、无官推，状态不变。
- 观察但未收录：@Ord_Dropz 04:03 CST「Minting now on the Ord Dropz Launchpad — Ghost in the Chaos by @bmd4130」16/51 minted、7,077 sats。供给仅 51 的艺术家合集，无独立项目官推页，本地兜底不新收。
- Canton/Glaze/TokenWorks 软债已刷（playground.token.works 200、canton.network 200、belikejose.cc 200、glazecorp.io 仍 429）。runinai.com 本轮 curl HTTPS 200（标题 RuninAI · $RMINE Mining）。
- NF_skip 新增：FreeMemeApp、bagnotary（UF 子集 404）、Ambrosiadotcom（freeMint 抽样 404）。squeekchain 与 nibblewage 本轮 GetXAPI 404，属焦点官号，未写入 NF_skip。

## push
- pushSha: 04c31ffa03ca42c64ac6c9572470d3d4d7bb029a
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
