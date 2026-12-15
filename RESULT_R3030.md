# RESULT R3030

- 时间：2026-12-16 05:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 11.425 -> 11.266 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2932 -> 2982 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2846354)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态的极早期可编程发射台官号，仅 16 条推文且粉丝很少，已发布预告视频并称即将上线。）
- reject (33): @lauradang0（个人营销从业者账号，发布 Corgi 招聘与生活内容，无任何项目代币或铸造预告。）, @ibmcrypt_sol（GameFi 剪辑/推广 KOL 个人号，仅测评第三方 @ApexRisingio，非项目官号。）, @_b33ts（Coinbase 设计师个人账号，内容为日常吐槽与图片，无项目预告。）, @CyberRektruck（韩语 KOL 个人号，内容为 Four.meme 二级行情与项目点评，非官号。）, @CryptoNataNata（Kraken 员工个人号，发 AI/Three.js 玩具演示与随笔，非项目官号。）, @0xTangle（个人 BD/KOL 号，反复喊单 Hyperliquid，无自有项目预告。）, @dumbnamenumbers（Facet 联创个人号，属以太坊 Rollup 基础设施且无任何公开发售/白名单窗口。）, @AndrewSchoen（AllPurposeAI 联创兼 CEO，AI 公司融资新闻，非加密项目亦无代币安排。）, @0xZerah（Meme 二段交易 KOL 个人号，收费群喊单，非项目官方推特。）, @TreasureHeroes（像素游戏号，代币已于 12-15 上线且预售关闭，属游戏且不再极早期可参与。）, @LayerZero_Labs（LayerZero 官方号，ZRO 已上线流通，本次是财库增持公告，非极早期可参与机会。）, @realfi_co（USDrf/sUSDrf 质押与 APY 已经上线运行，属于成熟收益产品，并非极早期打新。）, @crypto_ninjas（加密新闻研究媒体号，仅转载行业资讯，无项目首发或参与机会。）, @SaimunSiam03（个人 KOL 布道号，转发宣传 TapeOut 生态，非项目官号，也无首发或 mint 信号。）, @caleb_banister（LayerZero 联合创始人个人号，长期未活跃发布项目预告，无早期参与信息。）, @arilitan（LayerZero 前高管的个人生活号，推文为转推和闲聊，无项目预告。）, @ereborbank（受美国国家牌照监管的实体银行，已成规模运营，不属于加密早期打新。）, @baltexio（Baltex 隐私跨链兑换与个人账户已上线运营，产品成熟且没有首发窗口。）, @QuantumCats（Taproot Wizards 生态的老 NFT 系列，已在 Wizard Portal 公开销售，无新 mint。）, @CryptoWax_NxS（比特币区块纪念卡周边小店，商品已直接上架在售，无 mint/预售预告，非打新项目）, @amiasmg（QED 投资人个人号，仅个人观点与转推，无项目官号或任何发行信息）, @Bitcoin_Punks_（2023 年首批比特币 10k PFP 老合集，已铭刻完毕并在二级市场交易，无新发行）, @QEDInvestors（fintech 风投机构官号，只发行业报告与活动，非项目方、无代币发行）, @bitcoinshroom（2024 年 Ordinals 收藏品老项目，铭文已发行完毕，仅在二级市场交易）, @Bakxys（LayerZero CBO 个人号，仅个人观点与转推，非项目官号、无参与入口）, @blakecduncan（Alchemy 工程师个人号，讨论协议升级与签名方案，非项目官号）, @LoopScale（2021 年起的成熟 Solana 借贷协议，主网已运行多月、近期遭攻击后恢复，非极早期打新）, @HalseyHuth（Paybox/Moonpay 成员个人号，以 AI Agent 话题与转推为主，非项目官号）, @TomatooKingdom（2022 年多链 NFT 老项目，多个系列已 Mint Out 并挂二级市场，无新发行）, @PayBox（AI Agent 钱包产品已多端上线，属成熟项目而非极早期打新，且无 mint 或预售参与入口。）, @flarememecoins（Flare 链 meme 币查询与数据播报号，非项目自身发射，无任何参与机会。）, @omniriskio（AI 加密风险情报产品官号，推文仅为鲸鱼与流动性观点，无代币、mint 或预售。）, @Kinetiq_xyz（Kinetiq 为已上线的 Hyperliquid 流动质押成熟项目，Elysium 已 mainnet 上线，非极早期。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3031)：ufNext=2982, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
