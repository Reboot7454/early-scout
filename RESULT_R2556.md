# RESULT R2556

- round: 2556
- time: 2026-12-06 16:37 CST (Asia/Shanghai)
- mode: tight
- remainingBefore: 135
- remaining: 110
- xReads: 23
- xReadsMain: 21
- xReadsSilent: 1
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 10
- minSpend: 10
- silentCap: 1
- ufCursor: 307 @hollytallycheck
- ufShard: 259 @tiny_farming → 307 @hollytallycheck n=40 wrap=false lastKept=@mynaonETH nf=8
- fatCursors: agentPad 326 / bnAgent 18 / elysium 188 / freeMint 434
- mentionsThis: Tape/电路, GIWA, DogeEVM
- mentionsRest: [] (挖矿 deferred)
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: 挖矿
- coreKwThis: []
- coreKwDeferred: GO盘, 打新
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- notifyReason: new admit circuit-policy
- newThisRound: ["circuit-policy"]
- le2h: ["qubyt"] (already notified in R2554; not re-notified)
- openedThisRound: []
- candidateCount: 5639
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: a04bb81
- focusBanRespected: true

## laneReads
- userFollowWatch shard: ran (2 queries, 40 unique, 259 @tiny_farming → 307 @hollytallycheck, wrap=false, lastKept=@mynaonETH, nf=8: layertrade / envarai_ / scripdrop / huntfieldrh / ciowworld / gra8dtv / hahastage / rinseddotfun)
- must/≤2h: ran (2 batches, 39 unique including quantum_punks from R2555; nf=0)
- thinWatch: ran (4 batches [52,52,52,49]; 205 unique before dedup, after UF/must dedup; nf=TapeFractal)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: deferred (tight alloc kwCore=0; GO盘 and 打新 still deferred, third consecutive deferral)
- mentionsThin Tape/电路, GIWA, DogeEVM: ran (as announced last round)
- mentionsRest 挖矿: deferred
- fat agentPad/bnAgent/elysium/freeMint: ran (293 @guildagents → 326 @glyphmind n=24 wrap=false; 338 @CrawlersAgent → 18 @HIRELINGSAI n=24 wrap=true; 163 @ShidenProtocol → 188 @ePegsV4 n=24 wrap=false; 410 @Zero_Kitties → 434 @VoxelWorldPixel n=24 wrap=false)

## silentAccounts
- ran: true
- seen: 27
- sentToReview: 0
- admitted: 0
- skipped: 27
- deferredHandles: Counselor_Ayo, sovrentech, RxMannaPK, clanceeinfinity, cypherpunk, FlareNetworks, HugoPhilion, FlareDevHub, Hex_Trust, HOSTPAY_SOL
- skipReasons: too_many_posts 27
- lane: LayerZero
- index: 4
- userQuery: LayerZero OFT
- mentionQuery: has:mentions (LayerZero OR OFT) (mint OR launch OR launchpad) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: false
- admittedIds: []
- note: silentCap=1，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query='LayerZero OFT'（本轮静号栏按 index=4 轮到 LayerZero，属全栏轮换，不是把静号固定在 Elysium，也不是用静号代替薄栏 KW）。不打第二枪，R2555 排队的 deferredHandles 原样结转，留给 silentCap>=2 再解析。filter 后 sentToReview=0，admitted=0，skipped=27（全部 too_many_posts）。本轮静号 filter 自身 deferredHandles 为空。主扫描新收 circuit-policy 不计入 silentAccounts.admitted。未改写历史卡。未用④换③。

## xQuota note
R2556 为重置后第十五轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=135；探针 earlyscoutquota 后 134/1000。相对 R2555 收工 164，共享占用约 29。mode=tight（<200）。主路径 21 次（UF2+must2+thinWatch4+fat4+thinKW6+coreKW0+mentionsThin3+mentionsRest0）。核心栏 tight 配额为 0，GO盘 与 打新 继续轮空（已连续三轮推迟）。mentions 按上轮预告跑完 Tape/电路、GIWA、DogeEVM 三条薄栏；其余 挖矿 推迟。下轮 mentionsNext=LayerZero, BTC, Starknet。主路径 21 高于 softCap 10，是为保住 ①②③、薄栏 Watch 全读与四张厚表分片，以及上轮预告的三条薄栏 mentions，不是砍栏。另静号 1 次在 softCap 之外（silentCap=1，只打第一枪），探针 1 次。收工 remaining=110/1000（扫描期间额外共享占用约 2）。六条薄栏独立 KW 均已跑（DogeEVM、Starknet 0 命中仍计已跑）。UF 259 @tiny_farming 起前进 40 个至 307 @hollytallycheck。未砍①，未用④换③。额度紧但仍高于 minSpend 10。

