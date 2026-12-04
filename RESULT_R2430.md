# RESULT R2430

- time: 2026-12-04 09:21:13 CST（Asia/Shanghai）
- workdir: /workspace/early-scout
- git pull first: already up to date（HEAD was cbf54a0 R2429）；开跑后再 pull 无更高轮次
- mode: ample（开跑约 09:09 CST，已过脚本 08:00–08:25 的 post-reset-full 窗；未把 lastFullAfterReset 改成 2430，仍为 2387）
- remainingBefore: 916
- remaining: 884
- xReads: 30（本轮调用 30：探针 1 + 主路径 27 + 静号 2）
- xReadsMain: 28（含探针）
- xReadsSilent: 2
- xReadsProbe: 1
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufAccountShard: 50
- ufCursor: 800（本轮 750 @breachdotbuild → next 800 @AgentBelievers；lastKept @Binancedog_AI；shardReads=2；uf1 本窗 12 帖，uf2 2 帖）
- fatCursors: agentPad 399→411 / bnAgent 181→193 / elysium 295→307 / freeMint 78→90（各 +12，与薄栏分开 from:）
- laneReads: LayerZero=true, Tape/电路=true, GIWA=true, DogeEVM=true, BTC=true, Starknet=true（六条薄栏独立关键词均跑到；探针窄窗 LZ 不计官方薄栏 KW）
- coreLaneReads: 打新=true, 挖矿=true, 台子/Meme=true, GO盘=true（本轮 softCap 够，补上了 R2429 跳过的 GO盘关键词）, Elysium=true
- mentionsThis: GIWA / DogeEVM / BTC
- mentionsRest: flap+canton+irys+STARX（24 帖）
- mentionsNext: Starknet / LayerZero / Tape
- docsSynced: true
- dsFallback: true（DeepSeek HTTP 401 invalid api key tail e5bb，与 R2394–R2429 相同；未升级高成本模型）
- discordPeekDeferred: true（无 Discord 登录，未跑 Peek；不改轮次）
- notify: true
- notifyReason: 真新收录 fundkit、starkchy、sentinelpq；puffoo ≤2h 窗已于 09:00:24 CST 结束，不重推
- lastFullAfterReset: 2387（未改）
- lastScout: 2026-12-04 09:21:13 CST
- newThisRound: fundkit, starkchy, sentinelpq
- candidateCount: 5420（+3）

## silentAccounts
- ran: true
- seen: 29
- sentToReview: 0
- admitted: 0
- skipped: 29
- deferredHandles: （空）
- skipReasons: too_many_posts 28 / no_product_signal 1
- lane: Starknet（round 2430 % 11）
- userQuery: Starknet mint
- reads: 2（无 search_users，第一枪 search_posts_all 用当轮 userQuery「Starknet mint」，未改去只搜 Elysium/BNB/RH；第二枪 get_users_by_usernames 一次解析 R2429 全部 10 个 deferred handles，未跑 mentionQuery，未翻页）
- @Piglets_hq 为 2 帖 / 160 粉 / 无产品信号，未送审；其余 deferred 档案均为帖数过多
- 本路径不改轮次号、不改写历史卡

## 新收录（focus=false，均有 links.x）
1. **fundkit**（@usefundkit / https://www.usefundkit.xyz/）台子/Meme。账号 2026-11-21 20:34:39 CST 开号，本轮 1 帖 1 粉。官网标题 FUNDKIT | Funding intelligence for Hyperliquid，页上 $FUNDKIT 写 Awaiting official address。官帖 2026-12-04 09:07:21 CST：FUNDKIT is launching soon on @Enter_Elysium，并称 HL 分析终端已开。官网源码未见 Elysium 文案，不进 Elysium 栏。未见 CA，不是 ≤2h。
2. **starkchy**（@Starkchypad / https://www.starkchy.xyz/）台子/Meme。账号 2026-12-04 03:02:03 CST 开号，本轮 4 帖 3 粉。官网标题 Starkchy · launch and trade coins on Starknet，meta 写免费发行、流动性锁 Ekubo、每笔交易回购销毁。官帖 09:05:25 CST 称一次发行同时在 Solana 与 Starknet 上线。apex 域名本轮曾 SSL EOF，www 200。未见 CA 与开盘钟点，不是 ≤2h。勿标 Elysium。
3. **sentinelpq**（@SentinelPQ / https://sentinelpq.vercel.app/）Elysium。账号 2026-12-03 15:36:22 CST 开号，本轮 108 帖 64 粉。官网写明 Elysium · Montra，Tag 官号即可在 Montra/Elysium 发币。官帖 09:12:10 CST 称 Vault / LP / identity wallets 已 live。站点 CA 0xF1459D4C5d82430A5cBe336117e8Cb2f1C0028E2，链到 kinetiq explorer；本轮 99901.fun/rpc eth_getCode 为 45 字节（短代码，常见最小代理），未解码元数据。属 Announced+写明 Elysium 部署。不是铸造/开盘 ≤2h。

