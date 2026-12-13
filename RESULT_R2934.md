# RESULT R2934

- 时间：2026-12-14 05:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 32.393 -> 32.198 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1249 -> 1299 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=29 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=393, bytes=2853300)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @Lewis_burgess（推特数极低的 Founder 号仅发「Let's talk」，无项目名、官网或预告媒体，列观察）, @OrdDropz（Ordinals 发射台服务，早期但无自有代币铸造，列为观察。）, @xlayer（该账号只被第三方(@getsarf)提及；官号 0 推文、简介为空、关注 0，且与 OKX 的 X Layer 官方号(@XLayerOfficial)不同名，因此仅列入观察，不建卡。）
- reject (31): @Sikes_（上市公司 Public 的 COO 个人号，内容是传统金融与股票，非加密打新项目官号）, @Temi_eo（摄影师/NFT 玩家个人号，只是参与他人 giveaway 与 mint，非项目方官号）, @edeyow（已有产品 Zyper 的工具方个人号，谈铸造体验，无新项目极早期预告）, @j_mart（前 Coinbase 员工个人号，谈 AI 与行业观点，无打新项目）, @asiangirlintech（个人女性科技社群号，线下活动与生活内容，非加密打新官号）, @tcoratger（以太坊基金会研究员个人号，讨论 PQ 技术，非项目发射官号）, @mustafa01ali（Shopify 工程总监个人号，做 AI 小工具，与加密打新无关）, @HadickM（Dragonfly 合伙人个人号，发行业评论与安全观点，无新项目极早期预告）, @alteperfect（NFT 分析师/KOL 个人号，日常闲聊与 RARELIST 个人栏目，非项目官号）, @crypto_ninjas（加密新闻媒体号，只做CAS20标准科普解读报道，无自有可参与项目）, @caleb_banister（LayerZero联合创始人个人号，项目早已上线发币，非极早期打新）, @arilitan（前LayerZero COO个人号，仅转推、无任何发行预告）, @amiasmg（QED Investors合伙人个人号，无项目发行行为）, @QEDInvestors（老牌VC机构官方号，只发行业报告与活动，无打新项目）, @Bakxys（LayerZero CBO个人号，ATLAS已正式上线，非极早期可参与）, @LayerZero_Labs（LayerZero官方号但项目早已发币上线，仅两条推文且为二级市场增持公告）, @blakecduncan（Alchemy工程师个人号，基础设施从业者，无发行预告）, @LoopScale（Solana借贷协议已长期运营并有存款产品，属老项目非极早期）, @HalseyHuth（MoonPay/PayBox团队成员个人号，产品已上线，无发行预告）, @PayBox（已上线的 AI Agent 钱包/支付产品，无新代币铸造或预售，属成熟基础设施。）, @newonpolsia（AI 产品公告机器人式刷屏，无加密代币或铸造，不算打新。）, @omniriskio（AI 链上风险分析类基础设施，无代币/铸造，非打新。）, @ryanzarick（LayerZero 联创个人号，非项目官号，且 LayerZero 已是大项目。）, @EkuboProtocol（Starknet 上成熟 AMM/DEX，已长期运行，非早期打新。）, @SteakhouseFi（机构级金库/资管服务，成熟运营，非早期发币项目。）, @reservoir_xyz（多链收益金库产品已运行数月，非极早期新发币项目。）, @pecunfinance（$PEN 已上线交易并发币，属已上线项目，非极早期。）, @rgXser（艺术家个人号，仅发表观点与铭文安全讨论，无项目发币。）, @FantasyWhales（这是纯 AI 行情播报机器人，推文量 16396 条；自身没有项目，不发行代币，也无可参与的打新环节，因此不属于新收录范围。）, @perptools（DEXTools 官方的永续合约 DEX 已经上线运营，并推出 0 手续费现货和推荐返佣；它不是极早期项目，也没有 mint 或打新可参与。）, @zh（这是个人开发者账号，主要分享自己编写的 CLI 钱包和 AI 工具代码；它既不是项目官方账号，也不是可参与的极早期发行项目。）
- 404/失效 (2): @marygooneratne, @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2935)：ufNext=1299, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
