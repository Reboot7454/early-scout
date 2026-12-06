# RESULT R2557

- round: 2557
- time: 2026-12-06 17:09 CST (Asia/Shanghai)
- mode: tight
- remainingBefore: 84
- remaining: 59
- xReads: 23
- xReadsMain: 21
- xReadsSilent: 1
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 10
- minSpend: 10
- silentCap: 1
- ufCursor: 364 @SmileQuokkaNFT
- ufShard: 307 @hollytallycheck → 364 @SmileQuokkaNFT n=40 wrap=false lastKept=@hoodlegendsfun nf=17
- fatCursors: agentPad 368 / bnAgent 81 / elysium 213 / freeMint 458
- mentionsThis: LayerZero, BTC, Starknet
- mentionsRest: [] (挖矿 deferred)
- mentionsNext: Tape/电路, GIWA, DogeEVM
- mentionsNextRest: 挖矿
- coreKwThis: []
- coreKwDeferred: GO盘, 打新
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: false
- notifyReason: no new admit; no fresh ≤2h window
- newThisRound: []
- le2h: [] (qubyt 2h window closed at 17:06:51 CST; already notified in R2554, not re-notified)
- openedThisRound: []
- candidateCount: 5639
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: a77fbbc
- focusBanRespected: true

## laneReads
- userFollowWatch shard: ran (2 queries, 40 unique, 307 @hollytallycheck → 364 @SmileQuokkaNFT, wrap=false, lastKept=@hoodlegendsfun, nf=17)
- must/≤2h: ran (2 batches, 40 unique including CircuitPolicy from R2556; nf=0)
- thinWatch: ran (4 batches [52,52,52,49]; 205 unique before dedup, after UF/must dedup)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: deferred (tight alloc kwCore=0; GO盘 and 打新 still deferred, fourth consecutive deferral)
- mentionsThin LayerZero, BTC, Starknet: ran (as announced last round)
- mentionsRest 挖矿: deferred
- fat agentPad/bnAgent/elysium/freeMint: ran (326 @glyphmind → 368 @polyformcash n=24 wrap=false; 18 @HIRELINGSAI → 81 @CrestOnBNB n=24 wrap=false; 188 @ePegsV4 → 213 @Elytypess n=24 wrap=false; 434 @VoxelWorldPixel → 458 @AugentFun n=24 wrap=false)

## silentAccounts
- ran: true
- seen: 39
- sentToReview: 0
- admitted: 0
- skipped: 39
- deferredHandles: Counselor_Ayo, sovrentech, RxMannaPK, clanceeinfinity, cypherpunk, FlareNetworks, HugoPhilion, FlareDevHub, Hex_Trust, HOSTPAY_SOL
- skipReasons: too_many_posts 18, already_in_library 11, profile_unresolved 10
- lane: Elysium
- index: 5
- userQuery: Elysium mint
- mentionQuery: has:mentions (Elysium OR Enter_Elysium) (mint OR launch) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: false
- admittedIds: []
- note: silentCap=1，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query='Elysium mint'（本轮静号栏按 index=5 轮到 Elysium，属全栏轮换，不是把静号固定在 Elysium，也不是用静号代替薄栏 KW）。不打第二枪，R2555/R2556 排队的 deferredHandles 原样结转，留给 silentCap>=2 再解析。filter 后 sentToReview=0，admitted=0，skipped=39（too_many_posts 18、already_in_library 11、profile_unresolved 10）。profile_unresolved 即结转的 10 个 deferredHandles。未改写历史卡。未用④换③。