## 观察刷新（不重推）
- puffoo：tokenCount 仍为 1，首枚 $PUFFOO CA 不变；≤2h 窗已于 09:00:24 CST 结束；官号 08:53 CST PSA 称费用需创建者领取。R2427 已通知，不重推。已把 le2h 改为 false。
- owltopia：站点仍 Owl Raffle / Loading；07:56 CST 转帖 “mint is tomorrow”，无官方 HH:MM，不按 ≤2h。
- cartoon-money：仍无官方 CA；已通知窗已过，不重推。未见把 @cartoonmoney_ai 单列为新卡。
- shock-cat：官方 CA 不变，持有 4 / 成交 21 / 市值约 $2779.8，最近成交仍 04:09:10 CST。跟风盘 $MRSHOCK 不收录。
- mopao：官方 CA 仍未核实；较活跃盘持有 13 / 成交 44 / 市值约 $3563，最近成交仍 03:19:01 CST。跟风盘不收录。
- 99901-fun：站点 200；本轮 https://99901.fun/rpc 可达，块高 16668410 / 09:16:13 CST。rpc.99901.fun SSL EOF。R2411 已通知可达，不重推。
- alephtape：铸造按钮仍写尚未开放；未把已记录 CA 当作开铸。勿标 Elysium。
- cashmere-mountain：仍写 Actions open when the contracts are live；档期 18:00 CST，不是 ≤2h。
- keystrokenft：官网倒计时仍为快照 16:00 CST、开铸 22:00 CST；官号 08:59 CST 再确认同一时钟。不是 ≤2h。
- zero-chain：公共 RPC 仍可达，块高 47050 / 09:15:27 CST；其他 public.evm.*.layerzero.network 仍 SSL EOF；atlas 站点 200。
- czcatz：档期仍 20:00 CST Flap；本轮见到 03:32 CST 官帖再次确认，不是 ≤2h。
- vorda：站点仍写 GIWA testnet，不重推。
- Canton / TokenWorks playground 仍 200；jose/bull/lol 官网仍 200；glazecorp 仍 429，glaze.network 仍出售页。只刷 lastChecked。

## 未收录（举例）
- scatterdotfun / SCATTER：3 天账号、简介自称 Raydium LaunchLab 发币台，但 usescatter.fun 404、scatter.fun 523，官帖只链到需登录的 X 文章，站点未确认存活，不收录。
- Coins4Charity_：当天新号、1 帖、无官网，只是慈善 meme 宣言，无产品证据，不收录。
- Nuvex_network / PONEGLYPHSTRADE / Biggreenrh / funsai_knowp：仅出现在他人转帖碎片里，本轮无官号原帖可核，不收录。
- closari-rh / clawlings：已在库，不重复收录。
- 关键词命中多为已有卡转发（1024hash、GIWA 官号、TapeOut 任务等）。

## X 路径
硬顺序已遵守：① UF 分片 2 次 ② must/≤2h 1 次 + 薄栏 Watch 5 次 + 厚表分片 4 次（must 25 条上限，未翻页）③ 六条薄栏独立 KW ④ 静号 2 次 ⑤ 核心栏 KW 5 次（含 GO盘）⑥ 薄栏 mentions 3 次 ⑦ 其余 mentions 1 次。禁止砍①、未用④换③。同 handle 每轮只读 1 次。start_time = 2026-12-03T01:11:00Z（约 24h）。

## alert
【早期打新雷达 R2430】
本轮新收录 3 个：@usefundkit（Hyperliquid 资金费率终端，官网 usefundkit.xyz，约 13 天仅 1 帖，$FUNDKIT 仍待官方地址；官帖称即将上 Elysium，但官网未见 Elysium 文案，不进 Elysium 栏）；@Starkchypad（昨天开号的 Starknet 发币台，官网 www.starkchy.xyz 写免费发行、流动性锁 Ekubo；官帖还宣称一次发行同时上 Solana，未见 CA/开盘钟点）；@SentinelPQ（官网写明 Elysium/Montra 后量子发币机器人，CA 0xF1459D4C5d82430A5cBe336117e8Cb2f1C0028E2，本轮 99901.fun/rpc eth_getCode 为 45 字节，未解码元数据）。
puffoo 首枚代币 ≤2h 窗已于 09:00:24 CST 结束，tokenCount 仍为 1，R2427 已通知，不重推。
面板：https://reboot7454.github.io/early-scout/

## push
- pushSha: 917fd83d01301629e24004b415288cbafb38bc78
- branch: main
- Pages: https://reboot7454.github.io/early-scout/
