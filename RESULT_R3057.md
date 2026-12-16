# RESULT R3057

- 时间：2026-12-16 19:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 149.551 -> 149.389 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1165 -> 1215 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=4 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=409, bytes=2868208)

## 新收录 (5 张)

- katononkaspa｜Katon｜@KatonOnKaspa｜台子/Meme｜focus:false｜links.x=https://x.com/KatonOnKaspa｜Kaspa L1上的公平发射台与DEX，测试网已开放并有101个代币发射，属极早期可参与项目。
- dagger-trade｜Dagger Trade (DagDex)｜@Dagger_Trade｜打新｜focus:false｜links.x=https://x.com/Dagger_Trade｜这是 Kaspa L1 公平发射台的早期官方账号：私有测试已开始，公开测试网将于 2027 年 1 月 1 日 09:00 GMT 开放，Season 1 积分早期通道已开，仍可参与。
- rizuki-nft｜Rizuki｜@Rizuki_NFT｜打新｜focus:false｜links.x=https://x.com/Rizuki_NFT｜这是 RISE 生态 PFP 合集官方账号，已开放 WL 申请并预告 RIZUKI soon，仍处于可参与的白名单阶段。
- blinktrade｜blink｜@blinktrade｜台子/Meme｜focus:false｜links.x=https://x.com/blinktrade｜官方账号宣布 waitlist 已开放，且测试网本周四开启，配有视频预热，处于极早期可参与阶段。
- deltavnetwork｜DeltaV｜@DeltaVnetwork｜挖矿｜focus:false｜links.x=https://x.com/DeltaVnetwork｜官号12-14新建仅3推，官宣后量子PoW L1公测网已上线、手机PoW挖矿与浏览器入口就绪并预告创世倒计时，属极早期且仍可参与。

## 观察 / 拒绝

- watch (3): @metastreamsio（官号注册极早但零推文，仅简介定位链上金融可编程层，暂无可参与发射信息，先观察。）, @tollylabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号发布基于RGB的Bitcoin原生发射台与交易市场，signet已上线仍可参与，属极早期发射台。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 DogeOS 生态极早期代币发射台官方账号：23 条推文、14 个正在关注，官宣 PAWUP 已就绪并开放创建与交易，仍在 Chikyū 测试网可参与。）
- reject (20): @smolemaru（个人艺术家账号，围绕已有NFT/代币与日常互动，非新项目官方发射号。）, @idea6688（个人Web3观察站/KOL账号，内容为行情与协议观点，非项目官方号。）, @linsajiao（个人天使投资人账号，内容为生活与时评，无项目发射信息。）, @Cedar_0x（个人AI×Web3 Builder账号，内容为个人参赛与体验，非项目官方发射号。）, @RGB_Bitcoin（RGB协议官方资讯枢纽号，属成熟基础设施，非极早期发射项目。）, @crypto_ninjas（加密新闻与研究媒体账号，纯资讯解读，按规则媒体号不收录。）, @MetaDAOProject（Solana上成熟的募资/治理平台，已上线运营多年并有代币，不属极早期项目。）, @KayumSheer（这是个人内容创作者账号，不是项目官方数字身份，没有项目自身发行的代币，也没有用户仍可参与的打新动作。）, @SaxAi_io（这是 2024 年起已上线运行的手机挖矿平台，并非极早期；BEP-20 迁移只是把存量 SXX 代币上链，且存款返利拉新模式风险高。）, @useautonomo（自有 $AUTONOMO 已发币上线，项目已运行到 Day 48 并有实际代币发放，属于已上线项目，不符合极早期门槛。）, @Dog_Planet_ERC（这是自 2021 年起的老牌多链 NFT/铭文项目，DPC/DPS 已在 Base 流通，可挖矿也可在游戏中使用，不属于极早期打新。）, @nomorelabs（这是 2023 年起的链上艺术团体，新系列 Comrades of the Hood 已推迟到明年，当前没有可参与窗口，也不属于极早期。）, @SaimunSiam03（这是个人 KOL 账号，也是 BEM 持币者，只转发并长篇喊单 TapeOut/BEM，不是项目官方账号。）, @baltexio（隐私跨链兑换聚合器已上线运行并开通个人账户与返佣，属已开门营业的成熟产品，非极早期可参与打新。）, @repponet（代币已在Base上线并持续回购销毁、Eval API已报ARR，属已发币上线的成熟项目。）, @perptools（DEXTools官方永续合约DEX已在多链上线并进入Season 2积分运营，非极早期新项目。）, @Satflow（2023年起运营的Ordinals头部市场，现货与借贷已全量上线并有历史奖励发放，属老项目。）, @lev_satsea（为SatSea创始人个人号而非项目官号，且SatSea主网已上线交易两周有余，属个人号与已上线项目。）, @RGBMap_（RGB资产注册与数据可用性基础设施，官号仅发观点与文章，无任何测试网、白名单或发行参与入口。）, @kaleidoswap（比特币层跨链兑换基础设施，扩展v0.4.0与SDK已发布、主网进入收尾，属基础设施且已有成熟产品，无早期发行可参与。）
- 404/失效 (2): @lilykumaS2, @LNFI_Network
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3058)：ufNext=1215, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
