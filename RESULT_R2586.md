# RESULT R2586

- round: 2586
- time: 2026-12-07 10:10:56 CST (Asia/Shanghai)
- mode: ample
- remainingBefore: 781
- remaining: 746
- xReads: 35
- xReadsMain: 30
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 2
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufCursor: 704 @BSCAgentAI
- ufShard: 644 @Czidagent → 703 @HashwardOnline（unique=50，wrap=false；跳过 10 个已知 NF/suspended；下一 cursor 704 @BSCAgentAI）
- fatCursors: agentPad 548 @patchagentbnb / bnAgent 243 @VAULT_GENT / elysium 317 @shroomsdotfun / freeMint 576 @Kuroshironft
- mentionsThis: BTC, Starknet, LayerZero
- mentionsNext: Tape/电路, GIWA, DogeEVM
- mentionsNextRest: 挖矿
- coreKwThis: 打新, GO盘, 挖矿, 台子/Meme
- coreKwDeferred: [Elysium]
- docsSynced: true
- dsFallback: true
- dsOk: false
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- notifyReason: 无新收录。Satlings 公售 12:00 CST 首次进入 ≤2h（核验时约 1.82 小时）；既有 00:00 CST 窗已通知，本轮通知公售窗。
- newThisRound: []
- le2h: [satlings]
- firstTimeLe2h: [satlings]（satlings-2026-12-07-1200）
- openedThisRound: []
- candidateCount: 5652
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: de01e8cd127bd905a98e4b6830d70c20e51e8969
- focusBanRespected: true

## laneReads
- userFollowWatch shard: ran（2 reads；644 @Czidagent 起，跳过 10 个已知 NF/suspended，取 50 unique，止 703 @HashwardOnline，cursor 前进至 704 @BSCAgentAI，wrap=false）
- must/≤2h: ran（2 reads；本轮命中多为 @SatlingsRGB 钱包/检查页说明，公售未取消）
- thinWatch: ran（8 batches / 209 unique；qlen≤512 无法压进 5–6 批，全读优先于 softCap；NF TapeFractal）
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran
- thinKW BTC: ran
- thinKW Starknet: ran
- fat agentPad: ran（511 AgentBelievers → next 548 patchagentbnb，n=25，1 read）
- fat bnAgent: ran（210 BNBDog_meme → next 243 VAULT_GENT，n=25，1 read）
- fat elysium: ran（293 Eely_elysium → next 317 shroomsdotfun，n=24，1 read）
- fat freeMint: ran（549 AgentDragons09 → next 576 Kuroshironft，n=25，1 read）
- coreKW 打新: ran
- coreKW GO盘: ran（补上轮延期）
- coreKW 挖矿: ran
- coreKW 台子/Meme: ran
- coreKW Elysium: deferred（本轮 4 条核心栏已含打新与 GO盘）
- mentionsThin BTC: ran
- mentionsThin Starknet: ran
- mentionsThin LayerZero: ran
- mentionsRest 台子/Meme: ran

## silentAccounts
- ran: true
- seen: 36
- sentToReview: 0
- admitted: 0
- skipped: 36
- deferredHandles: []
- skipReasons: {too_many_posts: 34, protected: 2}
- lane: 挖矿
- index: 1
- userQuery: GPU mine
- mentionQuery: has:mentions ("GPU mine" OR "NFT miner" OR "PoW mine") -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: get_users_by_usernames
- admittedIds: []
- reviewedRejected: []
- reads: 2
- note: silentCap=2，不计入 softCap。index=1 挖矿，userQuery「GPU mine」，全栏轮换未锁在 Elysium/BNB/Robinhood。上一轮 deferredHandles（Xeiro88 / layeredlightart / PONEGLYPHSTRADE / Optimism）本轮用 get_users_by_usernames 一次批量解析，四个都是 too_many_posts，队列清空。search_users 不可用，第一枪 fallback 为 search_posts_all「GPU mine」。filter sentToReview=0，静号路径 admitted=0。未见 0 帖膨胀壳。payload 未提交。

## 本轮判断（本地兜底）
- 无新收录。
- 跳过 QuantumQurve（@QuantumQurve）：2026-12-06 23:44 UTC 开号，3 粉 / 1 帖，无官网；所引文章帖 2129749274132918272 已 404。名称易与库内 @Qurve_fun / qurve.fun 混淆，证据不足，不收。额外 2 次 X 读取计入 xReadsExtra。
- 跳过 cubebotio：cubebot.io 是自托管 AI agent 运行时开源项目（GitHub vicotrbb/cubebot），页上无官推互证、无合约。Robinhood 上的 $CUBE 来自 @ponsdotfamily，合约 0x2bad0ef8832e7e89c666fec3e507470c19e5af23 未验证，不能凭同名收录。
- 跳过 nonce_win、URise/devhunt、qumpfun 推销、asmd8888（仅转发已收的 QuantomGrid）、Ammora 测试网日记、Tape 社区噪音；globemkts / offrouter 已在库内。
- Satlings：公售仍为今日 12:00 CST（Sunday 16:00 UTC）、6,000 sats、每钱包最多 3。官网与 satlings.xyz/check 仍 200 并回链 @SatlingsRGB。09:51 CST 官帖更正挖掘地址（用连到 satsea 的 BTC 地址，存款地址不能挖）；09:42 CST 提醒用登记时的 taproot/bc1p 在检查页核对。核验时（10:10:56 CST）距开售约 1.82 小时，首次进入 ≤2h。R2566 已通知 00:00 CST 窗；本轮通知 12:00 公售窗，并写入 le2hAlreadyNotified satlings-2026-12-07-1200。
- EELY Explore 增 24h Trending / 页内兑换、RuninAI $RMINE 仍对 Agent ID 开放、packswap Week 4 积分、owlgate TapeOut 地板、HOKORI 辩解：均为已知项目进度，不是新的首次 ≤2h 窗，不重推。
- Canton / Glaze / TokenWorks：已刷 lastChecked（canton 200，glaze.network 仍为 Stan 待售，glazecorp.io 429，playground.token.works 200）。

## 下轮
- UF 从 704 @BSCAgentAI 继续分片；勿再跑 post-reset-full。
- 核心栏优先补 Elysium，打新仍须在 alloc.kwCore≥1 时保留。
- mentions 下一组：Tape/电路, GIWA, DogeEVM；mentionsRest：挖矿。
- 静号下一栏按 11 栏轮换（本轮 index=1 挖矿，下一栏 台子/Meme）；队列已空，第二枪改为搜别人帖里的 @。
- Satlings 12:00 CST 公售窗已通知，勿因同一窗再推。
- discordPeekDeferred=true，需立刻补 Discord Peek。
