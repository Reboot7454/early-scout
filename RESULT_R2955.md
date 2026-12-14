# RESULT R2955

- 时间：2026-12-14 16:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 28.658 -> 28.506 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2299 -> 2349 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=84 nonNft=79 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=384, bytes=2846163)

## 新收录 (1 张)

- lick-protocol｜Lick Protocol｜@Lick_Protocol｜台子/Meme｜focus:false｜links.x=https://x.com/Lick_Protocol｜官号宣布 Robinhood Chain 测试网已上线，带来 BRC-20 风格公开发行，极早期且仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (33): @nipuxx（AI 推理初创（YC 背景）宣布 pre-seed，'Release soon' 指模型产品发布，无代币/无 mint/无参与入口，不属打新。）, @UpscaleTrade（已上线运营的 Web3 prop firm，20 万交易者、$4M 已赔付，属成熟交易台而非极早期打新。）, @blynt_ai（巴黎语音模型 AI 初创，宣布 $6M pre-seed，无代币与打新参与方式。）, @Curiumai（GEO 营销 AI 公司已出 stealth 并完成 $9M 种子轮，属成熟 SaaS，非加密打新。）, @jumpaheadai（官号 0 条推文、无任何内容与链上信息，仅一个小微企业技术平台自述，无法判断也不属打新。）, @trytalp（Talp.ai 仅 4 推的 AI 意图模拟产品，无代币、无 mint、无白名单，不属打新。）, @teton_ai（2023 年成立的医疗 Ambient Intelligence 公司，已完成 $20M A 轮，老项目且非加密。）, @0xKreko（个人 NFT KOL 号（1.6 万推），虽常发早期 free mint 情报，但属个人号而非项目官号。）, @artemis_intel（交易情报工具已运营且以持有 $SPARTAN 作门槛，代币已存在，非极早期未开盘打新。）, @Peenutslmao（个人交易 KOL 号（3500+ 推），内容为晒仓位与情绪贴，非项目官号。）, @hypurrworld（Hyperliquid 生态的 3D 多人游戏世界，属于游戏类，规则明确不收录游戏。）, @OrdiLinkTrade（Ordinals on Solana 交易平台已主网上线并发行 $ORDILINK 做回购销毁，非极早期。）, @exoticdotxyz（全球股票 24/7 敞口交易平台已上线且有 DeepSeek pre-IPO 市场，属已上线产品。）, @crypto_ninjas（加密研究新闻媒体号，发布资讯解读，规则明确媒体号不收录。）, @perptools（DEXTools 旗下永续 DEX 已成熟运营多年，5.5 万粉，非极早期。）, @blupryntco（合规区块链基础设施项目，属基础设施类，规则明确不收录基础设施。）, @TheSuitedApes（2024 年老 NFT 项目，以解谜与 litepaper 为主，无新 mint 且非极早期。）, @Doxx3d_NDCC（个人 RWA alpha 喊单号，主要推广他人项目，属 KOL/个人号不收录。）, @tradeparagon（基于 Hyperliquid 已上线交易的衍生品平台，Power Perps 已上线，非极早期。）, @Polyester（已上线测试网多时的成熟DEX，非极早期打新，无新代币发行预告）, @Outcomexyz（Hyperliquid预测市场已上线运营，非极早期新发行）, @newonpolsia（平台用户公告机器人号，非项目官号打新）, @NoosProtocol（NOOS代币已上线并运行多轮排放，非极早期）, @HeronMarkets（Elysium上swap市场已上线运营，非极早期新发行）, @Blazecoin__（2014年老PoW币，非极早期新项目）, @entropyIO（已上线交易平台，代币化股票交易运营中，非极早期）, @KpowBIT（已运营PoW交易所，持续上币，非极早期发射台）, @Borsa_HL（Hyperliquid前端已运营多周，非极早期新发行）, @folio_market（代币化股票平台已运营，waitlist已关闭，非极早期可参与）, @nonkyc_exchange（2020 年即成立的中心化交易所，非极早期项目，持续上新 PoW 币种但无打新机会。）, @IntelTrade（Hyperliquid 链上情报终端，私有 Beta 邀请制，无代币发行，属工具类非打新。）, @HyperliquidR（Hyperliquid 研究机构，发布季度报告，非代币项目，不属打新。）, @hydration_net（2020 年即上线的老牌 DeFi 协议，近期遭攻击善后，非极早期项目。）
- 404/失效 (1): @SelfProtocol
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2956)：ufNext=2349, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
