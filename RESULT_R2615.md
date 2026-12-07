# RESULT R2615

- round: 2615
- at: 2026-12-08 01:53 CST (Asia/Shanghai)
- notify: true
- notifyReason: 已收录卡 quantomgrid（@quantumgrid21）首次官方开铸窗 — 官帖 01:39:31 CST 宣布 whitelist/GTD mint LIVE，距开窗仍在 2 小时内。无本轮新收录。
- newThisRound: []
- firstTimeLe2h: [quantomgrid]
- le2hCurrent: [quantomgrid]
- dsFallback: true
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- discordPeekDeferred: true
- docsSynced: true
- tenLanes: true（薄栏独立 KW 本轮 deferred；官号 user/tweets 覆盖 LZ/Tape/GIWA/Doge/BTC/Starknet/Elysium）
- provider: getxapi
- officialAutoBuy: N/A
- note: 不覆盖已推的 R2614 量子系列补收；本轮为 GetXAPI 例行扫 R2615。未调用共享 Grok Bot X 工具。未改 evening_reserve=250。

## alertMessage

【早期打新雷达 R2615】
QuantomGrid（@quantumgrid21）白名单/GTD 铸造刚开：官帖 01:39:31 CST 宣布 whitelist mint is LIVE，官网 launchpad 显示 GTD live、免费（付比特币网络费），白名单窗约 15 小时，截止 06:27 UTC（今天 14:27 CST）。入口 https://quantomgrid.com/launchpad ，核名单 https://quantomgrid.com/check 。总量 10,000，单笔最多 3。这是该卡首次官方开铸信号。
面板：https://reboot7454.github.io/early-scout/

## X / GetXAPI quota
- sharedRemaining: 0（重置 2026-12-08 08:00 CST；本轮未调用共享 X 工具）
- getxapi.balance_total_before: 40.051
- getxapi.balance_total_after: 40.013
- getxapi.spendUsdEst: 0.038（按账户 balance_total 差额；计划积分优先扣）
- getxapi.calls: 37（主路径 user/tweets；account/me 不计费；打新 advanced_search 5 次 429 重试计入客户端 ledger）
- tweetAttempts: 38（成功 35，404：squeekchain / EmblemOnBSC / alliensmc）
- softCap: 40
- minSpend: 20
- mode: ample-getxapi
- evening_reserve: 未改为 250（用户未批准；维持脚本默认）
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
- ufCursor: start=1412 @EmblemOnBSC → next=1462 @MythosBSC（按 handle 定位，避免 R2614 头部插入错位；计划 50，实际 user/tweets 子集 4，其中 2 个 404 已写入 NF_skip；cursor 前进到计划 next）
- fatCursors: 冻结在 R2613 终点（本轮未抽样厚表）；freeMint 按 handle @PonkeAgent 校正为 402

## silentAccounts
- ran: false
- seen/sentToReview/admitted/skipped: 0
- reason: advanced_search 429 已 deferred，未再打 user/search
- plannedLane: GIWA（全栏轮换，非只搜 Elysium/BNB/Robinhood）

## admits / updates
- 无新收录。
- **quantomgrid**（已有卡，R2585）：首次官方开铸。@quantumgrid21 01:39:31 CST 宣布 whitelist mint is LIVE / GTD is live，截止 06:27 UTC（14:27 CST）。官网 200，launchpad 显示 GTD live / Free。status=live，le2h=true，focus=false。按首次 ≤2h 通知。
- 刷新：quantum-punks 公开铸仍 live（开后已 >2h，已通知）；qbit-btc mint live（R2614 已说明，>2h）；pi-mint 窗已于 12-07 21:00 CST 结束且仍 0 份未 finalize；coffee-agents 免费窗已过；schrodinger-cats 仍售罄；quantumguys 仍在收钱包、未见开铸钟点；Canton/Glaze/TokenWorks 软债已刷（glazecorp.io 仍 429）。
- NF_skip 新增：EmblemOnBSC、alliensmc（UF 分片 user/tweets 404，未连刷）。squeekchain 本轮 GetXAPI 亦 404，但属焦点官号，未写入 NF_skip。

## push
- pushSha: 72c3aa32f45549573f2092043c9ed124b32af7a0
- docsSynced: true
- 面板：https://reboot7454.github.io/early-scout/
