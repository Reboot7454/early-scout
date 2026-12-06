# RESULT R2546

- round: 2546
- time: 2026-12-06 10:51:39 CST (Asia/Shanghai)
- mode: ample
- remainingBefore: 723
- remaining: 692
- xReads: 31
- xReadsMain: 28
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufCursor: 2756 @zeroportlaunch
- ufShard: 2706 @ElysiumIDxyz → 2756 @zeroportlaunch n=50 wrap=false
- fatCursors: agentPad 896 / bnAgent 0 / elysium 334 / freeMint 28
- mentionsThis: LayerZero, BTC, Starknet
- mentionsRest: 打新
- mentionsNext: Tape/电路, GIWA, DogeEVM
- mentionsNextRest: 挖矿
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: false
- notify: true
- newThisRound: ["elypedia", "encrypted-finance", "talos-markets", "aegis-report"]
- candidateCount: 5628
- pushSha: a5738a9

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
- mentionsThin LayerZero, BTC, Starknet: ran
- mentionsRest 打新: ran
- fat agentPad/bnAgent/elysium/freeMint: ran (bnAgent shard reached end of list, wrap nextStart to 0)

## silentAccounts
- ran: true
- seen: 58
- sentToReview: 0
- admitted: 0
- skipped: 58
- deferredHandles: []
- skipReasons: too_many_posts 41, already_in_library 17
- lane: Elysium
- index: 5
- userQuery: Elysium mint
- mentionQuery: has:mentions (Elysium OR Enter_Elysium) (mint OR launch) -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions (queue empty)
- admittedIds: []
- note: silentCap=2，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query=Elysium mint（本轮静号栏按 index=5 轮到 Elysium，属全栏轮换，不是把静号固定在 Elysium）；队列为空，第二枪打 mentions。filter 后 sentToReview=0。本轮新收 4 张卡来自主扫描/全量复核，不计入 silentAccounts.admitted。未改写历史卡。未用④换③。

## xQuota note
R2546 为重置后第五轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=723；探针 earlyscoutquota 后 722/1000。相对 R2545 收工 757，共享占用约 34。主路径打满 softCap 28，另静号 2 次在 softCap 之外，探针 1 次，xReadsExtra=0。收工 remaining=692/1000。六条薄栏独立 KW 均已跑。未砍①，未用④换③。额度够，实际读取不低于 minSpend。

## admits
- elypedia / @elypediawiki / https://elypedia.wiki/ — Elysium 主网（chain 99901）AI 百科；官网 HTTPS 200，标题匹配，twitter:site 回链 @elypediawiki。$ELYPEDIA CA 0x819D09d52bE0f3a299E6ddd7D702b2D1dfd5aFc7，官称 Montra 启动流动性已锁定。官号 2026-12-05 20:48 CST 开号，本轮 19 粉。focus=false，有推特链接。不是 ≤2h。已加入 userFollowWatch + elysiumWatch + kinetiqWatch。
- encrypted-finance / @EncryptedFi / https://www.encrypted.finance/ — Elysium 隐私永续（自称 1000x）。官网 HTTPS 200，标题匹配，页内回链 @EncryptedFi。官帖宣布 2026-12-07 上线代币与测试网，无精确钟点，不是 ≤2h。focus=false，有推特链接。已加入 userFollowWatch + elysiumWatch + kinetiqWatch。
- talos-markets / @Talos_markets / https://talos.markets/ — Pump 发币台，宣称后量子来源回执与 HYPE 结账。官网 HTTPS 200；官推资料栏回链该站，页源码未见回链官推（partial-x-to-site）。与已有 @talosdotxyz / @talosagents 不是同一项目。未把 ecosystem 标成 Elysium（仅 HYPE 结账）。focus=false，有推特链接。不是 ≤2h。已加入 userFollowWatch + agentPadWatch。
- aegis-report / @aegisfnd / https://aegis.report/ — 自称 Elysium 后量子金库 web 应用。官网 HTTPS 200；官推资料栏回链该站，页源码未见回链官推（partial-x-to-site）。与已有 AegisOTC / Aegisterminal_ / aegis_hedge / AegisPrivate 不是同一项目。focus=false，有推特链接。不是 ≤2h。已加入 userFollowWatch + elysiumWatch + kinetiqWatch。

## skipped (not admitted)
- @FogueteCash — Solana meme，官宣 2026-12-25，无独立互证官网
- @Chaindsol — 今日开号、0 粉，只见 pump.fun 链接
- @CdVOfficial2026 — AI 圣诞视频产品，与打新无关
- @shhhhh — 仅第三方提及比特币量子铸，本轮未独立核验官网与官号互证

## schedule updates (no re-notify)
- pixel-puffins: still 2026-12-06 22:45 CST OpenSea free mint, not yet ≤2h (OpenSea collection HTTPS 200)
- universalcapy: still 2026-12-06 22:00 CST, not yet ≤2h
- satlings: still 2026-12-07 00:00 CST on @thesatsea, not ≤2h (satlings.xyz HTTPS 200)
- theeyesbtc: still Tuesday 2026-12-08, WL closes 2026-12-07, no exact clock
- chunk-punks: still collecting wallets, no mint clock
- noroshiart: sold out; seals ~24h after 2026-12-05 19:57 UTC ≈ 2026-12-07 03:57 CST, no re-notify
- starkpad-fun: launchpad still "tomorrow", no re-notify
- nylum: still GTD/WL, no mint clock, no re-notify
- quantumsafe: already admitted last round, no new clock, no re-notify
- belief-nft: WL still open, no mint clock
- qubyt: Ekubo-contracts post, mainnet still undeployed, no clock

## other
- Canton / Glaze / TokenWorks lastChecked brushed (canton 4, glaze name/tag 1 wsmco + madeinmines, tokenworks 1); glaze/canton/tokenWorks watch lastChecked stamped
- Discord Peek: last done R2525; not deferred this round (discordPeekDeferred=false)
- DeepSeek HTTP 401 (key suffix e5bb, request_id e1c6435a-c6e7-49fe-8c13-8c46f127d740); local fallback only, no high-cost model
