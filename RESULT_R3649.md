# RESULT R3649

- 时间：2026-12-29 07:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.674 -> 110.658 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2712 -> 2762 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3052125)

## 新收录 (2 张)

- inkdroponchain｜Inkdrop｜@inkdroponchain｜打新｜focus:false｜links.x=https://x.com/inkdroponchain｜极早期官号，官号自宣Ink链免费mint白名单开放，仍可参与
- artemis-xbt｜unseen (@unseendotmoney)｜@Artemis_XBT｜台子/Meme｜focus:false｜links.x=https://x.com/Artemis_XBT｜官号 12-22 才建号，粉丝不足 50，定位明确为 unseen 隐私交易产品，自述隐私成交量已达 2000 万美元；项目仍极早期且可参与，因此按极早期官号收录。

## 观察 / 拒绝

- watch (3): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期模块化代币发射台，测试网已开放，可直接发币和交易，项目仍处极早期且可参与。）, @inkbitsv4（Ink链上收藏品项目，账号极新但0推文、无官网，尚无任何官方公告或可参与方式，先列入观察，待其发布后再判断。）, @TheGreat0x（这是 TrenchDEX 创始人的个人号。项目已上线运营数月，Insta-Bond 也已 LIVE；目前仅预告 Trench Bot 功能，没有新代币或参与窗口，因此不属于仍可参与的极早期新打新项目。）
- reject (29): @henrycstllo（AI安全研究员个人号，非加密打新项目）, @SkrimpOnInk（已发CA并开放交易，属已上线meme，非极早期）, @itMolka（NFT/DeFi内容创作者KOL，非项目官号）, @Slime_Genesis（游戏已上线且代币已发行，属游戏类不收）, @playbreakwater（游戏已上线并发CA，属游戏类不收）, @CarrotOverload（游戏类项目，按规则游戏不收）, @InkHubHQ_（Ink链资讯/榜单聚合媒体号，非项目官号）, @RamzRiyadh（链上情报/交易员KOL个人号，非项目官号）, @Sumitboy_007（个人项目已发$COURT代币并上线，非极早期）, @Oringold_（中文Meme类KOL个人号，仅发CAS20科普与蹭热点叙事，并非项目官方账号，也无官方mint信息，不符合收录门槛。）, @HODLonAnubis（Anubis链上已发币Meme项目，代币已上线并在oftfun交易、已上CoinGecko，属已上线Meme而非极早期。）, @tudum（空白个人账号：0条推文、8粉、0关注，无简介、无官网，无任何项目或开盘信息。）, @AstraCoreGlobal（这是Anubis链钱包产品号，内容主要是为第三方$CALLDOG白名单销售引流，自身不是极早期打新主体。）, @HumanBehindArt（极新艺术类账号，但0推文、无任何官方预告或参与入口，仅有域名，无法确认是可参与项目。）, @reflectmoney（这是a16z背景的稳定币收益平台，Tranches V2已上线并完成审计，属成熟DeFi产品而非极早期打新。）, @Anubis_Labs（这是AnubisChain生态孵化器兼资本号，2022年老号，内容为生态宣传与辟谣声明，不是极早期新盘。）, @Rocket_Swap_（这是Anubis生态内已上线的Swap产品号，2023年老号，V2/V3流动性与RWA功能成熟，不属极早期打新。）, @SolarisAI_fun（Solana 智能体交易产品 v4 已上线，且已发 CA（8EZq…pump），属已发币成熟项目，不算是仍可参与的极早期。）, @UmbraPrivacy（隐私协议已在主网运行并公布 BN254 迁移计划，3.6 万粉丝、2 千余条推文已属老项目。）, @HeliusPrivacy（Solana Privacy Rings 自 2025-11 起已主网运行，并有多轮审计，属成熟隐私基础设施，无参与窗口。）, @cacao_cash（面向 LATAM 的支付 App 已在 5 国上线，并获 Colosseum 获奖背书，属成熟支付应用，非打新。）, @PledgyLive（$PLEDGY 已于 12-23 通过 seedplex 发射并在链上交易，产品也已上线，早于可参与窗口。）, @EKG369PLS（PulseChain 行情与安全评分工具已上线运营，属免费工具型基础设施，没有代币发射或铸造可参与。）, @Sonevibe（自建 V3 DEX 与 SONEVIBE 代币均已上线并发币流通，按已发币上线项目不收录。）, @fab2（半导体晶圆制造公司（A 轮 5 亿美元、估值 37 亿美元），非加密项目，无代币或铸造。）, @HastraFi（机构级 RWA 信贷收益产品已接入 Kamino、Morpho、Kraken 等多链，属成熟产品，非极早期打新。）, @jupiter_trade（Jupiter 旗下交易终端，是成熟主流 Solana 聚合器，没有新铸造或早期参与窗口。）, @maksimmoon（该账号是 Doge 生态的个人 meme 博主；DOGE MOON 只是已在 DogeOS Chikyū 测试网上线的小游戏，游戏类按规则排除，且无新发行或参与窗口。）, @FrajaLabs（该账号自称 Web3 增长与内容策略顾问，实际是 KOL 营销号；推文多为裸链接和 $SMNov 喊单，没有任何项目发行或可参与信息。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3650)：ufNext=2762, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
