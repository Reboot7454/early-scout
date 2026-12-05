# RESULT R2508

- time: 2026-12-05 16:11:26 CST
- notify: true
- notifyReason: cashmere-mountain 已进入 ≤2h 再通知窗口（GTD 至 2026-12-05 18:00 CST，随后 WL FCFS 18:00–19:00、公开售 19:00）。出售页仍 200；本轮未见新于 15:07 CST 的官帖，仍以 447 Barns sold 为准。本轮 X 扫描无新收录。elysian 官帖确认 Wardens NFT 于 12:05 CST 开铸，但已过 2 小时窗，不单独作为通知理由。Hopburrow 开盘仍为 2026-12-06 00:00 CST，非 ≤2h。universalcapy 仍为 2026-12-06 22:00 CST，非 ≤2h。Satlings 开铸仍为 2026-12-07 00:00 CST，非 ≤2h。degen-disorder 门关仍为 2026-12-06 06:10 CST，仍余 39/40 座，非 ≤2h。R2507 为 Discord 补漏已收录 coverlinefi_，本轮清掉其 newThisRound，不重推。
- dsFallback: true
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把（tail e5bb）；本轮未再打密钥。判断/文案本地兜底；未用高成本模型。
- discordPeekDeferred: false（R2507 已于 16:09 CST 做 Discord alpha 补漏并收录 coverlinefi_；本轮为 X 扫描，不立即再 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5591
- lastFullAfterReset: 2387
- liveFlips: elysian（官帖 2026-12-05 12:05:22 CST 确认 Elysian Wardens NFT mint LIVE；此前 R2506 仅社区转述，本轮改 status=live。开铸已超过 2 小时，不按 ≤2h 通知）
- le2hCurrent: cashmere-mountain（已进入 ≤2h 再通知窗口：GTD 至 2026-12-05 18:00 CST）
- clearedPrevNewThisRound: coverlinefi_
- newThisRound: []
- 未买未签未桥
- pushSha: 707a78a9346a7a4e4f8f06b76e3025b49ce970df
- remainingBefore: 281
- remaining: 259
- remainingAfter: 259
- xReads: 20
- xReadsMain: 18
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- mode: pace
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufAccountShard: 48
- ufCursor: 2272
- checkedAt: 2026-12-05 16:11:26 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 22（R2506 收工 remaining=303，至本轮探测前共享占用 22，与探测 281 对齐）
- sharedOccupancyDuring: 2（20 次读取算术 281−20=261，主路径后 footer 261/1000，静号后末次 footer 259/1000，中途共享占用约 2）
- 计划来源: python3 scripts/x_budget.py remaining=281（探测 from:squeekchain start 2026-12-04T16:00:00Z，0 命中后 footer 280/1000，故 remainingBefore=281）。mode=pace，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 轮次说明: 本火原计划为 R2507 X 扫描，但推送前 origin 已被 Discord 补漏占用 R2507（commit 109bce9 / 4bad9c2，新收 coverlinefi_）。本轮以 R2508 落盘，保留该卡并清掉 newThisRound，不重推。
- 主路径 18 次：probe1 + UF2 + must2 + thinWatch4 + thinKW6 + coreKW3。pace 下冻结厚表分片，以保住薄栏 Watch 全读与六条独立 KW；核心栏 KW 本轮跑上轮 X 扫描延后的台子/Meme 与 GO盘，并轮到挖矿；打新与 Elysium 核心 KW 以及 mentions 延后至下轮。静号 2 次在 softCap 外，无额外核实读，合计 20。额度够且实际主路径 xReadsMain 等于 minSpend。六条薄栏独立关键词均已跑（DogeEVM、Starknet 0 命中仍计 laneReads=true）。挖矿核心 KW 0 命中。

## 游标
- ufCursor: 2272（下一把 @wolfy_syndicate；本轮原表 2224 @terenoxyz 起 unique=48，至 2271 @synapsedotfun，shardReads=2，wrap=false；命中 25/25）
- fatCursors: agentPad 743 / bnAgent 175 / elysium 183 / freeMint 444（冻结，kept=0）
- 薄栏 Watch 本轮全读，rawUnique 209，去重后 uniqueKept 205，打成 4 条查询（52/51/51/51），skipped already_read 4 + dup 38，命中 25/25/25/17

## laneReads（薄栏独立 KW，均已跑）
- LayerZero: true（8 命中）
- Tape/电路: true（25 命中）
- GIWA: true（25 命中）
- DogeEVM: true（0 命中仍计 true）
- BTC: true（25 命中）
- Starknet: true（KW 0 命中仍计 true）

## mentions
- mentionsThis: （本轮 pace 延后）
- mentionsRest: （本轮 pace 延后）
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: 台子/Meme
- coreKwThis: 台子/Meme, GO盘, 挖矿
- coreKwDeferred: 打新, Elysium

