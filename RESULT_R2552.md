# RESULT R2552

- round: 2552
- time: 2026-12-06 14:14:26 CST (Asia/Shanghai)
- mode: pace
- remainingBefore: 371
- remaining: 339
- xReads: 28
- xReadsMain: 25
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufCursor: 96 @pearsdotfamily
- ufShard: 38 @satcap_ → 96 @pearsdotfamily n=48 wrap=false
- fatCursors: agentPad 155 / bnAgent 238 / elysium 58 / freeMint 302
- mentionsThis: Tape/电路, GIWA, DogeEVM
- mentionsRest: 台子/Meme
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: GO盘
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- newThisRound: ["ingothook"]
- candidateCount: 5634
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: 83ce3c2

## laneReads
- userFollowWatch shard: ran (2 queries, 48 unique, 38 @satcap_ → 96 @pearsdotfamily, wrap=false)
- must/≤2h: ran (2 batches)
- thinWatch: ran (4 batches; 202 unique after dedup, 10 already in UF/must)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: ran (3: 打新/Elysium/挖矿; 台子/Meme and GO盘 deferred this pace rotation after R2551 ran them)
- mentionsThin Tape/电路, GIWA, DogeEVM: ran (as announced last round)
- mentionsRest 台子/Meme: ran
- fat agentPad/bnAgent/elysium/freeMint: ran (no wrap this round)

## silentAccounts
- ran: true
- seen: 27
- sentToReview: 0
- admitted: 0
- skipped: 27
- deferredHandles: []
- skipReasons: too_many_posts 22, already_in_library 4, not_new 1
- lane: 打新
- index: 0
- userQuery: fair mint
- mentionQuery: has:mentions has:links ("fair mint" OR "free mint" OR whitelist OR beetleai.fun OR beetleai) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions (queue empty)
- admittedIds: []
- note: silentCap=2，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query=fair mint（本轮静号栏按 index=0 轮到 打新，属全栏轮换，不是把静号固定在 Elysium，也不是用静号代替薄栏 KW）。队列空，第二枪搜别人帖子里的 @（官方 mentionQuery），不解析空队列。filter 后 sentToReview=0，admitted=0，skipped=27（too_many_posts 22，already_in_library 4，not_new 1）。主扫描新收 ingothook 不计入 silentAccounts.admitted。未改写历史卡。未用④换③。

## xQuota note
R2552 为重置后第十一轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=371；探针 earlyscoutquota 后 370/1000。相对 R2551 收工 400，共享占用约 29。主路径 25 次（UF2+must2+thinWatch4+fat4+thinKW6+coreKW3+mentionsThin3+mentionsRest1）。核心栏跑 打新/Elysium/挖矿（补上轮推迟的前两项并轮到 挖矿；台子/Meme 与 GO盘 轮空）。mentions 按上轮预告跑 Tape/电路/GIWA/DogeEVM + 其余 台子/Meme。主路径 25 高于 softCap 18，是为保住 ②③ 与四张厚表分片+薄栏全读，不是砍栏。另静号 2 次在 softCap 之外，探针 1 次。收工 remaining=339/1000（扫描期间额外共享占用约 4）。六条薄栏独立 KW 均已跑（DogeEVM、Starknet、挖矿核心栏 0 命中仍计已跑）。UF 38 @satcap_ 起前进 48 个至 96 @pearsdotfamily。未砍①，未用④换③。额度够，实际主路径 25 ≥ minSpend 18。

## admits
- ingothook / Ingot（@ingothook）：Elysium 上自称 Uniswap v4 hook 发币台。官网 https://ingothook.com/ 本轮 HTTPS 200，标题 Ingot - Hooked launches, forged on Elysium，页内回链官推（siteXMutual=true）。官号 2026-11-30 02:28:44 CST 开号，本轮 28 粉 / 2 帖。官方帖 https://x.com/ingothook/status/2129458003254407563 于 2026-12-06 14:08:46 CST 发出。官网横幅写 $INGOT launches on Montra. Until it is live there is no INGOT token, anywhere；官帖却称 $INGOT is live / launchpad is live 并给出 CA 0xbc953ee582aaa8b56bb40376e7b08a16d8e91409，该地址未独立核实（caUnverified=true），不以代币已开盘处理。新卡 focus=false，已补进 elysiumWatch 与 userFollowWatch。不是 ≤2h。与库内 hooked-fun（@hookedotfun）不是同一项目。

