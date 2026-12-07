# RESULT R2584

- round: 2584
- time: 2026-12-07 09:11 CST (Asia/Shanghai)
- mode: ample
- remainingBefore: 910
- remaining: 871
- xReads: 33
- xReadsMain: 30
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufCursor: 568 @elysiuminu
- ufShard: 509 @bububullfun → 567 @goPitLane（unique=50，wrap=false；509 @bububullfun 在 NF/suspended 名单中跳过，未单独重试；下一 cursor 568 @elysiuminu）
- fatCursors: agentPad 476 @fistagent_bnb / bnAgent 184 @dotBots_ai / elysium 268 @elythoria / freeMint 520 @symphonyopus
- mentionsThis: BTC, Starknet, LayerZero
- mentionsNext: Tape/电路, GIWA, DogeEVM
- mentionsNextRest: 挖矿
- coreKwThis: 打新, 挖矿, 台子/Meme, GO盘
- coreKwDeferred: [Elysium]
- docsSynced: true
- dsFallback: true
- dsOk: false
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- notifyReason: 2 个新收录（含正在 Starknet 主网铸造的 Quantum Cats）；无新的首次 ≤2h 窗；Satlings 公售 12:00 CST 尚未 ≤2h，不提前通知；R2583 九笔新收与既有已通知窗口不重推
- newThisRound: qcats-starknet, stark-goblin
- le2h: []
- openedThisRound: []
- candidateCount: 5650
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: 41d6700647ab531a303d81da12323a7c2781bdde
- focusBanRespected: true

## laneReads
- userFollowWatch shard: ran（2 reads；509 @bububullfun 起，跳过 9 个已知 NF/suspended，取 50 unique，止 567 @goPitLane，cursor 前进至 568 @elysiuminu，wrap=false）
- must/≤2h: ran（2 reads，含 @0xwhom 必盯、只看不追买；库内尚无该卡，已售罄故本轮不新建卡）
- thinWatch: ran（8 batches / 207 unique；qlen≤512 无法压进 5–6 批，全读优先于 softCap）
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran
- thinKW BTC: ran
- thinKW Starknet: ran
- fat agentPad: ran（444 abtc_agent → next 476 fistagent_bnb，n=26，1 read）
- fat bnAgent: ran（147 shibagentid → next 184 dotBots_ai，n=25，1 read）
- fat elysium: ran（243 nouns_elysium → next 268 elythoria，n=25，1 read）
- fat freeMint: ran（491 kangozro 起，kangozro 已在薄栏去重，实际读取随后账号 → next 520 symphonyopus，n=25，1 read）
- coreKW 打新: ran
- coreKW 挖矿: ran
- coreKW 台子/Meme: ran
- coreKW GO盘: ran
- coreKW Elysium: deferred（本轮 4 条核心栏已含打新）
- mentionsThin BTC: ran
- mentionsThin Starknet: ran
- mentionsThin LayerZero: ran
- mentionsRest 打新: ran

## silentAccounts
- ran: true
- seen: 51
- sentToReview: 1
- admitted: 1
- skipped: 50
- deferredHandles: []
- skipReasons: {too_many_posts: 41, no_product_signal: 2, already_in_library: 7}
- lane: Starknet
- index: 10
- userQuery: Starknet mint
- mentionQuery: has:mentions (Starknet OR Bramble) (mint OR launchpad) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all
- admittedIds: [stark-goblin]
- reviewedRejected: []
- reads: 2
- note: silentCap=2，不计入 softCap。index=10 Starknet，userQuery「Starknet mint」，全栏轮换未锁在 Elysium/BNB/Robinhood。R2583 已清空 deferred 队列，本轮第二枪为计划中的第三方 mentions。search_users 工具不可用，第一枪 fallback 为 search_posts_all（start_time 与计划 mentions 窗口 2026-12-06T01:01:15Z 对齐，未分页）。filter 只放行 @StarkGoblin（0 粉 / 3 帖，官网 starkgoblin.fun HTTPS 200 且回链官推），已收录为 stark-goblin。@feltpad（6 帖）与 @QCatsnft（10 帖）因 too_many_posts 未走静号送审；Quantum Cats 经本轮已付费回看帖做主路径本地收录，不记入 silent admitted。feltstarknet.xyz 本轮 HTTPS 握手失败 / HTTP 500，feltpad 未收录。payload 在 /tmp 与本机 _r2584_x，未提交。未改轮次号、未改写历史卡正文。未用④换③。

## xQuota note
R2584 为 08:00 CST 日额重置后本配额日第二轮（第一轮是 R2583 post-reset-full，08:27 CST）。按 ample 节奏，不重跑 post-reset-full，不重复探针。开跑前探针 earlyscoutquota_r2584 已消耗 1 读，其后 X 报 909/1000（resets 2026-12-08T00:00:00.000Z=08:00 CST），故 remainingBefore=910，xReadsProbe=1。python3 scripts/x_budget.py 909：mode=ample，softCap=28，minSpend=20，silentCap=2，alloc uf=2 / mustLe2h=2 / kwThin=6 / kwCore=4 / mentionsThin=3 / mentionsRest=1 / ufAccountShard=50 / silent=2。增量 start_time=2026-12-07T00:20:00Z（08:20 CST，与 R2583 收工 08:27 略重叠），不用 24h 回看。主路径 30 次：① UF 分片 2、② 必盯/≤2h 2、薄栏 Watch 全读 8（qlen≤512，207 unique 无法压进 5–6 批，全读优先，因此主路径略超 softCap 28，未砍栏）、厚表分片 4（每表 1 次，能装进 512 的约 25–26 unique，不是 30）、③ 六条薄栏独立关键词各 1、⑤ 核心栏 4（含打新；Elysium 记入 coreKwDeferred）、⑥ 薄栏 mentions 3（BTC、Starknet、LayerZero）、⑦ 其余 mentions 1（打新）。④ 静号 2 次在 softCap 之外。同 handle 每轮只读 1 次。from: 查询花费前按 qlen≤512 重切。xReads=33（probe 1 + main 30 + silent 2），不低于 minSpend=20。收工 remaining 871/1000（主路径与静号期间另有少量共享占用）。未为凑额度探索性读，未分页，NF/suspended 未单独重试。下轮 mentionsNext 为 Tape/电路、GIWA、DogeEVM；mentionsNextRest 为 挖矿。