## admits
- circuit-policy / Circuit Policy（@CircuitPolicy）：X Layer 上用 TapeOut 电路为 Uniswap v4 池编写、发布并可独立核验交易规则的工具。官网 https://circuitpolicy.vercel.app/ 本轮 HTTPS 200，标题 CircuitPolicy — verifiable trading policies for Uniswap v4 pools on X Layer，页内写 Reading live X Layer mainnet、Mainnet transactions are enabled。全文未见回链 x.com / @CircuitPolicy（siteXMutual=false）；官号资料栏网址指向该站。官号 2026-12-05 10:00:57 CST 开号，扫描命中的用户对象为 7 粉 / 5 帖（来自本轮关键词搜索 includes.users，不是另一次探索读）。官帖 https://x.com/CircuitPolicy/status/2129493627101659265 时间为 2026-12-06 16:30:19 CST。新卡 focus=false，已补进 userFollowWatch、tapeWatch 与 tapeOutWatch。不标 Elysium。不是铸造窗，也不按 ≤2h 开盘通知。

## updates (no re-notify)
- qubyt / Qubyt（@qubytfun）：R2554 已通知的首次主网开盘（官帖 2026-12-06 15:06:51 CST）本窗仍在 2 小时窗内（截止 17:06:51 CST），卡片继续标 le2h=true，但不重推。
- pixel-puffins：官方仍为 2026-12-06 22:45 CST OpenSea 免费 mint。本轮 OpenSea HTTPS 200，标题 Pixel Puffins - Collection | OpenSea。此刻尚未 ≤2h。
- satlings：仍为 2026-12-07 00:00 CST 开闸。site HTTPS 200，title Satlings — born inside a satoshi. awakened by rgb. 不是 ≤2h。
- agenx：仍为 2026-12-07 00:00 CST。site HTTPS 200，title AgenX: your Agent ID is a mint pass。不是 ≤2h。
- theeyesbtc：仍为 Tuesday 2026-12-08 铸造，无精确开铸钟点，不是 ≤2h。
- coinop-tape：Season 0 报名仍截止 2026-12-07 00:00 CST，是赛事报名窗不是铸造窗，不重推。
- quantum-punks / tapefomo / qpadsolana / funguysrh / universalcapy / chunk-punks：本窗无新开铸钟点，不重推。
- Canton / Glaze / TokenWorks：已刷 lastChecked；canton.network / playground.token.works / belikejose.cc / bulloncanton.cc / loloncanton.xyz 均为 HTTPS 200（标题与上轮一致）。glazecorp.io 仍 HTTPS 429（Vercel Security Checkpoint）。glaze.network 仍 HTTPS 200 并跳转出售页（标题 Glaze.Network Is For Sale - Stan）。只刷 lastChecked，不按站点易主重推。

## skipped (not admitted)
- @tapeyield：2024-04 开号，91 帖 / 288 粉，本窗发 TapeOut Rig Voucher 出租市场，无独立官网，不是极早期新官号，不收录
- @Uni_Hexa：2026-09 开号，约 5079 粉，站点 https://unihexa.io/en 已是 BRC-20 / Runes 流动性市场，上架系统进入最终测试，已偏 live，不是极早期
- @Unknownbdvt / @DigiGolds999 / @NatishaUttuz / @Trustandi28 等评论/农场号，此前已跳过
- 已在库内：@UndeadORDINALS、@ThePandons、@AmmoraHQ、@Writ_Fi、@zayrotrade；币安人 / Dragon Market Wave 2 / Foxfire / Shift Forever / ANVIL 本窗仅见已通知的 live 或续盯信号，不重推、不另开新卡

## notify
true（真新收录 circuit-policy）。alert 第一行：【早期打新雷达 R2556】。Qubyt 不重推。面板：https://reboot7454.github.io/early-scout/
