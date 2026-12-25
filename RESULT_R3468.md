# RESULT R3468

- 时间：2026-12-25 12:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.765 -> 114.763 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3013 -> 3063 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=423, bytes=2991662)

## 新收录 (1 张)

- suzitrade｜suzi｜@suzitrade｜打新｜focus:false｜links.x=https://x.com/suzitrade｜官号仅 2 推、bio 明写 soon 且官网 suzi.trade 就位，属官号自发预告的极早期项目，按新门槛收录

## 观察 / 拒绝

- watch (2): @SUPERQURVE（被 Discord alpha-1 捕获，但 0 推文、无 bio、无官网，暂无可核信号，列入观察）, @arbarbhype（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极新官号（仅 4 推），bio 明确写 built on @Enter_Elysium 的套利基础设施部署，Discord alpha-1 捕获，按 Elysium 生态收录）
- reject (31): @BertOnInk（$BERT 已发币，该号是 meme 内容号，日常发梗图和拍卖玩笑，不属于新发射或可参与打新）, @Moddtcclure（Sixth Sense Labs 创始人个人号，$SENSE 已发行且已销毁，属已上线 DePIN 项目而非极早期打新）, @robpetrozzo（创始人个人号，Permanent 为实体收藏品品牌（融资、周边），无代币 mint 或预售，个人号不收）, @iqramband（Jelly Jelly 联创个人号，讨论已上线产品与个人捐款，非官号新发射）, @sco8tio（个人开发者增长与生活内容号，signaura.app 非加密发售，无 mint 或预售）, @itsgleninnit（Payward/Ink 员工个人号，只分享个人观点并称「coming soon」属口头传言，非官号确认，个人号不收）, @AnikiCrypto（日系加密内容 KOL，只发 LP、定投 BTC/黄金日常，非项目官号）, @MaestroBots（成熟多链交易机器人平台（GO盘/基础设施），2021年至今已上线运营并推出Maestro One，非极早期打新机会。）, @clanker_world（成熟Base代币发射台，已上线并部署超150万代币，非极早期仍可参与的打新机会。）, @amiasmg（QED Investors合伙人个人号，老账号，多为AI金融观点，无加密打新项目预告。）, @streetethics_（音乐/服饰厂牌与播客账号，非加密项目，无打新内容。）, @ASTX_World（加密行情快讯媒体/交易平台号，每日新闻简报，非极早期可参与项目官号。）, @RiptideMarket（Elysium上1000x杠杆永续/股票交易平台，已上线并已发行代币CA，属类perp交易平台且已发币上线，非极早期打新窗口。）, @QEDInvestors（fintech风投机构官号，发布行业报告与投资观点，非项目打新。）, @Shahin_web3（个人KOL号，替TapeOutWorld宣传$BEM，非项目官方账号（官号为@TapeOutWorld）。）, @zodl_app（成熟Zcash官方钱包，2024年上线已迭代至3.24并支持Sapling迁移，非极早期打新。）, @unseendotmoney（隐私基础设施项目，$UNSEEN已发行上线并有销毁、永续与40链跨链，属已发币上线，非极早期打新窗口。）, @Bakxys（LayerZero Labs 高管个人号，非新项目官号，ATLAS 已上线，无打新可参与。）, @dokivaxyz（代币评分/防骗查询终端，免费工具已上线，无 mint/预售或代币发行，不属打新。）, @LayerZero_Labs（LayerZero 官方号但项目成熟且 ZRO 已发币，属老项目，不收。）, @blakecduncan（Alchemy 工程师个人号，非项目官号，无代币/开盘预告。）, @kaepora（密码学家个人号，内容为研究与评论，非打新项目。）, @LoopScale（Solana 链上借贷协议，产品与代币经济已上线运行，非极早期打新。）, @HalseyHuth（Moonpay 员工个人号，PayBox 相关但账号为个人观点，非项目官号。）, @commonwarexyz（区块链基础设施开源库官号，无代币发行或 mint 预告，属基础设施不收。）, @PayBox（PayBox 是 AI Agent 钱包产品，已在 iOS、Android、桌面和 Web 多端上线，属成熟基础设施产品，不是极早期打新。）, @kleffew94（x402 作者个人号，内容为技术与行业评论，非项目官号。）, @caleb_banister（LayerZero Labs 联创个人号，ZRO 已上线多年的老项目，无任何新 mint 或参与窗口。）, @Dialectic_Group（机构投资与研究号，DeFi Bench S2 已上线且已在运行，属老项目而非极早期可参与新发。）, @arilitan（前 LayerZero Labs COO 个人号，最后一条原创推 06-10，无项目预告或参与渠道。）, @hryhorii77（个人开发者号，介绍自家 afterbook（Base 代币化股票），无官方号 mint/预售/候补预告，非极早期。）
- 404/失效 (2): @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3469)：ufNext=3063, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
