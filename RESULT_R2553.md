# RESULT R2553

- round: 2553
- time: 2026-12-06 14:50:13 CST (Asia/Shanghai)
- mode: pace
- remainingBefore: 310
- remaining: 280
- xReads: 28
- xReadsMain: 25
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufCursor: 150 @starx_xlayer
- ufShard: 96 @pearsdotfamily → 150 @starx_xlayer n=48 wrap=false
- fatCursors: agentPad 186 / bnAgent 266 / elysium 89 / freeMint 333
- mentionsThis: LayerZero, BTC, Starknet
- mentionsRest: GO盘
- mentionsNext: Tape/电路, GIWA, DogeEVM
- mentionsNextRest: 打新
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- newThisRound: ["tapefomo"]
- candidateCount: 5635
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: 3268fad

## laneReads
- userFollowWatch shard: ran (2 queries, 48 unique, 96 @pearsdotfamily → 150 @starx_xlayer, wrap=false)
- must/≤2h: ran (2 batches; added @ingothook to must)
- thinWatch: ran (4 batches; 203 unique after dedup, 9 already in UF/must)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: ran (3: 台子/Meme/GO盘/打新; 挖矿 and Elysium deferred this pace rotation after R2552 ran them)
- mentionsThin LayerZero, BTC, Starknet: ran (as announced last round)
- mentionsRest GO盘: ran
- fat agentPad/bnAgent/elysium/freeMint: ran (no wrap this round)

## silentAccounts
- ran: true
- seen: 7
- sentToReview: 0
- admitted: 0
- skipped: 7
- deferredHandles: []
- skipReasons: too_many_posts 7
- lane: 挖矿
- index: 1
- userQuery: GPU mine
- mentionQuery: has:mentions ("GPU mine" OR "NFT miner" OR "PoW mine") -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions (queue empty)
- admittedIds: []
- note: silentCap=2，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query=GPU mine（本轮静号栏按 index=1 轮到 挖矿，属全栏轮换，不是把静号固定在 Elysium，也不是用静号代替薄栏 KW）。队列空，第二枪搜别人帖子里的 @（官方 mentionQuery），不解析空队列。filter 后 sentToReview=0，admitted=0，skipped=7（too_many_posts 7：@yungkaaii @bitcoin2themars @Blonskr @Nitidexx @tidecoin @BitnetMoney @CryptoastMedia）。主扫描新收 tapefomo 不计入 silentAccounts.admitted。未改写历史卡。未用④换③。

## xQuota note
R2553 为重置后第十二轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=310；探针 earlyscoutquota 后 309/1000。相对 R2552 收工 339，共享占用约 29。主路径 25 次（UF2+must2+thinWatch4+fat4+thinKW6+coreKW3+mentionsThin3+mentionsRest1）。核心栏跑 台子/Meme/GO盘/打新（补上轮推迟的前两项并轮到 打新；挖矿 与 Elysium 轮空）。mentions 按上轮预告跑 LayerZero/BTC/Starknet + 其余 GO盘。主路径 25 高于 softCap 18，是为保住 ②③ 与四张厚表分片+薄栏全读，不是砍栏。另静号 2 次在 softCap 之外，探针 1 次。收工 remaining=280/1000（扫描期间额外共享占用约 2）。六条薄栏独立 KW 均已跑（DogeEVM、Starknet 0 命中仍计已跑）。UF 96 @pearsdotfamily 起前进 48 个至 150 @starx_xlayer。未砍①，未用④换③。额度够，实际主路径 25 ≥ minSpend 18。

## admits
- tapefomo / TapeFomo（@TapeFomo）：BNB Chain 上用 $BEM 玩的 FOMO 抢棒游戏，挂靠 TapeOut。官网 https://tapefomo.com/ 本轮 HTTPS 200，标题 TapeFomo，目前是 Coming Soon 口令页，页内未见回链官推（siteXMutual=false），资料栏回链该站。官号 2021-05-06 16:51:11 CST 开号（旧号改做成项目号），本轮 43 粉 / 6 帖。官方帖 https://x.com/TapeFomo/status/2129466959578485240 于 2026-12-06 14:44:21 CST 发出，称第一季 Coming Soon。未见开卖钟点，不是 ≤2h。新卡 focus=false，已补进 tapeWatch、tapeOutWatch 与 userFollowWatch。未标 Elysium。与库内 BEM（@BEMGoGoGo）不是同一张卡。

