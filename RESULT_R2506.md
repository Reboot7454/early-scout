# RESULT R2506

- time: 2026-12-05 15:39:43 CST
- notify: true
- notifyReason: new_admits（kairo, equinox, perptera）。cashmere-mountain GTD 仍至 18:00 CST，此前已通知；本轮新官帖称 447 Barns sold、距 WL FCFS 约 3 小时，窗未提前。≤2h 再通知窗口约自 16:00 CST 起。Hopburrow 开盘仍为 2026-12-06 00:00 CST，非 ≤2h。universalcapy 仍为 2026-12-06 22:00 CST，非 ≤2h。Satlings 开铸仍为 2026-12-07 00:00 CST，非 ≤2h。degen-disorder 官帖确认门关 2026-12-06 06:10 CST，仍余 39/40 座，非 ≤2h。
- dsFallback: true
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把（tail e5bb）；本轮未再打密钥。判断/文案本地兜底；未用高成本模型。
- discordPeekDeferred: false（R2505 已于 15:10 CST 做 Discord alpha 补漏；本轮为 X 扫描，不立即再 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5590
- lastFullAfterReset: 2387
- liveFlips: none（elysian 仅社区转述 mint LIVE，未见官号原文，未改 live）
- le2hCurrent: cashmere-mountain（GTD 至 2026-12-05 18:00 CST，此前已通知，不因旧窗单独重推；≤2h 再通知窗口约自 16:00 CST 起）
- clearedPrevNewThisRound: []（poidfun 已在 R2505 清掉）
- newThisRound: kairo, equinox, perptera
- 未买未签未桥
- pushSha: b1a2e87dd004cedc50c97719302a96294f738336
- remainingBefore: 327
- remaining: 303
- remainingAfter: 303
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
- checkedAt: 2026-12-05 15:39:43 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 30（R2504 收工 remaining=357，至本轮探测前共享占用 30，含 R2505 的 1 次公开读，与探测 327 对齐）
- sharedOccupancyDuring: 4（20 次读取算术 327−20=307，末次 footer 303/1000，中途共享占用约 4）
- 计划来源: python3 scripts/x_budget.py remaining=327（探测 from:squeekchain start 2026-12-04T16:00:00Z，0 命中后 footer 326/1000，故 remainingBefore=327）。mode=pace，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 主路径 18 次：probe1 + UF2 + must2 + thinWatch4 + thinKW6 + coreKW3。pace 下冻结厚表分片，以保住薄栏 Watch 全读与六条独立 KW；核心栏 KW 本轮跑上轮 X 扫描延后的挖矿与 Elysium，并轮到打新；台子/Meme 与 GO盘 核心 KW 以及 mentions 延后至下轮。静号 2 次在 softCap 外，无额外核实读，合计 20。额度够且实际主路径 xReadsMain 等于 minSpend。六条薄栏独立关键词均已跑（DogeEVM、Starknet 0 命中仍计 laneReads=true）。

## 游标
- ufCursor: 2224（下一把 @terenoxyz；本轮原表 2176 @jangteo_org 起 unique=48，至 2223 @pixelphysicsnft，shardReads=2，wrap=false）
- fatCursors: agentPad 743 / bnAgent 175 / elysium 183 / freeMint 444（冻结，kept=0）
- 薄栏 Watch 本轮全读，unique 202，去重后打成 4 条查询（51/51/50/50），skipped already_read 7 + dup 38，命中 25/25/25/17

## laneReads（薄栏独立 KW，均已跑）
- LayerZero: true
- Tape/电路: true
- GIWA: true
- DogeEVM: true（0 命中仍计 true）
- BTC: true
- Starknet: true（KW 0 命中仍计 true）

## mentions
- mentionsThis: （本轮 pace 延后）
- mentionsRest: （本轮 pace 延后）
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: 台子/Meme
- coreKwThis: 挖矿, Elysium, 打新
- coreKwDeferred: 台子/Meme, GO盘

## silentAccounts
- ran: true
- seen: 48
- sentToReview: 0
- admitted: 0
- skipped: 48（too_many_posts 36 + already_in_library 12）
- deferredHandles: []
- lane: Elysium
- index: 5
- userQuery: "Elysium mint"（上轮 X 扫描 R2504 跑 index 4 LayerZero，本轮按连续轮换取 index 5，全栏轮换；不用 meta.round=2505，因 R2505 是 Discord 补漏）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users；将 includes.users 转成 search_users 结构后再跑 filter，否则会漏掉作者号）
- 第二枪: 延期队列为空，search_posts_all has:mentions (Elysium OR Enter_Elysium) (mint OR launch) -is:retweet
- 静号路径未改轮次号、未改写历史卡。新收 kairo / equinox / perptera 来自主路径核心栏 Elysium KW / 提及资料，不是静号路径。
- residualGap: 推文搜索看不见 0 帖官号（没有帖可索引）。search_users 仍不可用。