## silentAccounts
- ran: true
- seen: 42
- sentToReview: 0
- admitted: 0
- skipped: 42（too_many_posts 41 + already_in_library 1）
- deferredHandles: []
- lane: Tape/电路
- index: 6
- userQuery: "TapeOut"（上轮 X 扫描 R2506 跑 index 5 Elysium，本轮按连续轮换取 index 6，全栏轮换；R2507 为 Discord 补漏不计入静号轮换；不用 meta.round 模 11）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users；将 includes.users 转成 search_users 结构后再跑 filter，否则会漏掉作者号）
- 第二枪: 延期队列为空，search_posts_all has:mentions (TapeOut OR TapeAI OR bitcointapes) -is:retweet
- 静号路径未改轮次号、未改写历史卡。本轮无新收录。
- residualGap: 推文搜索看不见 0 帖官号（没有帖可索引）。search_users 仍不可用。

## 新收录
- 无（X 扫描无新卡。R2507 Discord 补漏已收录的 coverlinefi_ 保留在库，本轮不重推）

## 已知卡 / 跳过 / 续更
- cashmere-mountain：已进入 ≤2h 再通知窗口。GTD 仍至 2026-12-05 18:00 CST，随后 18:00–19:00 WL FCFS、19:00 公开售。出售页 mountain.cashmere.exchange 仍 HTTPS 200，标题 Mountain。本轮 MUST 再读，未见新于 15:07:54 CST 的官帖（https://x.com/CashmereLabs/status/2129110500101202211，447 Barns sold；15:16:41 CST 合集帖 https://x.com/CashmereLabs/status/2129112710193500248）。OpenSea 合集页本轮 HTTP 403（Cloudflare），不据此改出售状态。按 R2506 约定对本窗口发出 ≤2h 通知。
- elysian：MUST 读到官帖 2026-12-05 12:05:22 CST https://x.com/elysianevm/status/2129064561907233090：The Elysian Wardens NFT mint is LIVE。3,000 wardens on Elysium；今日快照，持有 250,000+ $ELYSIAN 免铸造 3 份；公开铸 0.17 HYPE，铸收 100% 回购销毁 $ELYSIAN。官网 elysian.earth 仍 HTTPS 200，标题 Elysian — Warden of Elysium。此前 R2506 仅见社区转述、未见官号原文，本轮改 status=live。开铸距今已超过 2 小时，不按 ≤2h 通知。
- hopburrow：新官帖 2026-12-05 15:54:42 CST https://x.com/hopburrow/status/2129122275572220235 发玩法说明，并再确认 Launch is today at 16:00 UTC on Robinhood Chain，即 2026-12-06 00:00 CST。官网 hopburrow.xyz 仍 HTTPS 200，标题 Hopburrow · Carrot farming on Robinhood Chain。不是当前 ≤2h（通知窗约自 22:00 CST 起），不按新开盘通知。
- universalcapy：开窗仍为 2026-12-06 22:00 CST，非 ≤2h。
- satlings：MUST 再读到 16:01–16:02 CST 官号与 @thesatsea 互动，确认 3,333 份、Sunday 开铸，钟点仍为 2026-12-07 00:00 CST。官网 satlings.xyz 仍 HTTPS 200。非 ≤2h，不重推。
- belief-nft：白名单申请页 beliefnft.vercel.app 仍 200，开铸钟点未公布，非 ≤2h。
- agenx：官网 agenx.app 仍 200；开铸仍为 2026-12-07 00:00 CST，非 ≤2h。
- degen-disorder：巴士页仍 200，meta 仍写 39 of 40 seats left，0.075 HYPE a seat；门关仍 2026-12-06 06:10 CST，非 ≤2h。
- pixel-puffins：仍为 12 月 6 日 RH/OpenSea 免费铸造 7472，未见确切钟点。非 ≤2h。
- heliosliq：Epoch 1 仍称 12 月 6 日关闭。非当前 ≤2h。
- theeyesbtc：mint 仍称 Tuesday Dec 8，WL Monday Dec 7。非 ≤2h。
- tokenworks-playground：playground.token.works 仍 200，标题 Playground · TokenWorks，只刷 lastChecked。
- madeinmines / glaze：glazecorp.io 本轮仍 HTTP 429（Vercel Security Checkpoint），只刷 lastChecked。
- coverlinefi_：R2507 Discord 补漏已收录，本轮仅清 newThisRound，不重推。
- JoseonFun / SwornProtocol / usezhen / Ammora / Poid / CITIZENS_RH / sodastack / ordvibe / undeadordinals 均已在库，本轮无应重推变化。
- goodcoinrh / useautonomo / Ord Dropz（第三方称 quantum inscriptions tonight）/ Dark Agents sold out 均为第三方或评论，无独立官帖+官推可建新卡，未探索性加读，不收录。
- 未知作者 37 个早期号（r0cketishere、aionthisday 等）多为评论者，无独立官推+官网+可行动官信号，不收录。

## 面板
- docsSynced=true（bash scripts/sync_docs_panel.sh；data.json 与 docs/data.json 一齐提交；slim cands=623）
