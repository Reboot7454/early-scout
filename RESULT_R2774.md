# RESULT R2774

- 时间：2026-12-10 21:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 19.016 -> 18.865 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2600 -> 2650 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=9 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=460, bytes=3562128)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @XClearDex（官方号极早期（12-05 建号），多资产永续 DEX 主网 12.12 将上线，属产品平台非代币打新，列观察。）, @HeronMarkets（Elysium/Hyperliquid 上的 HIP-3/4 互换市场产品，极早期但仍属交易产品非代币打新，列观察。）
- reject (31): @noahtrador（个人 NFT 策展号，非项目官号，只转述他人 mint，不建卡。）, @rdbotato（创始人个人号，Argus 已上线迁移、代币流通，非极早期打新。）, @Kikispams（个人艺术/CM 号，仅在发别人的 WL 抽奖，非项目官号。）, @RiserFastBot（RISE 链 TG 交易机器人，$RISERBOT 已发币上线，非极早期。）, @NTE1928（个人交易员号，发 fomo 战绩与持仓分析，非项目官号。）, @EnclausPrivate（AI 代理合约安全/漏洞竞赛基础设施，已上线运行，非打新项目。）, @UNCOMMONGOODS01（比特币 Runes 0 号老项目，抛光进度与行情播报，早已上线。）, @oppydoteth（个人开发者号，发观点与自建看板，无项目发行预告。）, @fossilabs（Gnoland 上 HISTORIA/GEMMORIA 老项目，最近无新 mint 预告。）, @perpdotcity（Arbitrum 永续台子已上线并有审计/合约迁移，属台子非打新。）, @LayerZero_Labs（LayerZero 官方老号，ZRO 已发行上线多年，非极早期打新。）, @Nodemonkes（2023 年 Ordinals 老牌 10k 项目，早已上线交易，非早期。）, @trade_nyx（$NYX 已在 Elysium 上线并交易，属已发币项目，非早期打新。）, @caleb_banister（LayerZero 联创个人号，非项目官号，不收。）, @arilitan（前 LayerZero COO 个人号，非项目官号。）, @basemintlaunch（Base 上已上线的 fair launch 发射台，属基础设施且已运营，不收。）, @RootwalletHQ（Solana 自托管钱包，12-01 已正式上线，属基础设施非打新。）, @amiasmg（QED 投资合伙人个人号，非项目打新。）, @lamportbtc（项目已发币并持续燃烧，错过极早期参与窗口。）, @QEDInvestors（老牌风投机构官号，非打新项目官号。）, @Bakxys（LayerZero高管个人号，非项目官号。）, @blakecduncan（Alchemy工程师个人号，讨论技术与政策，非项目官号。）, @LoopScale（已上线老项目，当前无新mint或预售。）, @HalseyHuth（PayBox建设者个人号，非项目官号。）, @PayBox（产品已上线，面向AI agent的钱包，非极早期打新。）, @ryanzarick（LayerZero联合创始人兼CTO个人号，非项目官号。）, @Quantixfinance（已有代币与空投历史，属于老项目，非极早期打新。）, @Evolution_DAO（VC/OTC基金账号，非具体项目官号，无明确mint或预售。）, @oddiyana_vc（VC投资机构，非极早期打新项目。）, @OrdDropz（Ordinals平台已运营，非极早期新项目。）, @AveaiGlobal（成熟链上数据平台，非极早期打新项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2775)：ufNext=2650, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