## skipped (not admitted)
- @KLCCcoin / @FogueteCash / TacForge — 上轮已拒，本窗无新证据
- @RiverdotInc — 仅第三方模板刷屏提及，不是极早期新官号
- @dqsux41832242 等 — Quantum Layer 领取码刷屏，库内已有 quantum-layer
- @bitcoin2themars — 2022 年开号、约 1.8 万粉，TapeOut 社区人物，不是新项目官号
- @ChipWorksRWA / @feeldotcash — 2024 年开号，Base $CHIPS 宣称 12-08 与已成型平台联发，不够极早期
- @Nuvex_network — 仅第三方喊单，本窗未见官号本人帖
- @Elyon_Chain — 约 2.3 万粉的已有链/台，本窗只出现在已在库 PandaBuck 评论里
- @ivforge_dev — 0 天新号、0 粉，Solana 发射台存活率统计，不是可打新产品
- @taaybmemonw8 — 3 天新号、0 粉、无官网，向已在库 LatchedPad 提问的评论号
- 1024hash / Yoraku 评论号 — 项目已在库，不另建卡

## schedule updates (no re-notify)
- pixel-puffins: still 2026-12-06 22:45 CST OpenSea free mint, not yet ≤2h (OpenSea collection HTTPS 200, title Pixel Puffins - Collection | OpenSea)
- universalcapy: still 2026-12-06 22:00 CST, not yet ≤2h (site HTTPS 200, title Telegram: View @universalcapy_ok)
- satlings: official still Sunday 16:00 UTC = 2026-12-07 00:00 CST, not ≤2h (satlings.xyz HTTPS 200)
- agenx: official still Today 16:00 UTC = 2026-12-07 00:00 CST, not ≤2h (agenx.app HTTPS 200, title AgenX: your Agent ID is a mint pass)
- theeyesbtc: still Tuesday 2026-12-08, WL closes 2026-12-07, no exact clock
- chunk-punks: still collecting wallets, no mint clock
- starkpad-fun: already live, no new mint clock, no re-notify
- noroshiart: sold out; seals ~24h after 2026-12-05 19:57 UTC ≈ 2026-12-07 03:57 CST, no re-notify
- nylum: still GTD/WL, no mint clock, no re-notify
- quantumsafe: already admitted earlier, no new clock, no re-notify
- belief-nft: WL still open, no mint clock
- qubyt: mainnet undeployed, no clock
- encrypted-finance: still 2026-12-07 token+testnet, no exact clock, no re-notify
- ordvibe: Wave 02 still Dec 15 snapshot, Wave 01 sold out, no re-notify
- souffle-launch / quantumpeg: lastChecked brushed, no new ≤2h clock, no re-notify
- coinop-tape: cabinets live for practice, not a mint window, no re-notify
- launch-tank: still Coming soon, no open clock, no re-notify

## other
- Canton / Glaze / TokenWorks lastChecked brushed (canton 7, glaze name/tag 2, tokenworks 1); watch lastChecked stamped. Live site check this apply: canton.network 200 “Canton Network | The Public Blockchain for Finance”; playground.token.works 200 “Playground · TokenWorks”; belikejose.cc 200; bulloncanton.cc 200; loloncanton.xyz 200; glazecorp.io HTTP 429 this round (recorded, no re-notify)
- Discord Peek: no browser used this round; last successful peek was R2525 and is stale; discordPeekDeferred=true, not faked
- DeepSeek not retried this round (known HTTP 401, key suffix e5bb since R2394); local fallback only, no high-cost model
- start_time main=2026-12-05T21:30:00Z; silent=2026-12-04T21:30:00Z
- previous newThisRound was empty (R2551 had no admits)
- official Ingot post time 2026-12-06 14:08:46 CST (Asia/Shanghai)
