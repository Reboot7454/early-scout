# RESULT R2548

- round: 2548
- time: 2026-12-06 12:04:49 CST (Asia/Shanghai)
- mode: ample
- remainingBefore: 601
- remaining: 563
- xReads: 31
- xReadsMain: 27
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 1
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufCursor: 2859 @userpayxyz
- ufShard: 2808 @dezzarire → 2859 @userpayxyz n=50 wrap=false
- fatCursors: agentPad 52 / bnAgent 108 / elysium 394 / freeMint 170
- mentionsThis: LayerZero, BTC, Starknet
- mentionsRest: 台子/Meme
- mentionsNext: Tape/电路, GIWA, DogeEVM
- mentionsNextRest: 打新
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- newThisRound: ["coinop-tape", "pandabuck"]
- candidateCount: 5632
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: 19eff55

## laneReads
- userFollowWatch shard: ran (2 queries, 50 unique)
- must/≤2h: ran (2 batches; souffl3launch + quantumpegspace merged into must2)
- thinWatch: ran (4 batches; overlap with this UF/must shard reduced a 5th batch)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: ran (5; 挖矿 0 hits, still counted)
- mentionsThin LayerZero, BTC, Starknet: ran
- mentionsRest 台子/Meme: ran
- fat agentPad/bnAgent/elysium/freeMint: ran (agentPad 0 hits, bnAgent 0 hits, still counted; no wrap this round)

## silentAccounts
- ran: true
- seen: 49
- sentToReview: 0
- admitted: 0
- skipped: 49
- deferredHandles: []
- skipReasons: too_many_posts 32, already_in_library 14, no_product_signal 2, not_new 1
- lane: GIWA
- index: 7
- userQuery: GIWA launch
- mentionQuery: has:mentions (GIWA OR GIWA_by_Upbit) (mint OR launch) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: get_users_by_usernames (deferred queue from R2547)
- admittedIds: []
- note: silentCap=2，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query=GIWA launch（本轮静号栏按 index=7 轮到 GIWA，属全栏轮换，不是把静号固定在 Elysium，也不是用静号代替薄栏 KW）。队列不空，第二枪 get_users_by_usernames 解析上一轮 6 个 deferred handle，全部跳过（too_many_posts: xiaozhanyangx/rana_eth47a/Riyad_X1/Zexo_hype/xing8047；not_new: xlayer 2014 年账号）。filter 后 sentToReview=0。本轮新收 2 张卡来自主扫描，不计入 silentAccounts.admitted。未改写历史卡。未用④换③。

## xQuota note
R2548 为重置后第七轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=601；探针 earlyscoutquota 后 600/1000。相对 R2547 收工 633，共享占用约 32。主路径 27 次（must 合并为 2 次 from:，薄栏 Watch 去重后 4 批），另静号 2 次在 softCap 之外，探针 1 次，录取核验 get_users_by_usernames 1 次。收工 remaining=563/1000（扫描期间另有少量共享占用）。主窗 start_time=2026-12-05T19:30:00Z（约 8h 重叠）；静号窗 2026-12-05T03:30:00Z（约 32h）。六条薄栏独立 KW 均已跑（DogeEVM 与 Starknet、核心栏挖矿、fat agentPad/bnAgent 0 命中仍计已跑）。未砍①，未用④换③。额度够，实际读取不低于 minSpend。

