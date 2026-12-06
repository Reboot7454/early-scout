# RESULT R2547

- round: 2547
- time: 2026-12-06 11:25:29 CST (Asia/Shanghai)
- mode: ample
- remainingBefore: 667
- remaining: 633
- xReads: 31
- xReadsMain: 28
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufCursor: 2808 @dezzarire
- ufShard: 2756 @zeroportlaunch → 2808 @dezzarire n=50 wrap=false
- fatCursors: agentPad 21 / bnAgent 61 / elysium 364 / freeMint 100
- mentionsThis: Tape/电路, GIWA, DogeEVM
- mentionsRest: 挖矿
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: 台子/Meme
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- newThisRound: ["souffle-launch", "quantumpeg"]
- candidateCount: 5630
- pushSha: 30c2da8

## laneReads
- userFollowWatch shard: ran (2 queries, 50 unique)
- must/≤2h: ran (2 batches)
- thinWatch: ran (5 batches; thinWatch5 0 hits, still counted)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: ran (5; 挖矿 0 hits, still counted)
- mentionsThin Tape/电路, GIWA, DogeEVM: ran
- mentionsRest 挖矿: ran (0 hits, still counted)
- fat agentPad/bnAgent/elysium/freeMint: ran (agentPad shard reached end of list and wrapped, nextStart=21 @bibiainft; bnAgent 0 hits and elysium 0 hits, still counted)

## silentAccounts
- ran: true
- seen: 40
- sentToReview: 0
- admitted: 0
- skipped: 40
- deferredHandles: ["xiaozhanyangx", "rana_eth47a", "Riyad_X1", "Zexo_hype", "xing8047", "xlayer"]
- skipReasons: too_many_posts 30, already_in_library 4, profile_unresolved 6
- lane: Tape/电路
- index: 6
- userQuery: TapeOut
- mentionQuery: has:mentions (TapeOut OR TapeAI OR bitcointapes) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions (queue empty)
- admittedIds: []
- note: silentCap=2，在 softCap 之外。scripts/silent_accounts.py plan 因 meta.round 仍为 2546 显示 index=5 Elysium，已按任务覆盖为 index=6 Tape/电路（2547%11=6，连续轮换，未停在 Elysium）。search_users 不可用，第一枪回退 search_posts_all query=TapeOut（这不是薄栏 KW，六条薄栏 KW 已先跑完）；队列为空，第二枪打 mentions。filter 后 sentToReview=0。@Blonskr 已在 tapeWatch，从 deferred 改为 already_in_library；其余 6 个提及号无档案，留给下轮静号额度解析。本轮新收 2 张卡来自主扫描，不计入 silentAccounts.admitted。未改写历史卡。未用④换③。

## xQuota note
R2547 为重置后第六轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=667；探针 earlyscoutquota 后 666/1000。相对 R2546 收工 692，共享占用约 25。主路径打满 softCap 28，另静号 2 次在 softCap 之外，探针 1 次，xReadsExtra=0。收工 remaining=633/1000（扫描期间另有少量共享占用）。主窗 start_time=2026-12-05T18:30:00Z（约 8h 重叠）；静号窗 2026-12-05T03:15:00Z（约 32h）。六条薄栏独立 KW 均已跑（DogeEVM 与 Starknet、核心栏挖矿、mentionsRest 挖矿、thinWatch5、fat bnAgent/elysium 0 命中仍计已跑）。未砍①，未用④换③。额度够，实际读取不低于 minSpend。静号安排在 thin KW 之后、core KW 之前，并等到每分钟窗口重置后再打，避免触达 30 次/分钟上限。

## admits
- souffle-launch / @souffl3launch / https://soufflelaunch.com/ — 自称 Elysium（chain 99901）社交发币台，由 @nft_souffl3 推出。官网 HTTPS 200，标题 Souffle / Elysium；官推资料栏回链该站，页源码未见回链官推（partial-x-to-site）。官帖称 launch factory 目前只开放 HYPE 作为报价币。官号 2026-12-03 17:07 CST 开号，本轮 121 粉 / 15 帖。focus=false，有推特链接。不是 ≤2h。已加入 userFollowWatch + elysiumWatch + agentPadWatch + kinetiqWatch。
- quantumpeg / @quantumpegspace / https://quantumpeg.space/ — 自称 Elysium 链上猫收藏：持有 10 万 $QPEG 得密封盒，用公开随机信标决定形态。官网 HTTPS 200，页写 Preview · not live yet；官推资料栏回链该站，页源码未见回链官推（partial-x-to-site）。官帖明确币与金库尚未上线，地址将先发在官推与官网。官号 2026-11-18 开号，本轮 66 粉 / 2 帖。focus=false，有推特链接。不是 ≤2h。已加入 userFollowWatch + elysiumWatch + kinetiqWatch。

## skipped (not admitted)
- @FogueteCash — Solana meme，官宣 2026-12-25，无独立互证官网
- @qpaiddotlol — 1 粉，CA 在 pump.fun，qpaid.lol 证书主机名不匹配
- @GTA6Pointers — GTA 6 粉丝资讯，与打新无关
- @QikLaunch — 数字产品落地页工具，不是加密发射台

## schedule updates (no re-notify)
- pixel-puffins: still 2026-12-06 22:45 CST OpenSea free mint, not yet ≤2h (OpenSea collection HTTPS 200)
- universalcapy: still 2026-12-06 22:00 CST, not yet ≤2h
- satlings: official post says blocks are slow but the gate still opens Sunday 16:00 UTC = 2026-12-07 00:00 CST on @thesatsea, not ≤2h
- agenx: official post reconfirmed Today 16:00 UTC = 2026-12-07 00:00 CST, not ≤2h (agenx.app HTTPS 200)
- theeyesbtc: still Tuesday 2026-12-08, WL closes 2026-12-07, no exact clock
- chunk-punks: still collecting wallets, no mint clock
- noroshiart: sold out; seals ~24h after 2026-12-05 19:57 UTC ≈ 2026-12-07 03:57 CST, no re-notify
- starkpad-fun: still pointing at a 2026-12-07 pad publish, no new exact clock, no re-notify
- nylum: still GTD/WL, no mint clock, no re-notify
- quantumsafe: already admitted earlier, no new clock, no re-notify
- belief-nft: WL still open, no mint clock
- qubyt: Ekubo-contracts post, mainnet still undeployed, no clock
- encrypted-finance: still 2026-12-07 token+testnet, no exact clock, no re-notify

## other
- Canton / Glaze / TokenWorks lastChecked brushed (canton 7, glaze name/tag 2 including wsmco + madeinmines, tokenworks 1); glaze/canton/tokenWorks watch lastChecked stamped
- Discord Peek: no browser in this executor; last successful peek was R2525 and is stale; discordPeekDeferred=true, not faked
- DeepSeek not retried this round (known HTTP 401, key suffix e5bb since R2394); local fallback only, no high-cost model
- start_time main=2026-12-05T18:30:00Z; silent=2026-12-05T03:15:00Z