## xQuota note
R2557 为重置后第十六轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=84；探针 earlyscoutquota 后 83/1000。相对 R2556 收工 110，共享占用约 26。mode=tight（<200）。主路径 21 次（UF2+must2+thinWatch4+fat4+thinKW6+coreKW0+mentionsThin3+mentionsRest0）。核心栏 tight 配额为 0，GO盘 与 打新 继续轮空（已连续四轮推迟）。mentions 按上轮预告跑完 LayerZero、BTC、Starknet 三条薄栏；其余 挖矿 推迟。下轮 mentionsNext=Tape/电路, GIWA, DogeEVM。主路径 21 高于 softCap 10，是为保住 ①②③、薄栏 Watch 全读与四张厚表分片，以及上轮预告的三条薄栏 mentions，不是砍栏。另静号 1 次在 softCap 之外（silentCap=1，只打第一枪），探针 1 次。收工 remaining=59/1000（扫描期间额外共享占用约 2）。六条薄栏独立 KW 均已跑（DogeEVM、Starknet 0 命中仍计已跑）。UF 307 @hollytallycheck 起前进 40 个至 364 @SmileQuokkaNFT（lastKept @hoodlegendsfun，nf=17）。未砍①，未用④换③。额度紧但仍高于 minSpend 10。

## admits
none

## updates (no re-notify)
- qubyt / Qubyt（@qubytfun）：R2554 已通知的首次主网开盘（官帖 2026-12-06 15:06:51 CST）2 小时窗已于 17:06:51 CST 结束。本轮取消 le2h，不重推。官号本窗更新了开盘首小时数据（18 个代币、约 8 万美元成交、已开始回购销毁），不是新的独立开盘钟点。site HTTPS 200，title Qubyt — quantum launches on Starknet。
- pixel-puffins：官方仍为 2026-12-06 22:45 CST OpenSea 免费 mint。官号本窗再提示约 7 小时后开铸。本轮 OpenSea HTTPS 200，标题 Pixel Puffins - Collection | OpenSea。此刻尚未 ≤2h。
- satlings：仍为 2026-12-07 00:00 CST 开闸。本窗再确认最终批次今日 15:00 UTC 落地，公开铸仍对所有人开放。site HTTPS 200，title Satlings — born inside a satoshi. awakened by rgb. 不是 ≤2h。
- agenx：仍为 2026-12-07 00:00 CST。site HTTPS 200，title AgenX: your Agent ID is a mint pass。不是 ≤2h。
- theeyesbtc：仍为 Tuesday 2026-12-08 铸造，白名单申请称明天截止，无精确开铸钟点，不是 ≤2h。
- universalcapy：官号本窗确认 Round 3 mint has closed，无新开盘钟点，不重推。
- coinop-tape：Season 0 报名仍截止 2026-12-07 00:00 CST，是赛事报名窗不是铸造窗，不重推。
- circuit-policy / quantum-punks / tapefomo / qpadsolana / funguysrh / chunk-punks / starkpad-fun：本窗无新开铸钟点，不重推。
- Canton / Glaze / TokenWorks：已刷 lastChecked；canton.network / playground.token.works / belikejose.cc / bulloncanton.cc / loloncanton.xyz 均为 HTTPS 200（标题与上轮一致）。glazecorp.io 仍 HTTPS 429（Vercel Security Checkpoint）。glaze.network 仍 HTTPS 200 并跳转出售页（标题 Glaze.Network Is For Sale - Stan）。只刷 lastChecked，不按站点易主重推。

## skipped (not admitted)
- @Unknownbdvt / @NatishaUttuz / @Trustandi28 等评论/农场号，此前已跳过
- @Imel2jf、@bagholdoor、@Flowersfx0 等非项目官号
- Gamatiles：第三方 @stryxcrypto 描述「GIWA 上的 meme launchpad」，帖内无官号、无 mentions，无法按必须有推特的规则收录（JAKDU 已在库，不能把这条第三方文案当成新官号）
- Quantum Layer / @Quantum_insc 已在库，本窗多为领取码刷帖，不另开新卡、不重推
- 已在库内：@AmmoraHQ、@Writ_Fi、@JakduPump、@CircuitPolicy、@qubytfun、@STARKPad_STRK、@StarkLaunchy、@HOKORI_QUANTUM、@MontraXYZ、@elysianevm、@UndeadORDINALS、@quantum_punks 等，本窗仅见已通知的 live 或续盯信号，不重推、不另开新卡

## notify
false（无真新收录，也无新的 ≤2h 开盘窗）。Qubyt 不重推。不要向用户转发本轮。面板已同步：https://reboot7454.github.io/early-scout/