## admits
- coinop-tape / @coinop_tape / https://1-2-441.tapekit.org/ — 自称把街机游戏做成 X Layer 上的 TapeOut 电路（NAND + LATCH，中奖回放在芯片上复核）。官网/网关 HTTPS 200，标题 tape://；官推资料栏回链该站，页为 TapeKit 引导页，源码未见回链官推（partial-x-to-site）。官帖 https://x.com/coinop_tape/status/2129423123623854546 点名 X Layer TapeOut Accelerate 黑客松。官号 2026-12-06 00:18 CST 开号，本轮 0 粉 / 5 帖。focus=false，有推特链接。不是 ≤2h。未标 Elysium。与库内 @coinopdotfun / coinopdot.fun 不是同一项目。已加入 userFollowWatch + tapeWatch + tapeOutWatch。
- pandabuck / @PandaBuck_ / https://pandabuck.com/ — 自称 ElyonChain 社区代币 $PAB（象棋/双陆/Panda Cards，官称 2 亿枚固定、无增发、无 owner、LP 锁定，可在 ElyonDex 交易）。官网 HTTPS 200，标题 PandaBuck (PAB) | Play. Trade. Earn PAB.；官推资料栏回链该站，页源码未见回链官推（partial-x-to-site）。第三方称其是 Elyon Launchpad 首场 presale。官号 2026-11-30 04:58 CST 开号，本轮 959 粉 / 8 帖。focus=false，有推特链接。不是 ≤2h。ElyonChain 不是 Elysium，未标 Elysium。已加入 userFollowWatch + agentPadWatch。

## skipped (not admitted)
- @FogueteCash — Solana meme，官宣 2026-12-25，仍无独立互证官网
- @QikLaunch — 数字产品落地页工具，不是加密发射台
- @Nuvex_network — nuvex.network 是社交媒体营销公司，无法与公平发射台主张互证
- @looplabsmeme — 2022 年账号、约 3 万粉，不是极早期
- @Looplabsfun — 官网互证，但 2026-06 开号、已 93 帖，不是本轮极早期窗口
- @Uni_Hexa — BTC 流动性市场已上线，约 5 千粉、9 月开号，不是极早期
- @Elyon_Chain — L2 生态约 2.3 万粉、5 月开号，偏成熟；与库内 @elyonpad 及打不开的 @elyonfun 也不是同一官号
- @Reind33r1 — 官网互证，圣诞 NFT 已可抽池、快照 12-20，但约 6 千粉、已上线玩法
- @H00dR00st — 无官网、无开铸钟点，仅第三方观察名单
- @Noodle_Fi — 无官网，仅第三方观察名单点名
- @0xomnia — 第三方称在做 Elysium .elys 域名，库内已有 ElyNS 与 Elysium Names

## schedule updates (no re-notify)
- pixel-puffins: still 2026-12-06 22:45 CST OpenSea free mint, not yet ≤2h (OpenSea collection HTTPS 200)
- universalcapy: still 2026-12-06 22:00 CST, not yet ≤2h
- satlings: official post still says blocks are slow but the gate opens Sunday 16:00 UTC = 2026-12-07 00:00 CST on @thesatsea, not ≤2h (satlings.xyz HTTPS 200)
- agenx: official post still Today 16:00 UTC = 2026-12-07 00:00 CST, not ≤2h (agenx.app HTTPS 200)
- theeyesbtc: still Tuesday 2026-12-08, WL closes 2026-12-07, no exact clock
- chunk-punks: still collecting wallets (1415 OpenSea spots), no mint clock
- noroshiart: sold out; seals ~24h after 2026-12-05 19:57 UTC ≈ 2026-12-07 03:57 CST, no re-notify
- starkpad-fun: still pointing at a 2026-12-07 pad publish / CA already discussed, no new exact clock, no re-notify
- nylum: still GTD/WL, no mint clock, no re-notify
- quantumsafe: already admitted earlier, no new clock, no re-notify
- belief-nft: WL still open, no mint clock
- qubyt: Ekubo-contracts post, mainnet still undeployed, no clock
- encrypted-finance: still 2026-12-07 token+testnet, no exact clock, no re-notify
- ordvibe: Wave 02 still Dec 15 snapshot, Wave 01 sold out, no re-notify
- souffle-launch / quantumpeg: lastChecked brushed, no new ≤2h clock, no re-notify

## other
- Canton / Glaze / TokenWorks lastChecked brushed (canton 7, glaze name/tag 2 including wsmco + madeinmines, tokenworks 1); glaze/canton/tokenWorks watch lastChecked stamped
- Discord Peek: no browser in this executor; last successful peek was R2525 and is stale; discordPeekDeferred=true, not faked
- DeepSeek not retried this round (known HTTP 401, key suffix e5bb since R2394); local fallback only, no high-cost model
- start_time main=2026-12-05T19:30:00Z; silent=2026-12-05T03:30:00Z
