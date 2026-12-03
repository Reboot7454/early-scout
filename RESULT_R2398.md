# 早期打新雷达 R2398 RESULT

- 时间：2026-12-03 14:45:26 CST（Asia/Shanghai）
- 仓库：Reboot7454/early-scout
- 面板：https://reboot7454.github.io/early-scout/
- pushSha：780f9007eafefc29890b0419d2f3e0087f7b5a07（short 780f900）
- remoteVerified：true（origin/main 52eb0a7..780f900）
- notify：true（5 张新卡）
- docsSynced：true
- discordPeekDeferred：true（本 runner 无浏览器，沿用延期，不催登录）
- lastFullAfterReset：2387（本轮非重置后全量补扫）
- dsFallback：true（DeepSeek HTTP 401 invalid api key tail e5bb，与 R2394–R2397 同一把钥匙；本地收录/文案，未改用更高成本模型）

## X 配额
- remainingBefore：408
- remaining：382
- mode：pace
- softCap：18
- minSpend：18
- silentCap：2（未计入 softCap 加总）
- ufAccountShard：48
- eveningReserve：80
- xReads：24
- xReadsMain：22
- xReadsSilent：2
- xReadsProbe：1（计入 must）
- 拆分：UF 2 + must 2（探针 + must_rest）+ 薄栏 Watch 5 + 薄栏独立 KW 6 + 静号 2 + 核心 KW 3 + mentions thin 3 + mentions rest 1
- 末次 footer 382/1000；相对算术 408-24=384，中途共享占用约 2。主路径 22 次略超 softCap 18，是为保住薄栏 Watch 全读、六条独立 KW，并补跑 R2396/R2397 跳过的打新核心 KW。实际 xReads 不低于 minSpend。

## 分栏 / 游标
- ufCursor：363（本轮分片 start=315 @HaloPad_Pro，kept=48，next=363 @hoodlegendsfun，wrap=false，NF skip=0；from: 无法证明 NF）
- laneReads：LayerZero=true，Tape/电路=true，GIWA=true，DogeEVM=true，BTC=true，Starknet=true，打新=true，挖矿=true，GO盘=true，台子/Meme=false，Elysium=false
- mentionsThis：["Tape","GIWA","BTC"]
- mentionsNext：["DogeEVM","Starknet","LayerZero"]
- 核心 KW 本轮：挖矿、GO盘、打新（补 R2396/R2397 跳过）；台子/Meme 与 Elysium 核心 KW 未跑
- 厚表游标未动：agentPad 387，bnAgent 169，elysium 283，freeMint 66

## silentAccounts
- ran：true
- lane：打新（round 2398 % 11 = 0，全栏轮换，未只搜 Elysium/BNB/Robinhood）
- userQuery：fair mint
- seen：65
- sentToReview：0
- admitted：0
- skipped：65
- deferredHandles：[]
- skipReasons：too_many_posts 49，already_in_library 12，not_new 1，no_product_signal 3
- 因无 search_users，第一枪用 searchPostsAll 作者作替代，未翻页。队列空，第二枪搜别人帖子里的 @，未打 getUsersByUsernames。payload 在 /tmp，未提交。无 0 帖且粉丝≥500 的送审项，未标 shell_deferred。本路径不改轮次号、不改写历史卡。

## 新收录（5，均 focus=false，均有 links.x 与官网）
1. Kindred（@usekindredfun，id=kindred）— 今日 13:53:08 CST 开号，0 粉 / 1 帖。官网 https://usekindred.fun/ HTTPS 200，Coins launched 0。官帖 14:21:58 CST。未见平台代币 CA，不是 mint ≤2h。
2. Pons Pays（@Payponseth，id=ponspays）— 今日 00:59:07 CST 开号，33 粉 / 17 帖。官网 https://ponspays.xyz/ HTTPS 200。CA 0x883c190ea6340e468cc3c38a92dfcb5bcbaf4297 经 robinhood-rpc.publicnode.com 核验为 PonsPay/PONSPAYS。官帖 05:18:51 CST 已超过 2h。
3. FLOPX（@flopx_xyz，id=flopx）— 建号 2026-12-02 02:40:05 CST，140 粉 / 57 帖。官网 https://flopx.xyz/ HTTPS 200 并回链官推。CA 0x82b9519671c05e39f12b67197a6a4f14ead3116d 核验为 FLOPX/XFLOP。已超过 2h。
4. Plej（@Plejrh，id=plej）— 建号 2026-12-01 05:12:41 CST，16 粉 / 20 帖。官网 https://playplej.com/ HTTPS 200 并回链官推。CA 0x6185aC22142eC529320f1B715c94B80Df2285d59 核验为 Plej/PLEJ。游戏在 Robinhood Chain testnet，不进 Elysium 栏。开盘已超过 2h。
5. elend（@elendfi，id=elend）— 建号 2026-11-30 11:00:32 CST，197 粉 / 9 帖。官网 https://elend.finance/ HTTPS 200 并回链官推。仅自称 lend and borrow on Elysium，未见 On testnet 或 Announced+明确部署，不进 Elysium 栏。

未收录：pymodel_（pymodel.com 是既有 AI 公司站，未回链 @pymodel_，也未提代币，存在套用风险）；pakt_ai（usepakt.ai 只回链 @build_on_bob，是 BOB 的 beta 金融工具，不是极早期发射）；UnswappableHQ / Guinssociety / Venomski61 / LayerzeroEco 等沿用此前跳过理由。

## 既有卡复核（不重推）
- Sourcebound：仍在 ≤2h 窗内（13:09:03 CST 起至约 15:09 CST），已在 R2396 通知。
- Stoq：仍在 ≤2h 窗内（13:41:45 CST 起至约 15:41 CST），已在 R2397 通知。
- Keystroke：totalSupply 1136/1555（R2397 为 1128，+8），块高 128777095。Terminal 免费铸 2026-12-04 22:00 CST，快照 16:00 CST，均非本轮 ≤2h。
- Antopia：totalMinted 仍 6461/8888。
- Zero Punks：totalMinted 仍 10。
- Zero Chain：public.evm.zero.layerzero.network 仍可达，块高 44686 / 14:43:15 CST。其他 probed public.evm.*.layerzero.network 仍 SSL EOF。R2387 已通知，不重推。
- Sheaf：11:59:56 CST 官帖仍称 today 登陆 Elysium，无精确钟点与 CA，官网 429，不改列、不按 ≤2h。
- Mopao：仍 23:00 CST，>2h。
- Cartoon Money / cStarknet：仍 2026-12-04，不是 ≤2h。
- AlephTape：站点仍写铸造尚未开放。
- Neverflipped：官网 200，仍是 DEMO DATA，铸造未开。
- Canton/Glaze/TokenWorks：playground.token.works 与 canton.network 200，glazecorp.io 429，只刷 lastChecked。

未买、未签、未桥、未提交交易。
