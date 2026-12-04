# RESULT R2429

- time: 2026-12-04 08:46:03 CST（Asia/Shanghai）
- workdir: /workspace/early-scout
- git pull first: already up to date（HEAD was 6c8936e R2428）
- mode: ample（开跑 08:33 CST，已过脚本 08:00–08:25 的 post-reset-full 窗；未把 lastFullAfterReset 改成 2429，仍为 2387）
- remainingBefore: 974
- remaining: 942
- xReads: 28（本轮调用 28：探针 1 + 主路径 26 + 静号 mentions 1）
- xReadsMain: 27（含探针）
- xReadsSilent: 1
- xReadsProbe: 1
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufAccountShard: 50
- ufCursor: 750（本轮 700 @jiepanfun → next 750 @breachdotbuild；lastKept @BatteryDotFun；shardReads=2；uf1 本窗 0 帖，uf2 22 帖）
- fatCursors: agentPad 387→399 / bnAgent 169→181 / elysium 283→295 / freeMint 66→78（各 +12，与薄栏分开 from:）
- laneReads: LayerZero=true, Tape/电路=true, GIWA=true, DogeEVM=true, BTC=true, Starknet=true（六条薄栏独立关键词均跑到；探针窄窗 LZ 不计官方薄栏 KW）
- coreLaneReads: 打新=true, 挖矿=true, 台子/Meme=true, GO盘=false（额度内优先薄栏独立 KW，GO盘关键词本轮跳过）, Elysium=true
- mentionsThis: Starknet / LayerZero / Tape
- mentionsRest: fullFun+arc+irys（0 帖）
- mentionsNext: GIWA / DogeEVM / BTC
- docsSynced: true
- dsFallback: true（DeepSeek HTTP 401 invalid api key tail e5bb，与 R2394–R2428 相同；未升级高成本模型）
- discordPeekDeferred: true（无 Discord 登录，未跑 Peek；不改轮次）
- notify: true
- notifyReason: 真新收录 1024hash、leafy-rh、tourbillon；puffoo 仍在已通知的 ≤2h 窗内，不重推
- lastFullAfterReset: 2387（未改）
- lastScout: 2026-12-04 08:46:03 CST
- newThisRound: 1024hash, leafy-rh, tourbillon
- candidateCount: 5417（+3）

## silentAccounts
- ran: true
- seen: 27
- sentToReview: 0
- admitted: 0
- skipped: 27
- deferredHandles: notacaptain_, unvault, ClutchMarkets, multisea_io, TheEyesBTC, ord_net, virginwhale0, MrBlack4384, Creators_Core, Piglets_hq
- skipReasons: already_in_library 3 / profile_unresolved 10 / deferred_overflow 14
- lane: BTC（round 2429 % 11）
- userQuery: Ordinals mint（计划写出，但当前 X 连接器无 search_users，用户搜索未跑）
- reads: 1（仅第三方 mentions；silentCap=2 的第二枪因无法做用户搜索/批量解析而未能按计划执行）
- 本路径不改轮次号、不改写历史卡

## 新收录（focus=false，均有 links.x）
1. **1024hash**（@1024hash / https://1024hash.com/）挖矿。官帖 2026-12-04 01:56:02 CST：1024 nfts，free mint，mined not minted，指向 /mine 白名单。官网标题 proof of gas — not minted. mined.，简介 1024 PFPs on Solana that cannot be bought, only dug。未见 CA 与开铸钟点，不是 ≤2h。
2. **leafy-rh**（@LeafyRH / https://leafy.cash/wl）打新。官帖 2026-12-03 17:07:35 CST：Whitelist is Live! 12h。Robinhood Chain 预售/早鸟任务、$LEAFY 空投。12h 窗约至 2026-12-04 05:07:35 CST，写卡时已结束。站点任务仍在，未见铸时与 CA，不是当前 ≤2h。
3. **tourbillon**（@tourbillon_app / https://tourbillon.app/）Elysium。官网写明永不到期期权，CA 0xdbbc6e0f56765d228cc2a2d05fd59250312aa692，并链到 elysium.kinetiq.xyz explorer（Announced+明确部署，进 Elysium 栏）。本轮后半段 99901.fun/rpc 403，未做 eth_getCode。不是铸造/开盘 ≤2h。

