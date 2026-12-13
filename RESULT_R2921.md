# RESULT R2921

- 时间：2026-12-13 23:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 34.745 -> 34.598 | spendUsdEst≈0.1350
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 599 -> 649 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=390, bytes=2848266)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @outrun_market（官方号极早期(20粉/6推)但0条原创仅有转推，官号自身尚未发声预告，暂列观察。）
- reject (33): @JetJadeja（这是个人创始人账号，推文只在推广自建的 tiny.xyz 交易应用，没有代币发行或打新公告，也不是项目官方号。）, @HoodRichies（这是 KOL 个人号，只转发 @perpsonx 抽奖和 Robinhood NFT 二级推广，不是任何项目的官方账号。）, @TelcoinTAO（这是 Telcoin 协会官方号，但 Telcoin 是 2017 年以来的老项目，不符合极早期打新条件。）, @lanceyyan（这是个人 AI 研究员的观点号，讨论对齐与模型，没有任何项目发射或打新预告。）, @Temi_eo（这是摄影师个人号，参与 @perpsonx 抽奖和二级传播，既不是项目官方号，也没有第一手打新预告。）, @edeyow（这是个人号，也是 ZyperLabs 成员；内容只是对他人 NFT mint 的复盘和调侃，不是项目官方账号。）, @dquinton__（这是个人随笔和交易观点号，没有任何项目官方预告或仍可参与的极早期发行。）, @Hassan_NY（这是 Coinbase 新加坡高管的个人号，属于老机构，不是极早期项目官方号。）, @0xTaker（这是做市商个人号，内容以转推为主，没有新项目官方预告，也没有仍可参与的极早期发行。）, @deLeyritzluc（这是 VC 合伙人的个人号，讨论基金与观点，不是项目官方推特，也没有极早期可参与发行。）, @abliondotai（AI模型/聊天产品，非打新项目，无代币发行或mint预告）, @hamieverse（已上线TCG游戏IP，非极早期打新，无mint/预售预告）, @MynerBtcMining（已在Raydium发币上线的挖矿项目，非极早期打新）, @crypto_ninjas（新闻资讯媒体号，非项目官号，不收）, @Zeustrade_XYZ（Elysium上perpme类永续合约产品，硬排除）, @lab（唱片公司音乐账号，与加密无关，撞名LAB）, @selfxyz（身份验证基础设施，已有大量用户，非极早期打新）, @SaxAi_io（已发币SXX的挖矿项目，非极早期，营销拉人头）, @trade_nyx（Elysium上隐私DeFi产品，已发币上线，非极早期）, @newonpolsia（AI生成各类商业项目公告的聚合号，非加密打新项目）, @drjingle（个人研究员/KOL 账号，非项目官号，无打新标的。）, @CrawlScan_（代币扫描工具类基础设施，$CrawlScan 已发币上线并开放持有者分级，非极早期打新。）, @AbsurdbunnyABSB（合约已部署的Meme/DeFi代币，且时间线多为BTC新闻聚合，非极早期可参与打新。）, @staking（个人账号且0推文无简介，无项目信息。）, @NoosProtocol（已运营的AI Agent结算层，NOOS代币在主网持续排放与销毁，属老项目/基础设施，非极早期打新。）, @PaprElysium（Elysium上的合成永续合约项目(perp类)已上线交易并有成交量，规则硬排除。）, @Albertardira_（个人KOL体验号，内容为GIWA测试网体验与教程，非项目官号。）, @elyscope_ai（Elysium上AI扫描工具，$ESCOPE代币已上线并持续回购销毁，属工具/基础设施，非极早期打新。）, @ArcaIndex（Elysium上RWA指数项目，$ARCA代币已上线并销毁、vault运行中，非极早期打新。）, @Sonar_Trade（已上线运营的自动化交易平台，非极早期打新，且无官号新预告）, @unseendotmoney（已发币上线并有治理与交易量，非极早期）, @usepalantis（已部署主网并发币上线，非极早期）, @Stonkscopeonely（$SS 已发币上线交易，非极早期可参与）
- 404/失效 (2): @events, @nft
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2922)：ufNext=649, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
