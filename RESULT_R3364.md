# RESULT R3364

- 时间：2026-12-23 05:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.394 -> 116.387 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 930 -> 980 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2883281)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @botduel（12-21 新建、2 粉丝、0 推文，虽在 Discord #alpha-1 被抓到且有官网，但官号自己未发任何预告，无法确认仍可参与，列观察。）, @unique_yeesha（个人KOL号12-21配图剧透新作「THE LAST HEIRESS」coming soon，但为个人号非项目官号，无 mint/白名单/钟点与参与入口，先列观察不建卡。）
- reject (32): @0xAlee_9（个人艺术家/KOL号，自推 memecoin $LEO 且已开 pair 交易，非项目官号、非未开盘打新。）, @SoliXBT（个人开发者号，内容为给 @teneo_protocol、@Velvet_Capital 等第三方导流，不是项目自己的官方推特。）, @null403protocol（Solana 上 AI agent 授权基础设施，产品已发版且代币已在 pump 上线，属基础设施+已发币上线。）, @IamSonnyPhiri（个人号，仅讨论并自行部署 LitVM 生态代币，非项目官方推特。）, @RicpBkk（个人创始人号，公开记录 RustMine 开发日常，无 mint、白名单或参与窗口。）, @moonxfi（$MNX 已于 12-23 在 Base/bankrbot 上线交易（Day 1），属已发币上线，不是未开盘打新。）, @rushb_game（浏览器游戏（Play Win Earn），且 $RushB 代币已上线流通，属游戏+已发币上线。）, @dev0xx_（个人 dev/quant 号，讨论 AI、agent UX 与感悟，无项目官宣或参与窗口。）, @deepenfi（$DEEPEN 已于 12-23 在 Ink 上线并开池交易，属 DeFi 基础设施+已发币上线。）, @amiasmg（QED风投合伙人个人号，近半年内容均为金融科技/AI投资评论与转推，无早期加密项目、无 mint/白名单/参与入口。）, @100（品牌/观点账号，发布营销哲学、AI溯源与内容可信度观点，官网 hun.do 未见代币、mint、积分或白名单等可参与入口。）, @QEDInvestors（传统金融科技风险投资机构官号，发布行业报告与IPO数据，与加密早期打新、空投、mint 无关。）, @blaack_mambaa（Web3游戏增长/推广顾问KOL号，内容为付费推广与第三方游戏点评（Misfit Galaxy、The Crypt等），非项目官号且无自有可参与发行。）, @Bakxys（LayerZero Labs CBO 个人号，推文谈 ATLAS 与 ZRO 等已上线成熟业务，属已发币老项目，非极早期可参与标的。）, @Testnetly（测试网教程聚合工具/媒体站，每日整理第三方测试网指南，无自有代币、积分或白名单发行入口。）, @LayerZero_Labs（LayerZero 官方号，$ZRO 已发币上线，仅2条推文为增持公告，属成熟项目不属极早期。）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊基础设施、AA 与 AI 开发评论，无项目发行或空投参与线索。）, @Peplord（PulseChain/HEX 生态行情资讯与Meme KOL号，做数据播报与社区话题，非极早期发行项目。）, @CrusherHODL（PulseChain 个人 KOL/分析师号，26k 推文老号，无项目首发或可参与阶段，非打新对象。）, @QRLedger（量子抗性 Ledger 老项目（2017 年建号，$QRL 已流通多年），非极早期可参与打新。）, @LoopScale（Solana 订单簿借贷协议，成熟产品且多次大额 TVL 新闻，属老项目非极早期。）, @HalseyHuth（个人号（Moonpay/PayBox 员工、前 VC），非项目官号，无任何早期可参与发售。）, @bittensor（Bittensor（$TAO）老牌 AI 公链，本号仅转推无原创，属成熟项目非极早期。）, @LibertySwapFi（PulseChain DEX/Launchpad 老台子，$DEX/$PCOCK 已流通，官方仅推已上线功能，不属极早期可参与打新。）, @PayBox（PayBox 已是 Moonpay 体系上架 iOS/Android/Web 的成熟产品，代币与参与窗口均无，非极早期打新。）, @kleffew94（x402 白皮书作者个人号，非项目官号，未发布任何可参与早期发售。）, @PQabelian（Abelian 量子抗性隐私公链，$ABEL 主网早已上线，官方内容为科普与钱包教程，属老项目。）, @QANplatform（QANplatform 2019 年即成立的量子抗性 L1，主网/代币已存在，当前仅测试网维护与审计进度，非极早期。）, @caleb_banister（LayerZero Labs 联合创始人个人号，发帖为闲聊与转推，非新项目官号，无任何新发行/可参与入口。）, @cellframenet（2018 年老项目，节点 5.8 稳定版发布属常规版本维护，代币已流通，非极早期、无新发行可参与。）, @arilitan（LayerZero 前 COO 的个人生活号，原创极少且为生活调侃/投资感想，无项目官方预告。）, @quranium_org（2024 年即存在、代币已上线的抗量子 L1，推文全为「大迁移」营销与新闻表态，无新 mint/预售，不属极早期。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3365)：ufNext=980, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
