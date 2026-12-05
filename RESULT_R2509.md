# RESULT R2509

- time: 2026-12-05 16:43:42 CST
- notify: true
- notifyReason: 本轮新收录 hyquard、zerokel。cashmere-mountain 仍在已通知的 ≤2h 窗口（GTD 至 18:00 CST），本轮无新官帖，不因同一窗口作为单独重推理由。Hopburrow 开盘仍为 2026-12-06 00:00 CST，非 ≤2h。universalcapy 仍为 2026-12-06 22:00 CST，非 ≤2h。Satlings 开铸仍为 2026-12-07 00:00 CST，非 ≤2h。degen-disorder 门关仍为 2026-12-06 06:10 CST，仍余 39/40 座，非 ≤2h。
- dsFallback: true
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把（tail e5bb）；本轮未再打密钥。判断/文案本地兜底；未用高成本模型。
- discordPeekDeferred: false（R2507 已于 16:09 CST 做 Discord alpha 补漏并收录 coverlinefi_；本轮为 X 扫描，不立即再 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5593
- lastFullAfterReset: 2387
- liveFlips: []
- le2hCurrent: cashmere-mountain（仍在已通知的 ≤2h 窗口：GTD 至 2026-12-05 18:00 CST；本轮无新官帖，不重推）
- clearedPrevNewThisRound: []
- newThisRound: hyquard, zerokel
- 未买未签未桥
- pushSha: ded29915ffe8c518ea7562b85150ce229ff4c016
- remainingBefore: 235
- remaining: 211
- remainingAfter: 211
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
- ufCursor: 2320
- checkedAt: 2026-12-05 16:43:42 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 24（R2508 收工 remaining=259，至本轮探测前共享占用 24，与探测 235 对齐）
- sharedOccupancyDuring: 4（20 次读取算术 235−20=215，静号后末次 footer 211/1000，中途共享占用约 4）
- 计划来源: python3 scripts/x_budget.py remaining=235（探测 from:squeekchain start 2026-12-04T08:37:00Z，0 命中后 footer 234/1000，故 remainingBefore=235）。mode=pace，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 主路径 18 次：probe1 + UF2 + must2 + thinWatch4 + thinKW6 + coreKW3。pace 下冻结厚表分片，以保住薄栏 Watch 全读与六条独立 KW；核心栏 KW 本轮跑上轮 X 扫描延后的打新与 Elysium，并带上台子/Meme；GO盘、挖矿核心 KW 以及 mentions 延后至下轮。静号 2 次在 softCap 外，无额外核实读，合计 20。额度够且实际主路径 xReadsMain 等于 minSpend。六条薄栏独立关键词均已跑（DogeEVM 0 命中、Starknet 1 命中仍计 laneReads=true）。

## 游标
- ufCursor: 2320（下一把 @gitfilink；本轮原表 2272 @wolfy_syndicate 起 unique=48，至 2319 @trenchcomms，shardReads=2，wrap=false；命中 25/25）
- fatCursors: agentPad 743 / bnAgent 175 / elysium 183 / freeMint 444（冻结，kept=0）
- 薄栏 Watch 本轮全读，rawUnique 209，去重后 uniqueKept 200，打成 4 条查询（50/50/50/50），skipped already_read 9 + dup 38，命中 25/25/25/25

## laneReads（薄栏独立 KW，均已跑）
- LayerZero: true（24 命中）
- Tape/电路: true（25 命中）
- GIWA: true（25 命中）
- DogeEVM: true（0 命中仍计 true）
- BTC: true（25 命中）
- Starknet: true（1 命中）

## mentions
- mentionsThis: （本轮 pace 延后）
- mentionsRest: （本轮 pace 延后）
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: 台子/Meme
- coreKwThis: 打新, Elysium, 台子/Meme（命中 25 / 25 / 5）
- coreKwDeferred: GO盘, 挖矿

## silentAccounts
- ran: true
- seen: 51
- sentToReview: 0
- admitted: 0
- skipped: 51（too_many_posts 34 + already_in_library 15 + no_product_signal 2）
- deferredHandles: []
- lane: GIWA
- index: 7
- userQuery: "GIWA launch"（上轮 X 扫描 R2508 跑 index 6 Tape/电路，本轮按连续轮换取 index 7，全栏轮换；不用 meta.round 模 11）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users；将 includes.users 转成 search_users 结构后再跑 filter，否则会漏掉作者号）
- 第二枪: 延期队列为空，search_posts_all has:mentions (GIWA OR GIWA_by_Upbit) (mint OR launch) -is:retweet
- 静号路径未改轮次号、未改写历史卡。本路径无新收录（hyquard / zerokel 来自主路径关键词，不计入 silentAccounts.admitted）。
- no_product_signal: @Noodle_Fi（0 帖 / 660 粉）、@HeliusLabsInc（0 帖 / 77 粉）未送审、未收录。
- residualGap: 推文搜索看不见 0 帖官号（没有帖可索引）。search_users 仍不可用。

