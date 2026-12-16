# RESULT R3060

- 时间：2026-12-16 21:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 148.974 -> 148.808 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1315 -> 1365 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=73 nonNft=65 | keywordSentToDs=24 | nonKwSentToDs=8 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=409, bytes=2869054)

## 新收录 (2 张)

- genesispixels｜Genesis Pixels｜@GenesisPixels｜打新｜focus:false｜links.x=https://x.com/GenesisPixels｜官号自述元旦 mint（4,000 供应、0.018 SOL），极早期且仍可参与，收录
- listpadlaunch｜Listpad Launchpad｜@ListpadLaunch｜台子/Meme｜focus:false｜links.x=https://x.com/ListpadLaunch｜BNB 等链极早期无代码发射台，官号活跃且仍可参与发币，按发射台收录

## 观察 / 拒绝

- watch (4): @metastreamsio（官号零推文，仅 Discord alpha-1 线索与官网定位，无可参与动作，列观察）, @timegpt_io（极早期加密时序预测 AI 官号称 API soon，但无代币/mint/白名单等参与机制，先列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS背书的极早期可编程发射台，官号极早期且连发视频预告、社区已开放可参与）, @RainBridge_X（BTC 生态 RGB 跨链桥官号极早期（7 条推文、粉 273），测试网已跑通但无代币/参与方式，属基础设施暂列观察。）
- reject (26): @ross_dallbricht（个人号且为已运营多年的 NFT/频道项目，非新打新标的）, @marco_derossi（AI 决策模型公司 CEO 个人号，与加密打新无关）, @DicksonLau2（AI 资讯整理型个人/KOL 号，非项目官号）, @yfazar22（印尼个人生活/视频创作者号，与加密项目无关）, @smolemaru（知名艺术家个人号，已发币老项目，非新打新标的）, @SpiderPool_com（成熟矿池运营方（约 8% 全网算力、NYSE 合并），老项目基础设施）, @crypto_ninjas（加密新闻研究媒体号，日更市场新闻与解读，非项目官方打新主体）, @MetaDAOProject（2023年成立的成熟Solana募资台，已发币并多次完成ICO，非极早期）, @InterLinkDropsX（第三方推广/KOL号，内容为推介其他挖矿项目并带邀请链接，非项目自身官方推特）, @EvoLinkAi（AI模型API聚合平台，虽有API waitlist但属基础设施无代币打新）, @Dog_Planet_ERC（2021年老项目，DPC/DPS已上线挖矿与NFT，非极早期且无新打新窗口）, @nomorelabs（Ordinals艺术集体，新合集launch已推迟至明年，非极早期且无参与窗口）, @repponet（REPPO代币已在Base上线并做回购，ARR与节点奖励成熟，非极早期）, @perptools（DEXTools官方perp DEX已上线并跑Season 2积分活动，非极早期打新）, @LayerZero_Labs（LayerZero Labs公司号，仅2条推文为ZRO持仓公告，成熟项目无打新）, @caleb_banister（LayerZero 联合创始人个人号，ZRO 早已上线，非极早期可参与项目。）, @arilitan（LayerZero 前 COO 个人号，现为奶爸/遛狗人自述，无早期项目可参与。）, @amiasmg（QED 合伙人个人号，内容为 fintech/AI 观点，非项目官号。）, @QEDInvestors（风险投资机构官号，内容为行业报告与播客，非打新项目。）, @Bakxys（LayerZero CBO 个人号，ATLAS 已正式上线，非极早期。）, @blakecduncan（Alchemy 工程师个人号，内容为基础设施与后量子讨论，非打新。）, @LoopScale（Solana 借贷协议已上线运营多年，经历攻击/暂停事件，非极早期项目。）, @HalseyHuth（Moonpay/PayBox 建设者个人号，内容为招聘与观点，非项目官号。）, @PayBox（PayBox 产品已在 iOS/Android/桌面/Web 上线，4.5 万粉，非极早期可参与。）, @omniriskio（AI加密风险情报分析账号，推文全为巨鲸/流动性行为解读，无代币发行、mint或官号预告，且属基础设施类，不收。）, @f2pool（2013年起运营的成熟矿池，无新代币/mint或早期参与窗口，属已上线老项目，不收。）
- 404/失效 (2): @lilykumaS2, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3061)：ufNext=1365, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
