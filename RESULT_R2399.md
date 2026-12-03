# 早期打新雷达 R2399 RESULT

- 时间：2026-12-03 15:08:31 CST（Asia/Shanghai）
- 仓库：Reboot7454/early-scout
- 面板：https://reboot7454.github.io/early-scout/
- pushSha：2ff9e1fbbf5b6babb2f0cdc89e1ca6e681f413b2（short 2ff9e1f）
- remoteVerified：true（origin/main 1074085..2ff9e1f）
- notify：true（1 张新卡 + 2 项已收录卡的首次开盘/应用开放，均在 ≤2h）
- docsSynced：true
- discordPeekDeferred：true（本 runner 无浏览器，沿用延期，不催登录）
- lastFullAfterReset：2387（本轮非重置后全量补扫）
- dsFallback：true（DeepSeek HTTP 401 invalid api key tail e5bb，与 R2394–R2398 同一把钥匙；本地收录/文案，未改用更高成本模型）

## X 配额
- remainingBefore：362
- remaining：334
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
- 末次 footer 334/1000；相对算术 362-24=338，中途共享占用约 4。主路径 22 次略超 softCap 18，是为保住薄栏 Watch 全读、六条独立 KW，并补跑 R2398 跳过的台子/Meme 与 Elysium 核心 KW（另加 GO盘）。实际 xReads 不低于 minSpend。

## 分栏 / 游标
- ufCursor：411（本轮分片 start=363 @hoodlegendsfun，kept=48，next=411 @BIBIAI_MEME，wrap=false，NF skip=0；from: 无法证明 NF）
- laneReads：LayerZero=true，Tape/电路=true，GIWA=true，DogeEVM=true，BTC=true，Starknet=true，台子/Meme=true，Elysium=true，GO盘=true，打新=false，挖矿=false
- mentionsThis：["DogeEVM","Starknet","LayerZero"]
- mentionsRest：Elysium
- mentionsNext：["Tape","GIWA","BTC"]
- 核心 KW 本轮：台子/Meme、Elysium、GO盘（补 R2398 跳过的前两项）；打新与挖矿核心 KW 未跑
- 厚表游标未动：agentPad 387，bnAgent 169，elysium 283，freeMint 66

## silentAccounts
- ran：true
- lane：挖矿（round 2399 % 11 = 1，全栏轮换，未只搜 Elysium/BNB/Robinhood）
- userQuery：GPU mine
- seen：13
- sentToReview：0
- admitted：0
- skipped：13
- deferredHandles：[]
- skipReasons：too_many_posts 13
- 因无 search_users，第一枪用 searchPostsAll 作者作替代，未翻页。队列空，第二枪搜别人帖子里的 @（0 帖），未打 getUsersByUsernames。payload 在 /tmp，未提交。无 0 帖且粉丝≥500 的送审项，未标 shell_deferred。本路径不改轮次号、不改写历史卡。

## 新收录（1，focus=false，有 links.x 与官网）
1. Luminary（@LuminariesHL，id=luminaries）— 建号 2026-09-21 02:07:17 CST，480 粉 / 545 帖。官帖 14:43:00 CST 称 V2 已在 Elysium 上线。官网 https://useluminaries.com/v2 HTTPS 200 并回链官推，写明 PRIVATE SPOT ON ELYSIUM / Built on Elysium；GitHub LuminaryHype/Luminary-stack 同步称 V2 is live。本轮未从静态页解析到合约地址，未独立核到链上交易。开用宣布仍在 ≤2h 窗内（至约 16:43 CST）。

## 已收录卡的首次开盘 / 应用开放（均 ≤2h，需通知，不是新卡）
1. FARE（@FareOnElysium，id=fare-on-elysium，R1255 收录时为 announced）— 官帖 14:29:13 CST「the lantern's lit」。Elysium chainId 99901 CA 0xC8Ed1476d1Af637b2d4bAf6741500f66a8Bc7492 经 rpc.elysium.kinetiq.xyz 与 elysium-rpc.publicnode.com 核验为 FARE/FARE（totalSupply ≈ 1e27）。Robinhood 链 CA 0xa869bbf8814f8573c310181705ea35143f3b5be5 核验为 FARE/FARE（10 亿枚整）。官网 https://farelysium.com/ HTTPS 200。至约 16:29 CST。
2. Aquilon（@aquilon_rh，id=aquilon，R2397 收录时官网写 CA 尚未上线）— 官帖 14:57:46 CST 称 Start in a minute。https://aquilonrh.trade/app HTTPS 200，已可连钱包用 USDG 买 Pons 币。官网首页仍写 CA not launched yet，不是平台代币开盘。至约 16:57 CST。

未收录：InuCoinPump（自称非官方的 DogeOS/Solana fork，证据弱）；raspy135/Pond（本地 AI 工具，非加密发射）；tahakz8dm 推广的 Elytypes 已是库内卡；Clawlings 第三方 waitlist 喊单，官号已在库内。Venomski61 等沿用此前跳过理由。

## 既有卡复核（不重推）
- Sourcebound：仍刚好处在 ≤2h 窗内（13:09:03 CST 起至约 15:09 CST），已在 R2396 通知。
- Stoq：仍在 ≤2h 窗内（13:41:45 CST 起至约 15:41 CST），官网可见 Series 1，已在 R2397 通知。
- Keystroke：totalSupply 1140/1555（R2398 为 1136，+4），块高 128791921。Terminal 免费铸 2026-12-04 22:00 CST，快照 16:00 CST，均非本轮新的 ≤2h。
- Antopia：两路 BSC RPC totalMinted 仍 6461/8888。
- Zero Chain：public.evm.zero.layerzero.network 仍可达，块高 44752 / 15:04:58 CST。其他 probed public.evm.*.layerzero.network 仍 SSL EOF。R2387 已通知，不重推。
- AlephTape：Darwin NFT 页仍写铸造尚未开放。X Layer 合约 0xD05E3B95eD424E409257a5391a18F7E3Ca7F580f 为 AlephTape Darwin / DARWIN，totalSupply=21（001–020 生态预留），不按公开铸造 ≤2h。
- Neverflipped：官网 200，仍是 DEMO DATA，铸造未开。
- Mopao：官网 200，仍按 23:00 CST，>2h。
- Elytypes / Shift Forever / Giwater / SecretWiz（已售罄）等为既有卡日常，不重推。
- Canton/Glaze/TokenWorks：playground.token.works 与 canton.network 200，glazecorp.io 429，只刷 lastChecked。

未买、未签、未桥、未提交交易。
