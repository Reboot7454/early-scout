# RESULT R2951

- 时间：2026-12-14 14:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 157（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 29.385 -> 29.214 | spendUsdEst≈0.1550
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2099 -> 2149 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=73 nonNft=71 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=62)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=383, bytes=2845311)

## 新收录 (1 张)

- thumbsupdotfun｜thumbsup｜@thumbsupdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/thumbsupdotfun｜极早期meme币官号，有独立官网，fwing=1，仍可参与

## 观察 / 拒绝

- watch (1): @folio_market（代币化股票平台，waitlist 已于 12-08 关闭，当前无新增可参与入口，留观后续开放）
- reject (31): @0xKreko（个人NFT KOL号，非项目官方推特，仅shill他人mint）, @RyleyOh（个人艺术家/工程师号，非项目官方推特）, @artemis_intel（量化分析工具，已发$SPARTAN且运营中，非打新）, @nero_eth（以太坊基金会个人研究号，非项目官号）, @SparklingAI（交易app已上线运营并办竞赛，非极早期打新）, @UpscaleTrade（已运营Web3 prop firm，200K用户，非极早期）, @OrdiLinkTrade（已发$ORDILINK并上线交易与回购销毁，非打新）, @BlacklightSci（科学研究项目官号，非加密打新项目）, @averlok（AI网络安全基础设施项目，非加密打新）, @OpenPayTeam（Pi 生态支付钱包，产品已上线运营，非极早期打新）, @hypurrworld（Hyperliquid 生态 3D 多人游戏，游戏类不收）, @exoticdotxyz（股票与 Pre-IPO 交易平台已上线，非极早期打新）, @blockpinned（链上数据/科普媒体号，非打新项目）, @crypto_ninjas（加密新闻媒体，仅报道 CAS20，规则明确不收）, @perptools（DEXTools 旗下 perp DEX，2024 老项目已上线）, @blupryntco（合规区块链基础设施，基础设施类不收）, @TheSuitedApes（2024 年老 NFT 项目，Mutant 新系列无明确 mint 开放）, @tradeparagon（Hyperliquid 上交易市场已上线，非极早期打新）, @newonpolsia（平台新用户公告机器人号，非打新项目）, @Outcomexyz（Hyperliquid 上的预测市场已上线运营、2.8 万粉，属已上线产品而非极早期打新）, @NoosProtocol（NOOS 已发币并持续产出、销毁，主网排放参数已多次调整，属已上线老项目）, @entropyIO（已获 1400 万美元融资、产品在 Hyperliquid 实盘上线交易 AMD/OpenAI，无 mint 或预售可参与）, @Borsa_HL（Hyperliquid 前端已运行到第 22 周积分分发，属成熟产品，非极早期）, @IntelTrade（Hyperliquid 数据情报终端，私测邀请制，属基础设施工具类，非打新项目）, @HyperliquidR（研究机构账号（GLC/Four Pillars 运营），非项目方发币方）, @hydration_net（老牌 DeFi 协议，刚发生约 1421 ETH 漏洞事件，非极早期且风险高）, @Spiko_finance（受欧盟监管的代币化货基平台，AUM 32.5 亿美元，早已上线运营）, @WecanGroupSwiss（2014 年老牌合规公司，$WECAN 已发币多年并正从 Bitstamp 退市，非打新）, @KuCoinFutures（2019 年创立的老牌交易所合约业务，已经成熟运营，既没有极早期官号预告，也没有可参与的 mint 或预售。）, @WeAreTellor（2019 年老牌预言机协议 TRB，已经发币上线多年，属于成熟基础设施，不在新收录范围。）, @blockfrost_io（它是 2020 年的 Cardano 老牌 API 项目，并且已宣布关停并在 2027 年迁移到 Demeter，不是极早期、仍可参与的标的。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2952)：ufNext=2149, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
