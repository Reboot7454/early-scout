# RESULT R2551

- round: 2551
- time: 2026-12-06 13:39:47 CST (Asia/Shanghai)
- mode: pace
- remainingBefore: 428
- remaining: 400
- xReads: 28
- xReadsMain: 25
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufCursor: 38 @satcap_
- ufShard: 2959 @quantriumlab → 38 @satcap_ n=48 wrap=true
- fatCursors: agentPad 129 / bnAgent 206 / elysium 32 / freeMint 274
- mentionsThis: LayerZero, BTC, Starknet
- mentionsRest: 挖矿
- mentionsNext: Tape/电路, GIWA, DogeEVM
- mentionsNextRest: 台子/Meme
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: false
- newThisRound: []
- candidateCount: 5633
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: PENDING

## laneReads
- userFollowWatch shard: ran (2 queries, 48 unique, wrapped at end of 2987-account table)
- must/≤2h: ran (2 batches)
- thinWatch: ran (4 batches; 203 unique after dedup, 9 already in UF/must)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: ran (3: 挖矿/台子/Meme/GO盘; Elysium and 打新 deferred this pace rotation after R2550 ran them)
- mentionsThin LayerZero/BTC/Starknet: ran (as announced last round)
- mentionsRest 挖矿: ran
- fat agentPad/bnAgent/elysium/freeMint: ran (no wrap this round)

## silentAccounts
- ran: true
- seen: 32
- sentToReview: 0
- admitted: 0
- skipped: 32
- deferredHandles: []
- skipReasons: too_many_posts 29, already_in_library 3
- lane: Starknet
- index: 10
- userQuery: Starknet mint
- mentionQuery: has:mentions (Starknet OR Bramble) (mint OR launchpad) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions (queue empty)
- admittedIds: []
- note: silentCap=2，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query=Starknet mint（本轮静号栏按 index=10 轮到 Starknet，属全栏轮换，不是把静号固定在 Elysium，也不是用静号代替薄栏 KW）。队列空，第二枪搜别人帖子里的 @（mentionQuery），不解析空队列。filter 后 sentToReview=0，admitted=0，skipped=32（too_many_posts 29，already_in_library 3）。第一枪 4 帖、第二枪 25 帖，无可收录新官号。未改写历史卡。未用④换③。

## xQuota note
R2551 为重置后第十轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=428；探针 earlyscoutquota 后 427/1000。相对 R2550 收工 452，共享占用约 24。主路径 25 次（UF2+must2+thinWatch4+fat4+thinKW6+coreKW3+mentionsThin3+mentionsRest1）。核心栏跑 挖矿/台子/Meme/GO盘（补上轮推迟的前两项并轮到 GO盘）。mentions 按上轮预告跑 LayerZero/BTC/Starknet + 其余 挖矿。主路径 25 高于 softCap 18，是为保住 ②③ 与四张厚表分片+薄栏全读，不是砍栏。另静号 2 次在 softCap 之外，探针 1 次。收工 remaining=400/1000（扫描期间无额外共享占用）。六条薄栏独立 KW 均已跑（DogeEVM 与 Starknet 0 命中仍计已跑）。UF 在表尾回绕，cursor 现为 38 @satcap_。未砍①，未用④换③。额度够，实际主路径 25 ≥ minSpend 18。

## admits
- none

## skipped (not admitted)
- @Interngoblin — 8 粉 / 37 帖 / 开号约 60 天，资料栏无网站、无 bio；正文是“tag me 帮你发币”机器人，无互证官网
- @BetterPosition_ — 5 天新号、0 粉、无官网，只转述 2023 年 Starknet 历史活动
- @RiverdotInc — 第三方模板刷屏；satUSD 已于 2026-11-28 经 Stargate / LayerZero OFT 跨链，不是极早期
- @AnubisLayer1 — 约 66 天 / 3523 粉，思想文无铸造钟点，不够极早期
- @dqsux41832242 等 — Quantum Layer 领取码刷屏，库内已有 quantum-layer
- @bagholdoor / @vechainrapist 等评论号 — 谈论已在库 StarkLaunchy / STARKPad，无独立产品
- @shhhhh — 上轮已标 not_new（2010 年开号）
- @parano1d_chain — 库内已有 parano1d-noid，自称约 $1M mcap
- @KLCCcoin / @FogueteCash / TacForge — 上轮已拒，本窗无新证据

## schedule updates (no re-notify)
- pixel-puffins: still 2026-12-06 22:45 CST OpenSea free mint, not yet ≤2h (OpenSea collection HTTPS 200, title Pixel Puffins - Collection | OpenSea)
- universalcapy: still 2026-12-06 22:00 CST, not yet ≤2h (site HTTPS 200, title Telegram: View @universalcapy_ok)
- satlings: official post again says blocks are slow / 979000 later than hoped, but the gate still opens Sunday 16:00 UTC = 2026-12-07 00:00 CST, not ≤2h (satlings.xyz HTTPS 200)
- agenx: official post again Today 16:00 UTC = 2026-12-07 00:00 CST, not ≤2h (agenx.app HTTPS 200, title AgenX: your Agent ID is a mint pass)
- theeyesbtc: still Tuesday 2026-12-08, WL closes 2026-12-07, no exact clock
- chunk-punks: still collecting wallets (1415 OpenSea spots, First 300 wallets), no mint clock
- starkpad-fun: official now says the Starknet launchpad is live and working and continues UI/trading-tool work; no new mint clock, no re-notify
- noroshiart: sold out; seals ~24h after 2026-12-05 19:57 UTC ≈ 2026-12-07 03:57 CST, no re-notify
- nylum: still GTD/WL, no mint clock, no re-notify
- quantumsafe: already admitted earlier, no new clock, no re-notify
- belief-nft: WL still open, no mint clock
- qubyt: mainnet undeployed, no clock
- encrypted-finance: still 2026-12-07 token+testnet, no exact clock, no re-notify
- ordvibe: Wave 02 still Dec 15 snapshot, Wave 01 sold out, no re-notify
- souffle-launch / quantumpeg: lastChecked brushed, no new ≤2h clock, no re-notify
- coinop-tape: official again says two cabinets (BIT RAIN / CARRY) are live for free practice, no wallet needed, for the X Layer TapeOut hackathon; not a mint window, no re-notify
- launch-tank: last round's new card still Coming soon, no open clock, no re-notify
- cashmere-mountain: previously notified ≤2h window has ended; cleared from le2hActionable, no re-notify

## other
- Canton / Glaze / TokenWorks lastChecked brushed (canton 7, glaze name/tag 2, tokenworks 1); watch lastChecked stamped. Live site check this apply: canton.network 200 “Canton Network | The Public Blockchain for Finance”; playground.token.works 200 “Playground · TokenWorks”; belikejose.cc 200; bulloncanton.cc 200; loloncanton.xyz 200; glazecorp.io HTTP 429 this round (recorded, no re-notify)
- Discord Peek: no browser used this round; last successful peek was R2525 and is stale; discordPeekDeferred=true, not faked
- DeepSeek not retried this round (known HTTP 401, key suffix e5bb since R2394); local fallback only, no high-cost model
- start_time main=2026-12-05T21:30:00Z; silent=2026-12-04T21:30:00Z
- cleared previous newThisRound: launch-tank
