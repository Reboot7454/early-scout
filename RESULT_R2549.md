# RESULT R2549

- round: 2549
- time: 2026-12-06 12:37:21 CST (Asia/Shanghai)
- mode: pace
- remainingBefore: 538
- remaining: 510
- xReads: 24
- xReadsMain: 21
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufCursor: 2907 @Soukagent
- ufShard: 2859 @userpayxyz → 2907 @Soukagent n=48 wrap=false
- fatCursors: agentPad 79 / bnAgent 146 / elysium 419 / freeMint 213
- mentionsThis: (deferred this pace round)
- mentionsRest: (deferred)
- mentionsNext: Tape/电路, GIWA, DogeEVM
- mentionsNextRest: 打新
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: false
- newThisRound: []
- candidateCount: 5632
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: PENDING

## laneReads
- userFollowWatch shard: ran (2 queries, 48 unique)
- must/≤2h: ran (2 batches)
- thinWatch: ran (4 batches; 199 unique after dedup, 13 already in UF/must)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: ran (3: 打新/挖矿/台子/Meme; 挖矿 0 hits, still counted; GO盘 and Elysium deferred this pace rotation)
- mentionsThin Tape/GIWA/DogeEVM: deferred (pace: softCap 18 already filled by UF/must/thinWatch/fat/thinKW/core)
- mentionsRest 打新: deferred
- fat agentPad/bnAgent/elysium/freeMint: ran (agentPad 0 hits, still counted; no wrap this round)

## silentAccounts
- ran: true
- seen: 8
- sentToReview: 0
- admitted: 0
- skipped: 8
- deferredHandles: []
- skipReasons: too_many_posts 7, already_in_library 1
- lane: DogeEVM
- index: 8
- userQuery: DogeEVM
- mentionQuery: has:mentions (DogeEVM OR DogeOS) (mint OR launch) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions (queue empty)
- admittedIds: []
- note: silentCap=2，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query=DogeEVM（本轮静号栏按 index=8 轮到 DogeEVM，属全栏轮换，不是把静号固定在 Elysium，也不是用静号代替薄栏 KW）。队列空，第二枪搜别人帖子里的 @（mentionQuery），不解析空队列。filter 后 sentToReview=0，admitted=0，skipped=8（too_many_posts 7，already_in_library 1=@DogeOS）。第一枪 0 帖。未改写历史卡。未用④换③。

## xQuota note
R2549 为重置后第八轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=538；探针 earlyscoutquota 后 537/1000。相对 R2548 收工 563，共享占用约 25。主路径 21 次（UF2+must2+thinWatch4+fat4+thinKW6+coreKW3）。pace 下为保住 ② 厚表分片与 ③ 薄栏独立 KW，mentions 薄栏/其余延后到下一轮，核心栏 GO盘/Elysium KW 本轮轮空。另静号 2 次在 softCap 之外，探针 1 次。收工 remaining=510/1000（扫描期间另有少量共享占用）。主窗 start_time=2026-12-05T20:30:00Z（约 8h 重叠）；静号窗 2026-12-05T04:34:08Z（约 32h）。六条薄栏独立 KW 均已跑（DogeEVM 与 Starknet、核心栏挖矿、fat agentPad 0 命中仍计已跑）。未砍①，未用④换③。额度够，实际主路径 21 ≥ minSpend 18。

## admits
- none

## skipped (not admitted)
- @KLCCcoin — 官网 klcccoin.netlify.app 与官推互证（HTTPS 200，标题 KL Coin (KLCC) · kita punya coin），但已在 PancakeSwap V2 交易（CA 0xd495B9f53F1196ECc2990d0bc3739ceC5a71C0E6），不是极早期铸造/开盘窗；社区空投称 12-7 截止但非 mint
- @FogueteCash — Solana meme，官宣 2026-12-25，foguetecash.carrd.co 仍无回链官推，继续不收录
- TacForge（提及来自 @whatsfloor18）— tacforge.xyz HTTPS 200，标题 TacForge: fair launches on Tacit，$FORGE coming soon、工厂未部署；但页内无官推，禁止把 12 年个人号张冠李戴当官推
- @ChipWorksRWA — getchipped.xyz 声称 12-8 在 Base 上线，账号已约 1032 天、800 粉，不是极早期
- @KRYVEXsol — 116 天、477 粉、1160 帖，不是极早期
- @Robinpumpxyz — 156 天、2294 帖，静号路径 too_many_posts
- Quantum Layer claim spam（@dqsux41832242 等）— 库内已有 quantum-layer / @Quantum_insc
- @Nuramin5689 等评论号 — 无独立产品或官网

## schedule updates (no re-notify)
- pixel-puffins: still 2026-12-06 22:45 CST OpenSea free mint, not yet ≤2h (OpenSea collection HTTPS 200)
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
- qubyt: official still talks Q1 mainnet / gas-on-us after launch, mainnet undeployed, no clock
- encrypted-finance: still 2026-12-07 token+testnet, no exact clock, no re-notify
- ordvibe: Wave 02 still Dec 15 snapshot, Wave 01 sold out, no re-notify
- souffle-launch / quantumpeg: lastChecked brushed, no new ≤2h clock, no re-notify

## other
- Canton / Glaze / TokenWorks lastChecked brushed (canton 7, glaze name/tag 2 including wsmco + madeinmines, tokenworks 1); watch lastChecked stamped. Live site check this apply: canton.network 200 “Canton Network | The Public Blockchain for Finance”; playground.token.works 200 “Playground · TokenWorks”; belikejose.cc 200; bulloncanton.cc 200; loloncanton.xyz 200; glazecorp.io HTTP 429 this round (recorded, no re-notify)
- Discord Peek: no browser used this round; last successful peek was R2525 and is stale; discordPeekDeferred=true, not faked
- DeepSeek not retried this round (known HTTP 401, key suffix e5bb since R2394); local fallback only, no high-cost model
- start_time main=2026-12-05T20:30:00Z; silent=2026-12-05T04:34:08Z
- cleared previous newThisRound: coinop-tape, pandabuck
