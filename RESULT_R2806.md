# RESULT R2806

- 时间：2026-12-11 12:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 14.565 -> 14.416 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1083 -> 1133 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=408, bytes=3223360)

## 新收录 (2 张)

- lumabuilds｜Luma｜@LumaBuilds_｜台子/Meme｜focus:false｜links.x=https://x.com/LumaBuilds_｜项目于2026-12-05创建，官方推特和官网都在，是Solana上极早期社区项目，并有持续预告，仍可通过Telegram参与。
- pqchainhq｜PQChain｜@PQChainHQ｜挖矿｜focus:false｜links.x=https://x.com/PQChainHQ｜官方号公告公开测试网已开放外部CPU挖矿并招募首批10名矿工，属极早期、仍可参与的PoW链项目。

## 观察 / 拒绝

- watch (2): @undrvalued（这是 2026 年 8 月新开的极小号，推文数为 0，简介中挂有 fomo.family 邀请链接，但没有官号发布、没有预告、也没有可以确认的项目，因此暂时列入观察。）, @OrdDropz（Ordinals发射台/市场，官号近期无明确新mint或开盘预告，暂列观察。）
- reject (30): @Gambla100x（这是个人账号，只发布日常梗和 Solana 地址，既没有官号预告，也没有官网，更没有可参与的项目。）, @l_sanXo（这是转推型账号，唯一一条原创推文只是替已上线的 $OREY 代币做推销，并不是项目官号。）, @longwoodlabs（这是 2022 年就成立的 Game-Fi 工作室老项目，近期官号只有转推，没有新的发行预告，而且游戏类项目不收。）, @YabThem（这是个人网红账号，内容为涨粉和广告位叫卖，没有项目官方属性。）, @AeoriDewa（这是转推型个人号，原创只留下一条「great project」，不构成项目官方预告。）, @jessicawu（她是 AI 企业流程自动化公司 Sola 的联合创始人，讨论的是产品迭代，不是链上打新项目。）, @zhygis（这是个人开发者账号，只讨论 AI agent 与工作流工具，没有项目发行信号。）, @kellyjgreer（她来自 Crucible Capital，做的是算力与电力投资评论，属于传统与加密混合的基金个人号，没有项目预售。）, @taylormalfitano（他是 Broadwaters 创始人，发布 AI 与能源研究报告，账号 2026 年新开，但内容属于研究付费引流，不是加密打新。）, @LayerZero_Labs（ZRO已发币上线且为主线项目，不是极早期打新标的，且账号仅2条推、无参与入口。）, @Dogepay_DRC20（DRC-20代币$DPAY与交易市场2023年即上线，属已发币老项目，非极早期。）, @FireblocksHQ（机构级基础设施公司，2019年起运营，属基础设施老项目，不收。）, @AFSAFETY（美国空军安全中心官方账号，与加密打新完全无关。）, @BitcoinPuppets（2022年起的BTC NFT老项目社区号，已上线交易，非极早期。）, @caleb_banister（LayerZero联合创始人个人账号，按规则个人号不收。）, @arilitan（前LayerZero COO个人账号，无项目方主体，个人号不收。）, @amiasmg（QED Investors合伙人个人账号，属投资机构个人号，不收。）, @QEDInvestors（2016 年成立的老牌 fintech 风投，本身不发币、无任何打新或 mint 预告，属机构号。）, @Bakxys（LayerZero Labs CBO 的个人号，非项目官号，ATLAS 已上线非极早期。）, @blakecduncan（Alchemy 工程师个人号，讨论后量子与政策，无项目发行或参与入口。）, @LoopScale（Solana 上已上线并遭攻击后恢复的借贷协议，非极早期，也无新 mint 预告。）, @HalseyHuth（PayBox 成员个人号，属个人账号，不建卡。）, @PayBox（已上线 iOS/Android/Web 的成熟产品，4.5 万粉，无 mint 或极早期参与窗口。）, @newonpolsia（Polsia 平台的机器人式新用户播报流，非项目官号，也无 mint 或参与入口。）, @flarememecoins（Flare 链上 meme 币数据核查/浏览器，属数据工具而非打新项目。）, @omniriskio（AI 风控数据/情报工具，非打新项目，且无任何发行或参与入口。）, @ryanzarick（LayerZero 联创兼 CTO 个人号，Zero/ATLAS 已上线，非极早期可参与项目。）, @wheretogow（个人加密交易KOL，讨论Elysium生态meme，非项目官号，不符合收录门槛。）, @SteakhouseFi（成熟机构级稳定币DeFi策展项目，2022年成立老项目，无新发行或早期参与窗口。）, @reservoir_xyz（收益金库协议已运行多月，属成熟DeFi项目，无新发行或早期参与窗口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2807)：ufNext=1133, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
