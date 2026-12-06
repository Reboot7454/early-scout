# RESULT R2550

- round: 2550
- time: 2026-12-06 13:09:25 CST (Asia/Shanghai)
- mode: pace
- remainingBefore: 484
- remaining: 452
- xReads: 28
- xReadsMain: 25
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufCursor: 2959 @quantriumlab
- ufShard: 2907 @Soukagent → 2959 @quantriumlab n=48 wrap=false
- fatCursors: agentPad 105 / bnAgent 179 / elysium 7 / freeMint 244
- mentionsThis: Tape/电路, GIWA, DogeEVM
- mentionsRest: 打新
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: 挖矿
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- newThisRound: [launch-tank]
- candidateCount: 5633
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: PENDING

## laneReads
- userFollowWatch shard: ran (2 queries, 48 unique)
- must/≤2h: ran (2 batches)
- thinWatch: ran (4 batches; 201 unique after dedup, 11 already in UF/must)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: ran (3: GO盘/Elysium/打新; 挖矿 and 台子/Meme deferred this pace rotation after R2549 ran them)
- mentionsThin Tape/GIWA/DogeEVM: ran (caught up from R2549 deferral)
- mentionsRest 打新: ran
- fat agentPad/bnAgent/elysium/freeMint: ran (elysium wrapped this round, nextStart=7)

## silentAccounts
- ran: true
- seen: 45
- sentToReview: 0
- admitted: 0
- skipped: 45
- deferredHandles: []
- skipReasons: too_many_posts 33, already_in_library 10, not_new 1, no_product_signal 1
- lane: BTC
- index: 9
- userQuery: Ordinals mint
- mentionQuery: has:mentions (Ordinals OR CRC20 OR ShieldedNaka) (mint OR launch) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions (queue empty)
- admittedIds: []
- note: silentCap=2，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query=Ordinals mint（本轮静号栏按 index=9 轮到 BTC，属全栏轮换，不是把静号固定在 Elysium，也不是用静号代替薄栏 KW）。队列空，第二枪搜别人帖子里的 @（mentionQuery），不解析空队列。filter 后 sentToReview=0，admitted=0，skipped=45（too_many_posts 33，already_in_library 10，not_new 1=@shhhhh，no_product_signal 1）。第一枪与第二枪均有命中但无可收录新官号。未改写历史卡。未用④换③。

## xQuota note
R2550 为重置后第九轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=484；探针 earlyscoutquota 后 483/1000。相对 R2549 收工 510，共享占用约 26。主路径 25 次（UF2+must2+thinWatch4+fat4+thinKW6+coreKW3+mentionsThin3+mentionsRest1）。为补跑上轮推迟的 mentions，并轮换核心栏 GO盘/Elysium/打新，主路径 25 高于 softCap 18；这是补漏而不是砍栏。另静号 2 次在 softCap 之外，探针 1 次。收工 remaining=452/1000（扫描期间另有少量共享占用）。六条薄栏独立 KW 均已跑（DogeEVM 与 Starknet 0 命中仍计已跑）。未砍①，未用④换③。额度够，实际主路径 25 ≥ minSpend 18。

## admits
- launch-tank / LaunchTank / @LaunchTankio — 2026-12-04 13:55:08 CST 开号，本轮 4 粉 / 17 帖。官网 https://launchtank.io/ HTTPS 200，标题 LaunchTank · Fund real products. Coming soon.，页内回链 https://x.com/LaunchTankio，与资料栏互证。自称 Solana 产品背书发射台：上线前审核、债券曲线交易手续费分给建设者、打满毕业到 Meteora 并永久锁 LP；无团队预留，创建时撤销 mint/freeze。仍为 Coming soon，无开台钟点，不是 ≤2h。已进 userFollowWatch。focus=false。官帖 https://x.com/LaunchTankio/status/2129431308866904174（2026-12-06 12:22:41 CST）。

## skipped (not admitted)
- @KLCCcoin — 上轮已拒：已在 PancakeSwap V2 交易，不是极早期窗
- @FogueteCash — 上轮已拒：官宣 2026-12-25，carrd 仍无回链官推
- TacForge（提及来自 @whatsfloor18）— 上轮已拒：页内无官推，禁止张冠李戴
- @Decn_88 — 评论号，谈论已在库 Overdrive Agents，无独立产品
- @Nuramin5689 等评论号 — 无独立产品或官网
- @yorakustudios / @GobzPunk / @plumbers_wtf 申请刷屏 — 库内已有对应卡
- Quantum Layer claim spam（@dqsux41832242 等）— 库内已有 quantum-layer / @Quantum_insc
- @shhhhh — 静号路径 not_new（2010 年开号）
- @Uni_Hexa — 静号路径 too_many_posts

## schedule updates (no re-notify)
- pixel-puffins: still 2026-12-06 22:45 CST OpenSea free mint, not yet ≤2h (OpenSea collection HTTPS 200, title Pixel Puffins - Collection | OpenSea)
- universalcapy: still 2026-12-06 22:00 CST, not yet ≤2h (site HTTPS 200, title Telegram: View @universalcapy_ok)
- satlings: official post again says blocks are slow / 979000 later than hoped, but the gate still opens Sunday 16:00 UTC = 2026-12-07 00:00 CST on @thesatsea, not ≤2h (satlings.xyz HTTPS 200)
- agenx: official post again Today 16:00 UTC = 2026-12-07 00:00 CST, not ≤2h (agenx.app HTTPS 200, title AgenX: your Agent ID is a mint pass)
- theeyesbtc: still Tuesday 2026-12-08, WL closes 2026-12-07, no exact clock
- chunk-punks: still collecting wallets (1415 OpenSea spots, First 300 wallets), no mint clock
- noroshiart: sold out; seals ~24h after 2026-12-05 19:57 UTC ≈ 2026-12-07 03:57 CST, no re-notify
- starkpad-fun: still pointing at a 2026-12-07 pad publish / CA already discussed, no new exact clock, no re-notify
- nylum: still GTD/WL, no mint clock, no re-notify
- quantumsafe: already admitted earlier, no new clock, no re-notify
- belief-nft: WL still open, no mint clock
- qubyt: official still talks Q1 mainnet, mainnet undeployed, no clock
- encrypted-finance: still 2026-12-07 token+testnet, no exact clock, no re-notify
- ordvibe: Wave 02 still Dec 15 snapshot, Wave 01 sold out, no re-notify
- souffle-launch / quantumpeg: lastChecked brushed, no new ≤2h clock, no re-notify
- coinop-tape: official now says two cabinets (BIT RAIN / CARRY) are live for free practice, no wallet needed, for the X Layer TapeOut hackathon; not a mint window, no re-notify

## other
- Canton / Glaze / TokenWorks lastChecked brushed (canton 7, glaze name/tag 2 including wsmco + madeinmines, tokenworks 1); watch lastChecked stamped. Live site check this apply: canton.network 200 “Canton Network | The Public Blockchain for Finance”; playground.token.works 200 “Playground · TokenWorks”; belikejose.cc 200; bulloncanton.cc 200; loloncanton.xyz 200; glazecorp.io HTTP 429 this round (recorded, no re-notify)
- Discord Peek: no browser used this round; last successful peek was R2525 and is stale; discordPeekDeferred=true, not faked
- DeepSeek not retried this round (known HTTP 401, key suffix e5bb since R2394); local fallback only, no high-cost model
- start_time main=2026-12-05T21:00:00Z; silent=2026-12-04T21:00:00Z
- cleared previous newThisRound: none (R2549 already empty)

