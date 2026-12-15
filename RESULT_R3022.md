# RESULT R3022

- 时间：2026-12-16 01:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 4、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 12.848 -> 12.697 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2532 -> 2582 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=396, bytes=2839030)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 背书的极早期可编程代币发射台，官号明确发视频预告 soon/ready，仍可参与，符合新收录两条门槛。）
- reject (33): @Grid_Compute（DePIN去中心化算力基础设施，官号0推文、无任何发币或开盘预告，属基础设施排除类。）, @wolfxzen（个人KOL号，仅讨论Skynet等AI/文明叙事，非项目官方账号，无打新预告。）, @attilablenesi（个人账号，发文为X/Arc等产品使用反馈，与加密打新无关。）, @brechio（个人/社区号，仅转发FomiesNFT内容，未发布自身代币或可参与窗口。）, @hedoescrypto（个人交易KOL，发公开交易笔记并挂交易所邀请码，无项目发币信号。）, @ZUBENzetss（个人分析师/KOL，转发多项目交互与积分教程，无自有发行事件。）, @0xpips_（个人号，0条原创仅转推，无任何项目或开盘信息。）, @0xZerah（个人Meme交易员带收费小群，推文为二级CA喊单，非极早期项目官号。）, @TreasureHeroes（游戏项目官号，代币已于12-15 22:00 CST上线，游戏类且不再满足极早期仍可参与。）, @plumberBill_（个人/社区号，围绕@plumbers_wtf的Meme内容，无自身发币或可参与窗口。）, @LayerZero_Labs（LayerZero 官方主体已发币 ZRO 且为成熟跨链基础设施，官方号仅 2 条推文无任何极早期打新预告，不符合新收录两条门槛。）, @QuantumCats（Taproot Wizards 系 BTC NFT 项目，2023 年创建并已发行流通，属老项目已上线，非极早期。）, @EkuboProtocol（Starknet 头部 DEX 基础设施，已成熟运营并多轮功能上线，非极早期可参与项目。）, @TokyoFuturo（已在 robinhood 链发行 CA 并有大量链上交易与发薪记录，代币已上线，非极早期可参与。）, @crypto_ninjas（研究驱动的加密新闻分析媒体号，CAS20 标签为误标；按规则纯新闻科普媒体号不收录。）, @Bitcoin_Punks_（2023 年比特币铭文 10k NFT 老项目，已发售流通且 Magic Eden 已关闭其交易，非极早期新收录。）, @hollows_nft（Ethereum NFT 项目，2023 年起已完成多阶段 mint 并流通，非极早期仍可参与项目。）, @caleb_banister（LayerZero 联合创始人个人账号，属个人号且无新项目发布，不收录。）, @bitcoinshroom（早期 Ordinals 铭文 NFT 老项目，2023-24 年已发售并二级市场流通，非极早期新收录。）, @OranguNation（2022年老NFT项目，已发币上线，非极早期打新。）, @arilitan（个人号，前LayerZero高管，非项目官号。）, @keepitKrocco（2025年老meme角色号，已发币，非极早期。）, @baltexio（已上线跨链隐私swap产品，非极早期打新。）, @hamieverse（2024年老TCG项目，已上线运营，非极早期。）, @amiasmg（个人号，QED合伙人，非项目官号。）, @CryptoWax_NxS（行情/区块资讯类账号，非项目官号，非打新。）, @QEDInvestors（VC机构号，非项目官号，非打新。）, @Bakxys（个人号，LayerZero CBO，非项目官号。）, @blakecduncan（个人号，Alchemy工程师，非项目官号。）, @TomatooKingdom（2022 年起的老 NFT 项目，多个合集已 Mint Out，仅持续推广在售合集，非极早期可参与打新。）, @LoopScale（2021 年成立的 Solana 借贷协议，主网已发币运行多年，属成熟 DeFi 基础设施而非打新标的。）, @HalseyHuth（个人账号（MoonPay/PayBox 成员），非项目官号，无任何打新/预售信息。）, @PayBox（2024 年上线、4.5 万粉丝的全平台产品，属已成熟 AI Agent 钱包基础设施，非极早期打新。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3023)：ufNext=2582, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