## 新收录
- **Kairo @KairoElysium**（id kairo，台子/Meme）：官网 https://kairopad.com/ 本轮 HTTPS 200，标题 Kairo — Every token on Elysium starts here，页内回链 https://x.com/KairoElysium；官号资料栏展开为同一站点，互链成立。自称 Elysium 上每个代币从这里开始：一笔交易发币、独立 Uniswap v4 池、费率锁定。2026-12-02 00:27 CST 开号，本轮 16 粉 / 7 帖。部署未链上核验，不进 Elysium 栏。focus 否。不是 ≤2h。已进 userFollowWatch。DeepSeek 密钥无效，判断与文案为本地兜底。
- **EQUINOX @EquinoxEly**（id equinox，台子/Meme）：官网 https://equinoxfi.cloud/ 本轮 HTTPS 200，标题 EQUINOX — Autonomous Hedging & Yield Infrastructure，页内回链 https://x.com/EquinoxEly。官帖 2026-12-05 14:37:19 CST https://x.com/EquinoxEly/status/2129102801439793589 称 Let's Build on @Enter_Elysium。2026-12-05 02:26 CST 开号，本轮 4 粉 / 26 帖，发帖密度偏高。未见明确部署，不进 Elysium 栏。focus 否。不是 ≤2h。已进 userFollowWatch。
- **Perptera @perpterafun**（id perptera，台子/Meme）：官网 https://perptera.fun/ 本轮 HTTPS 200，标题 PERPTERA · Perpetual mechanics. Spot markets.，页内回链 https://x.com/perpterafun。资料栏自称 Elysium spot 发射台，并给出未核验 $PTRA CA 0x50ab4d06bBDE164E15a122b0E362Acc4de395174。2026-12-03 20:57 CST 开号，本轮 26 粉 / 35 帖。CA 与部署未链上核验，不进 Elysium 栏。focus 否。不是 ≤2h。已进 userFollowWatch。

## 已知卡 / 跳过 / 续更
- cashmere-mountain：MUST 读到新官帖 15:07:54 CST https://x.com/CashmereLabs/status/2129110500101202211（447 Barns sold；Last 3 hours until WL FCFS；$CSM 12 月 TGE；TGE 后 OpenSea 二级）及 15:16:41 CST https://x.com/CashmereLabs/status/2129112710193500248（合集 https://opensea.io/collection/mountain-barn-deed 本轮 200）。出售页仍 200，标题 Mountain。GTD 仍至 12-05 18:00 CST。仍在已通知开售窗内，不因旧窗单独重推。
- hopburrow：开盘仍为 2026-12-06 00:00 CST，官网 hopburrow.xyz 仍 200。非 ≤2h（≤2h 通知窗约自 22:00 CST 起）。
- universalcapy：开窗仍为 2026-12-06 22:00 CST，非 ≤2h。
- satlings：开铸仍为 2026-12-07 00:00 CST，官网与 WL checker 仍 200。非 ≤2h。
- belief-nft：白名单申请页仍 200，开铸未 LIVE，非 ≤2h。
- agenx：铸造仍为 2026-12-07 00:00 CST；15:00 CST 新提示帖不是新钟点。官网 agenx.app 仍 200。非 ≤2h。
- degen-disorder：官帖确认 Doors close Dec 5, 22:10 UTC = 2026-12-06 06:10 CST；巴士页仍 200，39/40 座，每座 0.075 HYPE。非 ≤2h。
- pixel-puffins：仍为 12 月 6 日 RH/OpenSea 免费铸造 7472，未见确切钟点。非 ≤2h。
- heliosliq：Epoch 1 仍称 12 月 6 日关闭。非当前 ≤2h。
- theeyesbtc：mint 仍称 Tuesday Dec 8，WL Monday Dec 7。非 ≤2h。
- poidfun：仍为已收录的 GIWA Sepolia 测试网发射台，本轮无状态变化，不重推。
- elysio：新官帖称审计先于上线、费率锁定。官网仍 200。已在库不重推。
- elysian：官网 elysian.earth 仍 200。社区转述 Wardens NFT mint LIVE（约 12:16 CST），未见官号原文，不改 live，也不按 ≤2h（即便属实已过 2 小时窗）。
- chunk-punks：官网 chunkpunks.xyz 本轮 200，标题确认 1,415 份 RH 免费铸造，白名单申请已开，未见确切开铸钟点。不是 ≤2h。
- tokenworks-playground：playground.token.works 仍 200，只刷 lastChecked。
- madeinmines / glaze：glazecorp.io 本轮仍 HTTP 429，只刷 lastChecked。
- LaunchElysio / UsePlatomus / Elysiumpilled / TradeEvermor / famulusai / eruptdottfun / elysianevm / ontrench_fun / Overdriveagents / LexiumElysium / PortedFi / ballastedapp 均已在库，不重收。MindEvermor 为 @TradeEvermor 的工具号，不单独建卡。mosfik_eth / TapeDB / 1000passnft 为第三方提及，未探索性加读。

## 面板
- docsSynced=true（bash scripts/sync_docs_panel.sh；data.json 与 docs/data.json 一齐提交）