## admits
- qcats-starknet（@QCatsnft / https://strkquantumcats.com/）：自称 Starknet 上首个抗量子 SNIP-721 像素猫 NFT，总量 10,000，每只 16 STRK。官网 HTTPS 200，标题 QCATS Mint — Quantum Cats on Starknet，写明 Live on Starknet mainnet，页内给出合约 0x055409e2988989198b07406777b2d735e6503dedf828fc27d6d3d15658e25b36（Voyager）。资料栏与官帖均解析到该官网（X→站点已确认）；本轮官网 HTML 未见 x.com 回链。2026-12-07 02:51 CST 官帖称 mint is LIVE。官号 2026-11-07 开号，本轮 2 粉 / 10 帖。与库内 schrodinger-cats（Bitcoin / @pqsbcats）以及用户点名已售罄、仅必盯不追买的 Qubit Cats（@0xwhom）不是同一项目。真新且铸造进行中，通知。合约与已铸数量未独立核验。
- stark-goblin（@StarkGoblin / https://starkgoblin.fun/）：Starknet 上的 Launchy 行情台，带 $GOBLIN 交易入口。官网 HTTPS 200，标题匹配，页内回链 @StarkGoblin。自报合约 0x012a0d997db97e8a7b844c5be190c0c818d7b90c1b59bf8ad679831423f13d55。官号 2026-12-07 02:21 CST 开号，本轮 0 粉 / 3 帖。经静号 filter 放行后收录。是行情前端/自身代币，不是免费铸窗。与库内 stark-launchy 及若干 Goblin 同名卡不是同一项目。合约未独立核验。真新，通知。

全部新卡 focus=false，均有推特链接。评分与文案为本地兜底（dsFallback）。

## updates (no re-notify)
- satlings：08:43 CST 官帖再确认公售 04:00 UTC=今日 12:00 CST、6,000 sats、每钱包最多 3。R2566 已通知既有 00:00 CST 窗（le2hAlreadyNotified.satlings-2026-12-07-0000）。核验时（约 09:10 CST）距公售仍约 3 小时，尚未 ≤2h，不提前通知。
- coffee-agents：08:24 CST 官帖称 205/1,500 免费豆已领，免费窗今日 19:00 WIB=20:00 CST 关闭，reveal 12-09。此前已是 LIVE 并已通知，只更新进度，20:00 CST 尚未 ≤2h，不重推。
- antnestwars：08:49 CST 官帖称维护完成、08:45 CST 重新开放，持币免费破茧首次仍免粮、之后每只 3,000 粮。不是新的首次铸造窗，不重推。
- runin-ai：官号仍称 $RMINE Agent ID 门槛 PoW 挖矿已开、每日 20:00 CST。无新的首次开窗，不重推。
- pixel-puffins / quantum-punks / encrypted-finance / chunk-punks / theeyesbtc：本轮增量窗无新的首次 ≤2h 或需重推官帖。quantum-punks 仍为 WL 20:00 CST / 公售 21:00 CST；theeyesbtc 仍为周二 12-08 无精确钟点；encrypted-finance 仍无精确钟点；chunk-punks 仍无钟点。均不重推。
- Canton / Glaze / TokenWorks：本轮独立 HTTP 复核 lastChecked。canton.network 200；glaze.network 仍为待售页；glazecorp.io 429（Vercel Security Checkpoint）；playground.token.works 200。

## skips
- feltpad（@feltpad / feltstarknet.xyz）：当天开号的 Starknet 发币台候选，但官网 HTTPS 握手失败 / HTTP 500，未确认存活，本轮不收录。静号路径亦因 too_many_posts（6>3）未送审。
- Summapad：当天开号、自称 community launchpad，无官网（推文 t.co 落到 X 登录页），不收录。
- Blazura（@BlazuraX / mint.blazura.xyz）：Solana 故事向 NFT，账号 2024 年、3,531 帖，非早期项目，不收录。
- 跟风/转发与无官网互证的 meme 喊单未收录。@0xwhom（Qubit Cats）已售罄，仅保留必盯，不新建卡、不追买。

## notes
- Discord Peek 仍推迟（discordPeekDeferred=true）。本轮无浏览器补 Peek，请父代理在有会话时立刻补 Discord Peek。
- 未重试 DeepSeek 密钥。
- 未把 LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet 关键词或官号 mentions 并进 Elysium / BNB / Robinhood 大搜索。
- 同步：已跑 bash scripts/sync_docs_panel.sh，docs/data.json 为面板瘦身副本（cands=570），与根目录完整 data.json 一并提交。
