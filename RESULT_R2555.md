# RESULT R2555

- round: 2555
- time: 2026-12-06 16:05 CST (Asia/Shanghai)
- mode: tight
- remainingBefore: 191
- remaining: 164
- xReads: 23
- xReadsMain: 21
- xReadsSilent: 1
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 10
- minSpend: 10
- silentCap: 1
- ufCursor: 259 @tiny_farming
- ufShard: 212 @ExtinctInc → 259 @tiny_farming n=40 wrap=false
- fatCursors: agentPad 293 / bnAgent 338 / elysium 163 / freeMint 410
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
- notify: true
- notifyReason: new admit quantum-punks
- newThisRound: ["quantum-punks"]
- le2h: ["qubyt"] (already notified in R2554; not re-notified)
- openedThisRound: []
- candidateCount: 5638
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: 9d321d4
- focusBanRespected: true

## laneReads
- userFollowWatch shard: ran (2 queries, 40 unique, 212 @ExtinctInc → 259 @tiny_farming, wrap=false)
- must/≤2h: ran (2 batches, 20+18; included qpadsolana / Funguysrh from R2554 and qubyt)
- thinWatch: ran (4 batches [51,51,51,46]; 199 unique after UF/must dedup)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: deferred (tight alloc kwCore=0; GO盘 and 打新 still deferred, second consecutive deferral)
- mentionsThin LayerZero, BTC, Starknet: ran (as announced last round)
- mentionsRest 挖矿: deferred
- fat agentPad/bnAgent/elysium/freeMint: ran (231→293 / 290→338 / 115→163 / 359→410, n=24 each, no wrap; agentPad 0 hits, elysium 0 hits, still counted)

## silentAccounts
- ran: true
- seen: 43
- sentToReview: 0
- admitted: 0
- skipped: 43
- deferredHandles: Counselor_Ayo, sovrentech, RxMannaPK, clanceeinfinity, cypherpunk, FlareNetworks, HugoPhilion, FlareDevHub, Hex_Trust, HOSTPAY_SOL
- skipReasons: too_many_posts 24, already_in_library 7, profile_unresolved 10, deferred_overflow 2
- lane: GO盘
- index: 3
- userQuery: GO launch
- mentionQuery: has:mentions ("GO launch" OR "AR launch") -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: false
- admittedIds: []
- note: silentCap=1，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query='GO launch'（本轮静号栏按 index=3 轮到 GO盘，属全栏轮换，不是把静号固定在 Elysium，也不是用静号代替薄栏 KW）。不打第二枪。filter 把 includes.users 与帖内 @ 作为输入后 sentToReview=0，admitted=0，skipped=43（too_many_posts 24 / already_in_library 7 / profile_unresolved 10 / deferred_overflow 2）。主扫描新收 quantum-punks 不计入 silentAccounts.admitted。未改写历史卡。未用④换③。

## xQuota note
R2555 为重置后第十四轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=191；探针 earlyscoutquota 后 190/1000。相对 R2554 收工 219，共享占用约 28。mode=tight（<200）。主路径 21 次（UF2+must2+thinWatch4+fat4+thinKW6+coreKW0+mentionsThin3+mentionsRest0）。核心栏 tight 配额为 0，GO盘 与 打新 继续轮空（已连续两轮推迟）。mentions 按上轮预告跑完 LayerZero、BTC、Starknet 三条薄栏；其余 挖矿 推迟。主路径 21 高于 softCap 10，是为保住 ①②③、薄栏 Watch 全读与四张厚表分片，以及上轮预告的三条薄栏 mentions，不是砍栏。另静号 1 次在 softCap 之外（silentCap=1，只打第一枪），探针 1 次。收工 remaining=164/1000（扫描期间额外共享占用约 4）。六条薄栏独立 KW 均已跑（DogeEVM、Starknet 0 命中仍计已跑）。UF 212 @ExtinctInc 起前进 40 个至 259 @tiny_farming。未砍①，未用④换③。额度紧但仍高于 minSpend 10。

## admits
- quantum-punks / Quantum Punks（@quantum_punks）：Bitcoin L1 上 10,000 份抗量子像素朋克 Ordinals。官网 https://quantumpunks.fun/ 本轮 HTTPS 200，标题 Quantum Punks · Bitcoin Ordinals，页内回链 @quantum_punks 与官帖（siteXMutual=true）。白名单申请已开（跟官推、转评置顶帖、交 Taproot 地址）；官网页写 Mint date is TBA、Launchpad 为 Demo mode，页面计数 0 / 10,000。官帖 https://x.com/quantum_punks/status/2129438323827790301 时间按雪花戳为 2026-12-06 12:50:34 CST。本轮未再读官号档案（禁探索读），粉数与开号时间未知。新卡 focus=false，已补进 userFollowWatch 与 btcCrc20Watch。不是 ≤2h 铸造窗。

## updates (no re-notify)
- qubyt / Qubyt（@qubytfun）：R2554 已通知的首次主网开盘（官帖 2026-12-06 15:06:51 CST）本窗仍在 2 小时窗内，卡片继续标 le2h=true，但不重推。
- pixel-puffins：官方仍为 2026-12-06 22:45 CST OpenSea 免费 mint。15:40 CST 官帖称 Final checker is live、还有 7 小时。本轮 OpenSea HTTPS 200，标题 Pixel Puffins - Collection | OpenSea。此刻尚未 ≤2h。
- satlings：仍为 2026-12-07 00:00 CST 开闸。site HTTPS 200，title Satlings — born inside a satoshi. awakened by rgb. 不是 ≤2h。
- agenx：仍为 2026-12-07 00:00 CST。site HTTPS 200，title AgenX: your Agent ID is a mint pass。不是 ≤2h。
- theeyesbtc：仍为 Tuesday 2026-12-08 铸造；白名单申请称明天关闭。无精确开铸钟点，不是 ≤2h。
- coinop-tape：Season 0 报名仍截止 2026-12-07 00:00 CST，是赛事报名窗不是铸造窗，不重推。
- tapefomo / qpadsolana / funguysrh：本窗无新开铸钟点，不重推。
- Canton / Glaze / TokenWorks：已刷 lastChecked；playground.token.works HTTPS 200，标题 Playground · TokenWorks。belikejose.cc / bulloncanton.cc / loloncanton.xyz 均为 200。

## skipped (not admitted)
- @shhhhh 长帖用语与 Quantum Punks 一致，不另收一张卡
- @TryArcStocks / ArcStocks：自称已上约 29 只股票、约 2800 粉，已偏 live，不是极早期；与库内 @TryArcadium / Arcadium 不是同一条要新收的线
- @zeroetch：仅一条评论，无独立站点
- Gamatiles：即库内已有 GAMA_GIWA
- @Unknownbdvt / @DigiGolds999 / @Nuramin5689 / @flarememecoins / @bagholdoor / @vechainrapist / @NatishaUttuz 等评论/农场号，或此前已跳过
- quantum-layer.trade 农场流量；库内已有 live 的 Quantum Layer（@Quantum_insc），不是新项目
- STARKPad：已 live、已在库内
- universalcapy：Round 3 已关闭，无新开盘窗

## notify
true（真新收录 quantum-punks）。alert 第一行：【早期打新雷达 R2555】。Qubyt 不重推。面板：https://reboot7454.github.io/early-scout/