## skipped (not admitted)
- Quantum Foxes / QSI（quantumsecureinscription.com）— 本窗只有第三方猎人手帖，官网 HTTPS 200 但页内无官推；新卡必须有推特，不收录
- @KLCCcoin / @FogueteCash — 上轮已拒，本窗无新证据
- @ChipWorksRWA / @feeldotcash — 上轮已拒（2024 年开号，Base $CHIPS 宣称 12-08），本窗无新证据
- @dqsux41832242 等 — Quantum Layer 领取码刷屏，库内已有 quantum-layer
- @Unknownbdvt / @Trustandi28 / @DAYFALLGUY96676 等 — Ammora / GIWA Season 2 评论号，不是新项目官号
- @nahid0XX / @Nuramin5689 — TapeOut 评论/喊单号
- @bagholdoor / @vechainrapist / @BagChasingDev — 第三方喊单已在库 Starknet 发射台，不是新官号
- @NexoraTech101 — Google Play 优惠应用，不是加密打新
- @Astrochimpz — 已成型项目，近万帖，不够极早期
- @3dOrdinalClub — 约 2400 粉的已有 Ordinals 社区号，不是新项目官号

## schedule updates (no re-notify)
- pixel-puffins: still 2026-12-06 22:45 CST OpenSea free mint, not yet ≤2h (OpenSea collection HTTPS 200, title Pixel Puffins - Collection | OpenSea)
- universalcapy: still 2026-12-06 22:00 CST, not yet ≤2h (site HTTPS 200, title Telegram: View @universalcapy_ok)
- satlings: official still Sunday 16:00 UTC = 2026-12-07 00:00 CST; this window reconfirmed the draw at block 979,000 then the gate, not ≤2h (satlings.xyz HTTPS 200, title Satlings — born inside a satoshi. awakened by rgb.)
- agenx: official still Today 16:00 UTC = 2026-12-07 00:00 CST, not ≤2h (agenx.app HTTPS 200, title AgenX: your Agent ID is a mint pass)
- theeyesbtc: still Tuesday 2026-12-08, WL closes tomorrow, no exact clock
- chunk-punks: still collecting wallets (1,415 on OpenSea, first 300), no mint clock
- starkpad-fun: already live, no new mint clock, no re-notify
- noroshiart: sold out; seals ~24h after 2026-12-05 19:57 UTC ≈ 2026-12-07 03:57 CST, no re-notify
- nylum: still GTD/WL, no mint clock, no re-notify
- quantumsafe: already admitted earlier, no new clock, no re-notify
- belief-nft: WL still open, no mint clock
- qubyt: official said Starknet mainnet declarations were approved / Live soon, still no open clock, no re-notify
- encrypted-finance: still 2026-12-07 token+testnet, no exact clock, no re-notify
- ordvibe: Wave 02 still Dec 15 snapshot, Wave 01 sold out, no re-notify
- souffle-launch / quantumpeg: lastChecked brushed, no new ≤2h clock, no re-notify
- coinop-tape: Season 0 free tournaments, entries close 2026-12-06 16:00 UTC = 2026-12-07 00:00 CST; this is a tournament window, not a mint, no re-notify
- launch-tank: still Coming soon, no open clock, no re-notify
- ingothook: last-round admit; this window only repeated the live post, no new clock, no re-notify

## other
- Canton / Glaze / TokenWorks lastChecked brushed (canton 7, glaze name/tag 2, tokenworks 1); watch lastChecked stamped. Live site check this apply: canton.network 200 “Canton Network | The Public Blockchain for Finance”; playground.token.works 200 “Playground · TokenWorks”; belikejose.cc 200 “JOSÉ | Be like José. Keep digging.”; bulloncanton.cc 200 “BULL ON CANTON | THE BULLS ARE ONCHAIN.”; loloncanton.xyz 200 “LOL Canton Network”; glazecorp.io HTTP 429 “Vercel Security Checkpoint” this round (recorded, no re-notify)
- Discord Peek: no browser used this round; last successful peek was R2525 and is stale; R2552 peek hit Discord login wall; discordPeekDeferred=true, not faked
- DeepSeek not retried this round (known HTTP 401, key suffix e5bb since R2394); local fallback only, no high-cost model
- start_time main=2026-12-05T21:30:00Z; silent=2026-12-04T21:30:00Z
- previous newThisRound was ["ingothook"] (cleared)
- official TapeFomo post time 2026-12-06 14:44:21 CST (Asia/Shanghai)