## 新收录
- hyquard（@hyquardcom，https://x.com/hyquardcom）：2026-12-04 建号，本轮 0 粉 / 2 帖。官帖 2026-12-05 16:29:36 CST https://x.com/hyquardcom/status/2129131058532634989 称钱包扫描、签名解码、预签名模拟与金库密钥实验室今日已开，$QUARD 随后公平发射，无预售、无团队配额，只认本号与官网公布的合约。官网 https://hyquard.com/ 本轮 HTTPS 200，标题 Hyquard: post-quantum security for crypto；代币页 https://hyquard.com/token 写明 A fair launch on Elysium，Chain Elysium (99901)，Contract Published at launch，本轮未见 CA；应用 https://dapp.hyquard.com/ 本轮 HTTPS 200。明确 Elysium 部署，进 Elysium 栏，category 打新，focus=false。开盘钟点未公布，不是 ≤2h。
- zerokel（@Zerokelfun，https://x.com/Zerokelfun）：2026-12-05 16:14 CST 建号，本轮 4 粉 / 2 帖。官帖 16:33:20 CST https://x.com/Zerokelfun/status/2129131998614835282 自称在 Montra 发币、按分钟租 GPU、持有量子股票指数。官网 https://zerokel.fun/ 本轮 HTTPS 200，标题 Zerokel ($ZKEL), launch coins at zero Kelvin，并回链 https://x.com/Zerokelfun。文档称只承认 zerokel.fun 与 @Zerokelfun；金库为 Elysium 上的私有余额；声称 Quantum launch 所需 attestation 已部署在 Elysium 主网 0xe11eccE59afD90bFe9bce81B52e8946aa26B0265（本轮未做 RPC 核验）。明确 Elysium 部署，进 Elysium 栏，category 台子/Meme，focus=false。开盘钟点未公布，不是 ≤2h，不把预冷文案写成已开盘 LIVE。

## 已知卡 / 跳过 / 续更
- cashmere-mountain：仍在已通知的 ≤2h 窗口。GTD 仍至 2026-12-05 18:00 CST，随后 18:00–19:00 WL FCFS、19:00 公开售。出售页 mountain.cashmere.exchange 仍 HTTPS 200，标题 Mountain。本轮 MUST 再读，未见新于 15:07:54 CST 的官帖，仍以 447 Barns sold 为准。不因同一窗口重推。
- hopburrow：开盘仍为 2026-12-06 00:00 CST。官网 hopburrow.xyz 仍 HTTPS 200。本轮未见新于 15:54:42 CST 的官帖。不是当前 ≤2h（通知窗约自 22:00 CST 起），不通知。
- satlings：MUST 再读到 16:06:36 CST 官帖 https://x.com/SatlingsRGB/status/2129125271827779705，粉已约 1,016，并再确认 the gate opens sunday 16:00 utc on @thesatsea，即 2026-12-07 00:00 CST。官网 satlings.xyz 仍 HTTPS 200。不是 ≤2h，不重推。
- agenx：官网 agenx.app 仍 200。MUST 再读到约 15:00 CST 官帖给出 6 Dec 铸造提示词，开铸仍为 2026-12-07 00:00 CST，非 ≤2h。
- belief-nft：白名单申请页 beliefnft.vercel.app 仍 200，开铸钟点未公布，非 ≤2h。
- degen-disorder：巴士页仍 200，meta 仍写 39 of 40 seats left，0.075 HYPE a seat；门关仍 2026-12-06 06:10 CST，非 ≤2h。
- elysian：Wardens NFT 仍为 12:05 CST 已开铸，已过 2 小时窗；官网 elysian.earth 仍 200。本轮无新官帖，不重推。
- universalcapy：开窗仍为 2026-12-06 22:00 CST，非 ≤2h。
- pixel-puffins：仍为 12 月 6 日 RH/OpenSea 免费铸造，未见确切钟点。非 ≤2h。
- theeyesbtc：mint 仍称 Tuesday Dec 8。非 ≤2h。
- tokenworks-playground：playground.token.works 仍 200，标题 Playground · TokenWorks，只刷 lastChecked。
- madeinmines / glaze：glazecorp.io 本轮仍 HTTP 429（Vercel Security Checkpoint），只刷 lastChecked。
- JoseonFun / Ammora / HonestBull / undeadordinals / MMIX 等评论或已在库项目，本轮无应重推变化，不另建卡。
- 未探索性加读。

## 面板
- docsSynced=true（bash scripts/sync_docs_panel.sh；data.json 与 docs/data.json 一齐提交；slim cands=618）
