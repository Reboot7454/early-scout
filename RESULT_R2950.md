# RESULT R2950

- 时间：2026-12-14 13:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 29.559 -> 29.407 | spendUsdEst≈0.1380
- smartFollow: {"calls": 18, "newHits": 8, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2049 -> 2099 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=58 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=385, bytes=2847750)

## 新收录 (3 张)

- bunthebunnymeme｜bun｜@bunthebunnymeme｜台子/Meme｜focus:false｜links.x=https://x.com/bunthebunnymeme｜官号极新（12-10建号），bio直接挂pump.fun合约地址，项目仍在极早期并可持续参与交易
- whitemnstonlong｜WHITE｜@WhiteMNSTonLong｜台子/Meme｜focus:false｜links.x=https://x.com/WhiteMNSTonLong｜建号仅一天（12-13）、8条推文全部为图片预热，bio给出$WHITE与$MNST配对合约地址，属极早期可参与项目
- pqsbinscription｜PQSB Sharks｜@PQSBinscription｜台子/Meme｜focus:false｜links.x=https://x.com/PQSBinscription｜BNB Chain 抗量子 meme 发射台刚上线、board 仍为空可参与，符合 BNB 极早期发射台收录。

## 观察 / 拒绝

- watch (1): @MagnificenzaAI（仅1条“我们写了博客”推文，bio空白无定位，无法判断是否代币项目，列观察）
- reject (30): @Peenutslmao（个人交易博主账号，只发交易感悟和晒单，没有项目方或新币发行动作，不符合新建卡片条件）, @BlacklightSci（科学论文数据核查工具，无代币、无mint或发行动作，非加密打新项目）, @averlok（网络安全RL环境AI基础设施，仅1条介绍推文，无代币与可参与发行动作）, @tracecomputing（AI云安全基础设施（Sutter Hill孵化），无代币与打新动作，属基础设施类别不收）, @Karman_ind（AI散热基础设施公司，0条原创推文全为转推，无任何代币或打新线索）, @SparklingAI（交易App已正式上线运营（Telegram+Web、进行中的圣诞交易赛），非极早期打新或发币项目）, @UpscaleTrade（Web3自营交易平台已运营（累计赔付$4M+、20万交易者），成熟项目且无发币/打新动作）, @hypurrworld（Hyperliquid 3D 多人世界属游戏类，游戏不收，且非明确 Elysium 部署。）, @OpenPayTeam（Pi Network Web3 钱包应用已上线运营，属成熟产品/基础设施，非极早期打新。）, @crypto_ninjas（纯新闻科普媒体号，解读 CAS20 等标准属媒体/KOL，不收。）, @perptools（DEXTools 官方永续 DEX 已上线运营，成熟基础设施不收。）, @TheSuitedApes（2024 年成立的数字藏品/游戏化项目，已成熟运营，非极早期打新。）, @tradeparagon（Paragon 交易产品 Power Perps 已上线 Hyperliquid，成熟产品且无 Elysium 实际部署。）, @LayerZero_Labs（LayerZero 官方成熟基础设施项目，老项目不收。）, @Outcomexyz（Hyperliquid 预测市场已上线运营，成熟产品且非 Elysium 实际部署。）, @caleb_banister（LayerZero 联合创始人个人号，个人号不收。）, @entropyIO（已上线交易前端，无新代币/mint，不属极早期打新。）, @arilitan（个人账号，无项目发行或打新信息。）, @Borsa_HL（已上线交易终端，账号较老，无新代币/mint。）, @IntelTrade（Hyperliquid 数据情报工具，Private Beta，非打新。）, @amiasmg（VC 个人账号，无项目发行信息。）, @HyperliquidR（Hyperliquid 研究媒体，非打新项目。）, @QEDInvestors（老牌 VC 机构，非项目官号/打新。）, @Bakxys（LayerZero 高管个人号，无打新信息。）, @Spiko_finance（受监管链上现金平台，已成熟，非极早期打新。）, @blakecduncan（个人技术账号，无项目发行信息。）, @LoopScale（2021 年建号、已上线 Solana 借贷产品且近期处于攻击暂停/恢复公告阶段，属成熟项目非极早期打新。）, @HalseyHuth（个人号（Moonpay/PayBox 开发者），仅发 AI 工具与行业感想，无项目发行预告。）, @PayBox（4.5 万粉、产品已上线 iOS/Android/Desktop 的成熟 AI 钱包，非极早期且无发行预告。）, @newonpolsia（平台自动播报新用户的机器人式信息流，50 万条推文，非项目官号发行预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2951)：ufNext=2099, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
