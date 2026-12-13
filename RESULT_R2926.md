# RESULT R2926

- 时间：2026-12-14 01:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 133（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 33.76 -> 33.618 | spendUsdEst≈0.1310
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 849 -> 899 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2850128)

## 新收录 (2 张)

- gimbalexchange｜Gimbal｜@gimbalexchange｜台子/Meme｜focus:false｜links.x=https://x.com/gimbalexchange｜Solana原生做市发射台，账号7天新，自定义交易对刚上线，仍可参与且极早期。
- courdotfun｜COUR｜@courdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/courdotfun｜Elysium 上的极早期发射台，官号宣布 12-14 已正式上线并可持续发币参与，属仍可参与的台子

## 观察 / 拒绝

- watch (2): @meconemarkets（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号设有VIP waitlist入口，并发布“Very soon”预告，属早期仍可参与，符合收录标准。）, @outrun_market（Solana 极早期账号(粉20/发帖6)但官号零原创仅转推、无任何预告或钟点，未发声先进观察。）
- reject (30): @HoodRichies（个人KOL号，只是推广他人Perps Squad NFT抽奖，不是项目官方账号。）, @TelcoinTAO（Telcoin生态协会运营号，老项目，只发会议和科普，没有早期打新。）, @lanceyyan（个人号，AI对齐研究者，没有项目方发行信息。）, @Temi_eo（个人摄影师号，转发和参与他人NFT mint，不是项目官方账号。）, @edeyow（个人号，ZyperLabs/MintedNFTs成员，只做产品和mint复盘。）, @lockstep_eth（产品已上线，且有vault在运行，属于已落地收益产品，不是早期打新。）, @quotemarkets（24/7 prime broker产品已上线，功能面向alpha用户开放，不是早期打新。）, @nazarius_amb（个人KOL号，只做链上期权播客和科普，没有项目发行。）, @abliondotai（AI 推理模型产品号，只有 MCP/GitHub 功能更新，无代币、无 mint 或 waitlist 预告，属基础设施而非打新）, @LayerZero_Labs（LayerZero 官方机构号，仅发布 1000 万美元 ZRO 回购公告，非新项目、无任何可参与发行）, @crypto_ninjas（加密新闻资讯媒体，主要是 CAS20、量子安全等科普解读，按规则媒体或 KOL 号不收）, @Zeustrade_XYZ（Elysium 上的永续合约 DEX，$ZEUS 已于 12-13 正式上线并有合约地址，属已发币上线的 perp 类，硬排除）, @trade_nyx（$NYX 已在 Montra 上线交易，Phase1 产品已 live，非未开盘极早期，且私密 perp 属硬排除类）, @caleb_banister（LayerZero 联创的个人账号，只发日常推文，非项目官号）, @CrawlScan_（持币工具类项目，$CrawlScan 已上线并在 Robinhood/Elysium 多链运行，属已发币工具而非极早期打新）, @arilitan（前 LayerZero COO 的个人账号，几乎全是转发，无项目发行内容）, @PaprElysium（Elysium 上的 1000x 合成永续 DEX，已产生 3180 万美元成交并发行积分与代币地址，属硬排除的 perp 类且已上线）, @elyscope_ai（$ESCOPE 已发币并持续回购销毁，终端/信号产品已上线运营，不属可参与的打新窗口。）, @amiasmg（个人账号（QED 合伙人），非项目官号，无任何打新动作。）, @drjingle（个人 KOL/讲师账号，讨论 Ordinals 与 Canton，非项目官号。）, @ArcaIndex（$ARCA 已发币，RWA Index 与 vault 已运行并有回购销毁，非打新窗口。）, @QEDInvestors（风险投资机构官号，发布行业报告与活动，非可参与打新项目。）, @Sonar_Trade（2024 年创建的自动化交易平台已上线运营，属老项目/交易基础设施，非打新。）, @Bakxys（个人账号（LayerZero Labs CBO），非项目官号，无打新动作。）, @unseendotmoney（$UNSEEN 已发币，治理层与交易产品已上线并有成交量，非打新窗口。）, @blakecduncan（个人账号（alchemy 开发者），讨论加密/政策，非项目官号。）, @Stonkscopeonely（$SS 已发币并上线（CA 已公布），代币化股票工具已运行，非打新窗口。）, @hamieverse（TCG 卡牌游戏/IP 特许经营，已上线并有赛事与周边，属游戏类且非极早期打新项目，不收。）, @selfxyz（隐私身份/ZK proof 基础设施，用户与客户规模大，属基础设施且非极早期打新。）, @LoopScale（成熟 DeFi 订单簿借贷协议，此前已遭攻击并恢复运营，非极早期打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2927)：ufNext=899, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
