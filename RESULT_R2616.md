# RESULT R2616

- round: 2616
- at: 2026-12-08 02:35 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无本轮新收录，也无首次出现的 mint/open ≤2h。QuantomGrid 白名单/GTD 仍处 R2615 已通知的同一窗口（01:39:31–14:27 CST），不重推。推送成功则保持 false。
- newThisRound: []
- firstTimeLe2h: []
- le2hCurrent: [quantomgrid]（开窗 01:39:31 CST，本轮收工时仍在 2 小时内，同窗已通知）
- dsFallback: true
- dsNote: DeepSeek 本轮只试一次 deepseek-flash（思考开启）即返回 401 Authentication Fails，密钥仍无效；立即 dsFallback，未重试、未改用高成本模型。判断、评分与文案为本地兜底。
- discordPeekDeferred: true
- docsSynced: true
- tenLanes: true（薄栏独立 KW 本轮 deferred；官号 user/tweets 覆盖 LZ/Tape/GIWA/Doge/BTC/Starknet/Elysium；厚表已抽样）
- provider: getxapi
- officialAutoBuy: N/A
- note: 不覆盖已推的 R2614 量子系列补收与 R2615 已推内容；本轮为 GetXAPI 例行扫 R2616。未调用共享 Grok Bot X 工具。未改 evening_reserve=250（维持 80）。

## X / GetXAPI quota
- sharedRemaining: 0（重置 2026-12-08 08:00 CST；本轮未调用共享 X 工具）
- getxapi.balance_total_before: 40.013
- getxapi.balance_total_after: 39.957
- getxapi.spendUsdEst: 0.056（按账户 balance_total 差额；计划积分优先扣）
- getxapi.calls: 52（客户端统计含 2 次不计费 account/me + 50 次成功 user/tweets；404/429 记入 ledger）
- tweetAttempts: 56（成功 50，404：elybirds / eloffgrid / elPumpTAO / squeekchain / aone_agent / Elytypess）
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
- ufCursor: start=1462 @MythosBSC → next=1512 @ZERVA_HQ（按 handle 定位，勿用 data.json 冻结 cursor=1354；UF_LEN=3018；计划 50，实际 user/tweets 子集 14，其中 3 个 404 已写入 NF_skip；cursor 前进到计划 next）
- fatCursors: 本轮已抽样并按实际抽样账号前进（不再冻在 R2613）：agentPad 900 @zecpumpcash → 903 @Dogeojrw（已读 zecpumpcash/Soukagent/quantpadcfd）；bnAgent 303 @Fistagent_ → 305 @Bobkjyj（Fistagent_ 0 帖，aone_agent 404）；elysium 212 @ArgusOnElysium → 214 @Skyhooksol（Elytypess 404）；freeMint 402 @PonkeAgent → 404 @ClankBots。

## silentAccounts
- ran: false
- seen/sentToReview/admitted/skipped: 0
- reason: advanced_search 429 已 deferred，未再打 user/search
- plannedLane: DogeEVM（scripts/silent_accounts.py 当轮轮换 index=8；全栏轮换，非只搜 Elysium/BNB/Robinhood。R2615 计划的 GIWA 因当时 KW deferred 未跑，本轮跟随脚本轮换至 DogeEVM，同样因 KW deferred 未跑）

## admits / updates
- 无新收录。
- **quantomgrid**：同窗续盯。白名单/GTD 仍 LIVE，截止 14:27 CST，官网/launchpad 仍 200 且 GTD live/Free。R2615 已按首次 ≤2h 通知，本轮不重推。收工时开窗仍在 2 小时内，le2hCurrent 保留。
- 刷新：quantum-punks 公开铸仍 live（开后已 >2h，已通知）；qbit-btc mint live（R2614 已说明，>2h）；pi-mint 窗已于 12-07 21:00 CST 结束且仍 0 份未 finalize；coffee-agents 免费窗已过；schrodinger-cats 仍售罄；quantumguys 仍在收钱包、未见开铸钟点；QSI/Qubit Dogs/EQC20 官网 200、无官推，状态不变。
- 既有台子更新（不新收、不重推）：@supanova_app 02:00:04 CST 称 HoudiniSwap 已在 Canton 上线入金路由，另有交易赛至 12-11；@LayerZero_Core 00:16:22 CST 称 vPerps 已在 VisionMakersio 上线（非托管永续，非 token mint）；DigiGolds 12-06 的 GTD/公售窗已过，OrdDropz 见二次市场成交。
- Canton/Glaze/TokenWorks 软债已刷（glazecorp.io 仍 429）。
- NF_skip 新增：elybirds、eloffgrid、elPumpTAO（UF 分片 404）、aone_agent、Elytypess（厚表抽样 404），均未连刷。squeekchain 本轮 GetXAPI 再 404，属焦点官号，未写入 NF_skip。

## push
- pushSha: 2ebc2a7bc3313d58fe8ff58a25f2e841e86633b3
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
