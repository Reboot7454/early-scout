# RESULT R3138

- 时间：2026-12-18 12:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 134.295 -> 134.144 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2098 -> 2148 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=428, bytes=2925388)

## 新收录 (2 张)

- sentielxyz｜Sentiel｜@sentielxyz｜台子/Meme｜focus:false｜links.x=https://x.com/sentielxyz｜12-18 成立的极早期 Solana 发射台官号（47 粉/23 推），量子金库与 Pay the Caller 刚上线，现在即可发币参与。
- quiverstudio｜Quiver｜@quiverstudio｜台子/Meme｜focus:false｜links.x=https://x.com/quiverstudio｜12-16 新建的 Robinhood Chain 发射台官号（22 粉/6 推），已发实盘击中靶盘视频与 V2，仍可从工作室发币，属极早期可参与。

## 观察 / 拒绝

- watch (2): @variance_xyz（自称 Gambling 2.0 区块链且有官网，但 0 推文、无任何预告或参与入口，暂列观察。）, @orisondev（有官网 orison.dev 且 bio 指向 @OrisonLabs，但 0 推文、无预告或参与入口，暂列观察。）
- reject (30): @GIFTYMemeCoin（已发币上线（Solana CA 已公布、DEX Screener 已更新），非极早期可参与项目。）, @SouvToyDrive（$TOYS 代币已上线并可在 souvenir.gg 交易，属已发币项目。）, @RiolaAdri58499（个人号，内容为生活分享，无项目或打新信息。）, @nftsupply（无任何推文、无官网、无项目定位，无法判断为极早期项目。）, @boboboro_roboto（0 推文、无官网、无 bio，无任何项目定位或预告。）, @falcosc（硬件产品 MOA（AI 耳后贴片）预售，非加密打新项目。）, @Taitdoe（个人号，内容为社区大使与产品概念讨论，无项目打新信息。）, @ivanidze404（个人号，内容为生活分享与 AI 讨论，无项目打新信息。）, @RamsesExchange（2022 年起运营的多链 DEX，Epoch 56 数据、xRAM 投票等常态化发布，成熟上线项目，不属极早期可参与。）, @perptools（DEXTools 官方永续 DEX，已上线并接入 LayerZero ATLAS、进入 Season 2 积分，属成熟项目。）, @crypto_ninjas（研究型加密新闻媒体号，只发行业资讯与安全报告解读，非项目官号、不可参与。）, @LayerZero_Labs（LayerZero 官方主体号，ZRO 早已发币且项目成熟，仅发财库增持公告，不属极早期。）, @xploralx（Mine-to-Earn 应用与 $XPLX 已在 Raydium LaunchLab 完成 150 SOL 联合曲线并上线，属已发币上线。）, @caleb_banister（LayerZero 联合创始人个人号，内容为日常随笔与转推，个人号一律不收。）, @DogiDrc20（2023 年起的 DRC20 老项目，$DOGI 早已流通，当前内容为 DAO 维护与持仓安抚，非极早期。）, @DEFADE_（已运营数月的多链扫描器/信号工具，Signals 上线两周且总推文 3500+，非极早期可参与项目。）, @arilitan（LayerZero 前 COO 的个人号，只转发和闲聊，没有新项目或开盘线索，属个人号不收。）, @amiasmg（QED Investors 合伙人的个人VC号，只聊 fintech 观点，没有打新标的。）, @QEDInvestors（老牌 fintech 风投机构官方号，只发行业报告，不是早期打新项目。）, @Bakxys（LayerZero CBO 个人号，只是 ATLAS 上线宣传，ATLAS 已上线非极早期。）, @blakecduncan（Alchemy 工程师个人号，只讨论密码学与 infra 技术，无项目预告。）, @LoopScale（已上线的 Solana 借贷协议，36K 粉、产品运行中，属老项目上线态。）, @HalseyHuth（Moonpay/PayBox 成员的个人号，多为转发与招聘推荐，无项目预告。）, @PayBox（已上线多端产品（45K 粉，iOS/Android 可用），非极早期项目，也无开盘事件。）, @ApyPulsePro（DeFi 收益率数据/科普内容号，纯行情解读，无项目方身份。）, @omniriskio（加密风险情报内容号，推文均为概念性营销文案，无产品上线或开盘信息。）, @OrdDropz（成熟 Ordinals 发射台，运营超一年且最新原创仅转发他人拍卖，无本轮新发射或参与窗口，不属极早期项目。）, @conduitxyz（企业级区块链基础设施服务商，2022 年成立且客户成熟，非打新项目且不属极早期。）, @envio_indexer（区块链索引与数据 API 基础设施，2023 年成立且产品成熟，非极早期打新项目。）, @ryanzarick（LayerZero 联合创始人个人号，讨论 ATLAS/Zero 后量子路线，个人号且项目已上线不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3139)：ufNext=2148, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
