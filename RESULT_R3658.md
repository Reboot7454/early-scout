# RESULT R3658

- 时间：2026-12-29 11:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.462 -> 110.456 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 45 -> 95 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3051541)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号确认testnet开放可参与）
- reject (33): @SubwayRunCoin（官号已自宣 12-29 00:27「now LIVE」并在 pump.fun 发币，属已发币上线项目，按新收录门槛排除条款不建卡。）, @CrabStar_io（2026-04 建号、3553 推、$CRAB 已流通，属老项目+Solana 游戏社区，非极早期可参与预售。）, @runmoney_app（2024 年建号的 Base 上已运营 USDC 储蓄/跑步激励产品，周期活动 1/4 开跑，无代币发行，属基础设施类不收。）, @CyberBu11（个人 NFT 收藏/交易者账号（15k 推、2021 年建号），非项目官号，按个人号条款不收。）, @QuestAndTrade（浏览器 RPG 游戏，$EGGS 已上线并有公开市场成交与销毁，属游戏+已发币上线，两条排除均命中。）, @HeyResearch（2022 年建号的研究/数据基础设施平台，$HEY 已流通并已收费卖安全审计，非极早期打新。）, @playlumenfield（Cozy 像素浏览器农场游戏，2.0 已上线免费游玩，无代币/预售安排，游戏类按门槛不收。）, @farmingfungame（官号简介明示无代币、无空投、无收益承诺，属纯游戏，不符合收发条件。）, @renaissCLTB（2022 年建号、YZi Labs 加持并已上 Binance Wallet 的收藏品代币化协议，属基础设施/成熟项目，非极早期。）, @SaiyanCryptoZ（个人交易 KOL 账号（2017 年建号、5241 推），仅做二手标的评论，非项目官号，不建卡。）, @Oringold_（中文KOL/叙事解读号，非项目官号，无自有打新标的）, @UmbraPrivacy（隐私基础设施已上线运营，非极早期打新）, @amiasmg（QED投资人个人号，非项目官号）, @RGB_Pioneers（RGB生态资讯聚合媒体号，非项目官号）, @QEDInvestors（传统VC机构号，非加密打新项目）, @HumanBehindArt（零推文，无任何预告或可参与信息）, @CocoroShibaCoin（已发币上线并可在PancakeSwap买入，非极早期）, @Bakxys（LayerZero高管个人号，非项目官号）, @inkbitsv4（零推文，无任何预告或可参与信息）, @LayerZero_Labs（LayerZero 官方号，ZRO 早已上线并发币，属成熟项目，非极早期可参与打新。）, @blakecduncan（个人号（Alchemy 工程师，曾任职 ZeroDev/EF），非项目官方推特。）, @LoopScale（已上线运行的 Solana 链上信贷/借贷协议，成熟产品，非极早期且无新打新入口。）, @HalseyHuth（个人号（Moonpay/PayBox 成员），非项目官方推特。）, @PayBox（已全平台（iOS/Android/桌面/网页）上线的 AI Agent 钱包产品，成熟非极早期。）, @kleffew94（个人号（x402 联合作者，前 Coinbase/Replit），非项目官方推特。）, @HODLonAnubis（$HODL 已上线并达约 2000 万美元市值，属已发币项目，非极早期可参与。）, @AstraCoreGlobal（已上线的 Anubis 生态钱包产品，属基础设施型成熟项目，非打新标的。）, @Anubis_Labs（Anubis 生态孵化器与资本引擎，属机构/基础设施，非极早期可参与项目。）, @caleb_banister（LayerZero 联创个人号，非项目官方推特。）, @Rocket_Swap_（Anubis 生态已上线 DEX，推文均为 V2/V3 流动性功能宣传，无新币 mint/预售或开盘预告，属基础设施老项目。）, @arilitan（个人账号（前 LayerZero Labs COO），推文为个人投资感想，非项目官号且无任何发行预告。）, @omniriskio（AI 加密风险情报类媒体/工具号，推文均为行情风险科普，无代币 mint、预售或开盘预告。）, @ryanzarick（LayerZero Labs 联合创始人个人号，谈论 Zero 链后量子进度，非新项目官号且 ATLAS/Zero 已上线。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3659)：ufNext=95, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
