# RESULT R2585

- round: 2585
- time: 2026-12-07 09:39 CST (Asia/Shanghai)
- mode: ample
- remainingBefore: 848
- remaining: 812
- xReads: 33
- xReadsMain: 30
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufCursor: 644 @Czidagent
- ufShard: 568 @elysiuminu → 643 @BotAi_MEME（unique=50，wrap=false；跳过 25 个已知 NF/suspended；下一 cursor 644 @Czidagent）
- fatCursors: agentPad 511 @AgentBelievers / bnAgent 210 @BNBDog_meme / elysium 293 @Eely_elysium / freeMint 549 @AgentDragons09
- mentionsThis: Tape/电路, GIWA, DogeEVM
- mentionsNext: BTC, Starknet, LayerZero
- mentionsNextRest: 台子/Meme
- coreKwThis: 打新, 挖矿, 台子/Meme, Elysium
- coreKwDeferred: [GO盘]
- docsSynced: true
- dsFallback: true
- dsOk: false
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- notifyReason: 2 个新收录（QuantomGrid、Mkrv）；无新的首次 ≤2h 窗；Satlings 公售 12:00 CST 尚未 ≤2h，不提前通知
- newThisRound: quantomgrid, mkrv
- le2h: []
- openedThisRound: []
- candidateCount: 5652
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: b0e4998b52caafd6e2c112f34f136d8e9931ed36
- focusBanRespected: true

## laneReads
- userFollowWatch shard: ran（2 reads；568 @elysiuminu 起，跳过 25 个已知 NF/suspended，取 50 unique，止 643 @BotAi_MEME，cursor 前进至 644 @Czidagent，wrap=false）
- must/≤2h: ran（2 reads，含 @0xwhom 必盯、只看不追买；已售罄，本轮不新建卡）
- thinWatch: ran（8 batches / 208 unique；qlen≤512 无法压进 5–6 批，全读优先于 softCap）
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran
- thinKW BTC: ran
- thinKW Starknet: ran
- fat agentPad: ran（476 fistagent_bnb → next 511 AgentBelievers，n=25，1 read）
- fat bnAgent: ran（184 dotBots_ai → next 210 BNBDog_meme，n=26，1 read）
- fat elysium: ran（268 elythoria → next 293 Eely_elysium，n=25，1 read）
- fat freeMint: ran（520 symphonyopus → next 549 AgentDragons09，n=25，1 read）
- coreKW 打新: ran
- coreKW 挖矿: ran
- coreKW 台子/Meme: ran
- coreKW Elysium: ran（补上轮延期）
- coreKW GO盘: deferred（本轮 4 条核心栏已含打新）
- mentionsThin Tape/电路: ran
- mentionsThin GIWA: ran
- mentionsThin DogeEVM: ran
- mentionsRest 挖矿: ran

## silentAccounts
- ran: true
- seen: 30
- sentToReview: 0
- admitted: 0
- skipped: 30
- deferredHandles: [Xeiro88, layeredlightart, PONEGLYPHSTRADE, Optimism]
- skipReasons: {too_many_posts: 21, already_in_library: 4, profile_unresolved: 5}
- lane: 打新
- index: 0
- userQuery: fair mint
- mentionQuery: has:mentions has:links ("fair mint" OR "free mint" OR whitelist OR beetleai.fun OR beetleai) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all
- admittedIds: []
- reviewedRejected: []
- reads: 2
- note: silentCap=2，不计入 softCap。index=0 打新，userQuery「fair mint」，全栏轮换未锁在 Elysium/BNB/Robinhood。队列空，第二枪为计划中的第三方 mentions。search_users 工具不可用，第一枪 fallback 为 search_posts_all。filter sentToReview=0，静号路径 admitted=0。profile_unresolved 五户中 @quantumgrid21 已由主路径（BTC 薄栏点名 + 官网核验）收录为 quantomgrid，不转入下一轮 deferred；其余四户结转，供下一轮在 silentCap 内批量解析。payload 未提交。

## 本轮判断（本地兜底）
- 新收 quantomgrid：官网 https://quantomgrid.com/ HTTPS 200 且回链 @quantumgrid21。Bitcoin Ordinals，10,000 个像素角色，自称免费铭刻（自备网络费），白名单申请已开，铸造日期 Soon。与 quantumgrid.com 及其他库内 Quantum 项目不是同一项目。未标 focus。
- 新收 mkrv：官网 https://mkrv.trade/ HTTPS 200 且回链 @mkrvtrade。Elysium 意图执行协议，白皮书已开，页上给出浏览器合约 0xee61ace25fb222557298d4a97b9fdde939afd983，达到 Elysium 已宣布+明确部署门槛。开号约 8 天、89 粉 / 35 帖。不是限时铸窗。未标 focus。
- 跳过 Zamaksary/GiwaPad：无官网、仅 2 粉，GIWA Sepolia 个人测试网日记，库内已有 @giwapad_xyz / @giwapadsol。
- Satlings：09:12 CST 官帖提醒 satsea 白名单要连对 checker 地址；公售仍为今日 12:00 CST。核验时（09:39 CST）尚未 ≤2h，不提前通知。
- TheEyesBTC / AntNestWars / Unswappable / Platomus / Elysio / EELY：仅进度或防骗/产品说明，无新的首次 ≤2h 窗，不重推。
- Canton / Glaze / TokenWorks：已刷 lastChecked（canton 200，glaze.network 仍为 Stan 待售，glazecorp.io 429，playground.token.works 200）。

## 下轮
- UF 从 644 @Czidagent 继续分片；勿再跑 post-reset-full。
- 核心栏优先补 GO盘，打新仍须在 alloc.kwCore≥1 时保留。
- mentions 下一组：BTC, Starknet, LayerZero；mentionsRest：台子/Meme。
- 静号下一栏按 11 栏轮换；第二枪先批量解析 deferredHandles。
- Satlings 公售 12:00 CST，进入 ≤2h 后再通知。
- discordPeekDeferred=true，需立刻补 Discord Peek。