## 观察刷新（不重推）
- puffoo：tokenCount 仍为 1，首枚 $PUFFOO CA 不变；官号新增 PSA（无官方平台币）、DexScreener 报销、开发者持仓提示。≤2h 窗约至 09:00:24 CST，R2427 已通知。
- owltopia：站点仍 Owl Raffle / Loading；07:56 CST 转帖 “mint is tomorrow”，无官方 HH:MM，不按 ≤2h。
- cartoon-money：仍无官方 CA；已通知窗已过，不重推。
- shock-cat：官方 CA 不变，持有 4 / 成交 21 / 市值约 $2767，最近成交仍 04:09:10 CST。跟风盘 $MRSHOCK 不收录。
- mopao：官方 CA 仍未核实；较活跃盘持有 13 / 成交 44 / 市值约 $3544，最近成交仍 03:19:01 CST。跟风盘不收录。
- 99901-fun：站点 200；RPC 前段块高 16647366，后段 403。R2411 已通知可达，不重推。
- alephtape：铸造按钮仍写尚未开放；未把已记录 CA 当作开铸。勿标 Elysium。
- cashmere-mountain：仍写 Actions open when the contracts are live；档期 18:00 CST，不是 ≤2h。
- keystrokenft：快照 16:00 CST、开铸 22:00 CST 未到，不是 ≤2h。
- zero-chain：公共 RPC 仍可达，块高 46990；其他 public.evm.*.layerzero.network 仍 SSL EOF；atlas 站点 200、RPC 405。
- czcatz：档期仍 20:00 CST Flap，不是 ≤2h。must 合查被 25 条上限占满且未翻页，未见本窗官帖。
- vorda：测试网产品更新，不重推。
- Canton / TokenWorks playground 仍 200；glazecorp 仍 429，glaze.network 仍出售页。只刷 lastChecked。

## 未收录（举例）
- ShortChall：giwaWatch 有号，2023 年账号、8443 粉，UGC 活动不是极早期，无卡不收录。
- QUANTUM MR SHOCK / 其他 $MOPAO 仿名：非官方 CA。
- 关键词命中多为已有卡转发（arakuni / giwaterminal / hoodrai / jager / bylaw 等）。

## X 路径
硬顺序已遵守：① UF 分片 2 次 ② must/≤2h 1 次（25 条上限，未翻页）③ 六条薄栏独立 KW ④ 静号 mentions 1 次 ⑤ 核心栏 KW 4 次 ⑥ 薄栏 mentions 3 次 ⑦ 其余 mentions 1 次。禁止砍①、未用④换③。同 handle 每轮只读 1 次。start_time ≈ 2026-12-03T00:32:00Z（约 24h）。

## alert
【早期打新雷达 R2429】
本轮新收录 3 个：@1024hash（Solana 1024 PFP，只挖不买，官宣免费铸/挖矿白名单，站点 1024hash.com，未见 CA/开铸钟点）；@LeafyRH（Robinhood Chain 预售/早鸟，12-03 17:07 官宣 12h 白名单，窗已于今日 05:07 CST 结束，leafy.cash/wl 任务仍在，未见铸时/CA）；@tourbillon_app（官网写明 Elysium 永不到期期权，CA 0xdbbc6e0f56765d228cc2a2d05fd59250312aa692，本轮 99901 RPC 403 未核代码）。
puffoo 首枚代币 ≤2h 窗约至 09:00:24 CST，R2427 已通知，不重推。
面板：https://reboot7454.github.io/early-scout/

## push
- pushSha: ea84e67169eacfe2129d03920e12ea558bd05b88
- branch: main
- Pages: https://reboot7454.github.io/early-scout/
