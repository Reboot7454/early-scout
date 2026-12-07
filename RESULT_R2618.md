# RESULT R2618

- round: 2618
- at: 2026-12-08 03:38 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid 白名单/GTD 仍处 R2615 已通知的同一窗口（01:39:31–14:27 CST），不重推。推送成功。
- newThisRound: []
- firstTimeLe2h: []
- le2hCurrent: [quantomgrid]（开窗 01:39:31 CST；≤2h 计至 03:39:31 CST，同窗已通知）
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。判断、评分与文案为本地兜底。
- discordPeekDeferred: true
- docsSynced: true
- tenLanes: true（薄栏独立 KW 本轮 deferred；官号 user/tweets 覆盖 LZ/Tape/GIWA/Doge/BTC/Starknet/Elysium；厚表已抽样）
- provider: getxapi
- note: 不覆盖已推的 R2614 量子系列补收与 R2615 已推内容；本轮为 GetXAPI 例行扫 R2618。未调用共享 Grok Bot X 工具。未改 evening_reserve=250（维持 80）。

## X / GetXAPI quota
- sharedRemaining: 0（重置 2026-12-08 08:00 CST；本轮未调用共享 X 工具）
- getxapi.balance_total_before: 39.9
- getxapi.balance_total_after: 39.845
- getxapi.spendUsdEst: 0.055（按账户 balance_total 差额；计划积分优先扣。客户端 calls 统计为 0.049）
- getxapi.calls: 51（客户端统计含 2 次不计费 account/me + 49 次成功 user/tweets；404/429 记入 ledger，ledgerCount=62：user/tweets 404 ×6、advanced_search 429 ×5）
- tweetAttempts: 55（成功 49，404：CapricornH00D / aetherinu / playplotrise / launchanchor / fatpumpsfun / squeekchain）
- remainingBefore: 39900
- remaining: 39845
- softCap: 40
- minSpend: 20
- mode: ample-getxapi
- evening_reserve: 未改为 250（用户未批准；维持脚本默认 80）
- primaryPath: user/tweets + official HTTP
- kwDeferred: true（advanced_search 打新连续 5 次 429，硬退避 5s/15s/30s/60s 后仍失败，其余关键词 lane 立即 deferred）

## laneReads
- LayerZero KW: false（search 429 deferred；官号 LayerZero_Core user/tweets 已读）
- Tape/电路 KW: false（deferred；TapeAIAgent/Blonskr/coinop_tape/bitcointapes 已读）
- GIWA KW: false（deferred；GIWA_by_Upbit/YeonPad/Jumak_app 已读）
- DogeEVM KW: false（deferred；DogeOS 已读）
- BTC KW: false（deferred；ShieldedNaka/quantum_punks/alkanesagentic/量子系列官号已读）
- Starknet KW: false（deferred；Starknet/Bramble_fi 已读）
- kwCore打新: false（deferred，已按指令先试打新再停）

## cursors
- ufCursor: start=1562 @https_elysium → next=1612 @FreeMemeApp（按 handle 定位；UF_LEN=3018；计划 50，实际 user/tweets 子集 14，其中 5 个 404 已写入 NF_skip；cursor 前进到计划 next）
- fatCursors: 本轮已抽样并按实际抽样账号前进：agentPad 906 @Avrenfun → 909 @Talos_markets（已读 Avrenfun/spurfamily/qlabdotsh）；bnAgent 307 @agentseatlol → 309 @AIMMinerBSC（agentseatlol/yuange99988852）；elysium 216 @cattopxl → 218 @pofflyonchain（cattopxl/Elytrafi_）；freeMint 406 @Tinylegends_io → 408 @Ambrosiadotcom（Tinylegends_io/AGNTX_HQ）。

## silentAccounts
- ran: false
- seen/sentToReview/admitted/skipped: 0
- reason: advanced_search 429 已 deferred，未再打 user/search
- plannedLane: 打新（scripts/silent_accounts.py plan --round 2618，index=0，userQuery「fair mint」；全栏轮换，由 R2617 的 Starknet index=10 轮到下一栏，非只搜 Elysium/BNB/Robinhood。因 KW deferred 未跑）

## admits / updates
- 无新收录。
- **quantomgrid**：同窗续盯。白名单/GTD 仍 LIVE，截止 14:27 CST，官网/launchpad 仍 200 且 GTD live/Free。R2615 已按首次 ≤2h 通知，本轮不重推。
- 刷新：quantum-punks 公开铸仍 live（开后已 >2h，已通知）；qbit-btc mint live（R2614 已说明，>2h）；pi-mint 窗已于 12-07 21:00 CST 结束且仍 0 份未 finalize；coffee-agents 免费窗已过；schrodinger-cats 仍售罄；quantumguys 仍在收钱包、未见开铸钟点；QSI/Qubit Dogs/EQC20 官网 200、无官推，状态不变。
- 既有台子更新（不新收、不重推）：@onepumpcc 03:17 CST 上线 lock & burn 锁仓/销毁证明功能（非铸造窗）；@AscendLaunch 03:07 CST King of the Hill 第 1 周获奖；@Starknet 01:30 CST 称 Starknet 币可在 Pumpfun 内交易；@LayerZero_Core 仍为已记录的 Safe 扩展到 Zero 与 vPerps；@Ord_Dropz 仍见 DigiGolds 等二次市场成交。
- Canton/Glaze/TokenWorks 软债已刷（playground.token.works 200、canton.network 200、belikejose.cc 200、glazecorp.io 仍 429）。runinai.com 本轮 HTTPS 200（标题 RuninAI · $RMINE Mining）。
- NF_skip 新增：CapricornH00D、aetherinu、playplotrise、launchanchor、fatpumpsfun（UF 分片 404），均未连刷。squeekchain 本轮 GetXAPI 再 404，属焦点官号，未写入 NF_skip。

## push
- pushSha: 3f42df34b1e4133c47c77c5e15484363db7fe8bb
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
