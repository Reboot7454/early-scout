# RESULT R3651

- 时间：2026-12-29 08:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.613 -> 110.601 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2812 -> 2862 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=31 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=449, bytes=3054802)

## 新收录 (4 张)

- playbreakwater｜BreakWater｜@playbreakwater｜打新｜focus:false｜links.x=https://x.com/playbreakwater｜极早期官号（tw=4、fwing=0）已发预告视频并公布Solana CA，浏览器FPS游戏仍可参与。
- carrotoverload｜Carrot Overload｜@CarrotOverload｜打新｜focus:false｜links.x=https://x.com/CarrotOverload｜极早期官号（tw=13、fwing=12）预告$CARROT游戏代币，官号确认周三18:00 UTC上线。
- thelandink｜Landink｜@TheLandink｜打新｜focus:false｜links.x=https://x.com/TheLandink｜极早期官号（tw=7、fwing=5）Ink链村庄建设NFT游戏，测试网已上线且Wave 2白名单将开。
- xovafun｜XOVA｜@Xovafun｜台子/Meme｜focus:false｜links.x=https://x.com/Xovafun｜X Layer 官方链上极早期发射台官号，仅1条推文即公布平台定位，仍处初始阶段可参与。

## 观察 / 拒绝

- watch (5): @Bitcat_RGB（RGB生态BitCat有官网与空投预告，但已发币且非极早期，暂列观察。）, @HumanBehindArt（极早期官网已上线，但推文为 0、互动极低（fwing=2），无任何官方预告或可参与入口，暂列观察。）, @inkbitsv4（inkonchain 上极早期收藏品项目，官号新且仅简介描述，零推文、无参与入口，暂列观察待其发声。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上可编程代币发射台，官号明确 testnet 已全面开放、可创建并交易代币，极早期且仍可参与。）, @TapeAfeng（该账号自称 Tapeout 天王星主理人、Tapeout 生态布道者，属于社区个人号；它发布了 TapeTape iOS 版上架 App Store 和服务号上线等信息，这些信息有用，但它不是项目官方推特，而且当前没有可参与的 mint 或预售入口。）
- reject (25): @crypto_animal0（仅转推无官号原创，无项目定位与预告，非极早期官号。）, @InkHubHQ_（Ink链资讯/行情聚合媒体号，非项目官号，属新闻科普类不收。）, @SubwayRunCoin（已发币上线（CA已公布并LIVE），非极早期，按规则不收。）, @CrabStar_io（已发币$CRAB且运营成熟（tw=3503），非极早期项目。）, @runmoney_app（Base上跑步赚息产品，已上线运营，非极早期打新项目。）, @CyberBu11（个人NFT收藏者/KOL号，非项目官号，按规则不收。）, @Oringold_（中文个人 KOL 交易号，仅发 MEME 叙事、CZ/OKX 概念与 CAS20 科普解读，非项目方官号，无自有项目可参与。）, @HODLonAnubis（Anubis Chain 上 $HODL 已上线并登上 CoinGecko、市值报 20M，属已发币上线项目，非极早期。）, @tudum（2015 年注册的老个人号，零推文、无简介、无官网，无法确认任何项目或可参与事项。）, @clanker_world（Base 上成熟发射台（37k 粉、5.8 万推文、创建于 2024 年），产品早已上线，非极早期新项目。）, @AstraCoreGlobal（Anubis Chain 生态钱包产品（基础设施），推文仅是第三方 $CALLDOG 白名单/上线宣发，非新打新标的。）, @curb_marketx（产品已在 X Layer 上线，$BOXCAT 已发币并给出 CA，错过极早期参与窗口。）, @Anubis_Labs（2022 年成立的 AnubisChain 核心孵化器/资本引擎，属成熟生态机构，无早期可参与窗口。）, @MynerBtcMine（代币已在 Solana/Raydium 上线可买卖，属已发币项目，非极早期可参与打新。）, @Rocket_Swap_（已有 V2/V3 池与限价等成熟 DEX 产品，属运行中老项目而非新发打新。）, @andrealopezuria（个人号，内容为 Telegram 年龄挖矿推荐链接与零散发币地址，非项目官号。）, @SoloFNF（个人交易 KOL 账号，发帖谈 trenches 与自建 TG 频道，非项目官号。）, @DennisFurrer（个人开发者账号，做 Hyperliquid/SDK 相关，非新项目发射，Elysium 生态无具体部署公告。）, @bitcoin2themars（头部个人 KOL，发帖为 TapeOut 布道与日常，非项目官号也无可参与新发行。）, @maksimmoon（个人 Doge 爱好者号，做的是游戏性 demo，游戏类不收且非发行方官号。）, @FrajaLabs（Web3 内容营销服务号，转推与素材刷屏，无项目发行或可参与入口。）, @_itzsammy（个人政治观点号，内容与加密打新无关，无项目属性。）, @0xOmnia（Omnia π 是 2013 年注册、拥有 2.8 万关注，属于个人 KOL/投资方账号，其推文提及 Kinetiq/Markets/Enter_Elysium 并转述 Elysium 测试网进展；它不是新项目自家官号，本身无 mint、预售等可参与入口。）, @justbrunoc（Bruno⌘ 是活跃的个人博主，推文大多是生活吐槽、行情观点和工具点评，没有对应自家项目或可参与的一级机会，不符合「项目自家官方推特+极早期可参与」这两条门槛。）, @pluto3003（pluto 是 $BTTY 的 BRC-20 持有者个人号，一直在宣传 2023 年 5 月就已发行的老代币，该代币已经上线并且有市值；这属于老项目喊单，不是极早期、仍可参与的新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3652)：ufNext=2862, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
