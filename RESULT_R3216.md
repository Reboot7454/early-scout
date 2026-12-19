# RESULT R3216

- 时间：2026-12-20 03:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 127.542 -> 127.397 | spendUsdEst≈0.1320
- smartFollow: {"calls": 17, "newHits": 7, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2881 -> 2931 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2947505)

## 新收录 (3 张)

- oozeonink｜Ooze｜@oozeonink｜台子/Meme｜focus:false｜links.x=https://x.com/oozeonink｜Ink 链上官方发射台账号，由 Bloop 更名为 Ooze，官网已上线，并连续用图片和音频预热“place to launch what comes next”，属于极早期仍可参与的项目。
- tryspark-live｜Spark｜@tryspark_live｜台子/Meme｜focus:false｜links.x=https://x.com/tryspark_live｜项目官方账号，粉丝 178、仅 7 条帖子且 10 月建号，本轮首次正式介绍平台并开放 tryspark.live 注册，属于极早期仍可参与项目。
- haloarenahq｜HaloArena｜@HaloArenaHQ｜打新｜focus:false｜links.x=https://x.com/HaloArenaHQ｜Injective 生态 AI Agent 交易竞技场，官号自营，官网 waitlist 开放，极早期仍可参与。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS/DogeEVM 上的极早期代币发射台，官号自营、社区刚开放，仍可参与。）, @jpegmarketcg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号仅3条推文、0关注度的极早期NFT发行台，官网可参与，符合只要求官号和极早期、仍可参与）
- reject (29): @adrianbrink（Anoma 创始人个人账号，内容为 Zcash、量子安全等讨论，属于老项目个人号，没有早期发行或参与入口。）, @0x_socratic（个人开发者账号，内容为推广已上线的 noir_wallet SDK 和 Zcash 适配，并非项目官方账号，也没有早期发行或铸造。）, @csp88g（noir_wallet 增长负责人个人账号，内容为 Zcash 科普与推特线程推广，属于个人 KOL，不是项目官方账号。）, @SnsorXbt（社区经理、KOL 个人账号，推文多为抽奖 raffle 和为他人 NFT 做推荐背书，没有自身项目官方账号属性。）, @AdelValerieomaa（个人账号简介为 PM、大使，推文仅 emoji 与钱包地址，没有项目官方账号信息或发行计划。）, @0xAlee_9（NFT 创作者个人账号，转发自己代币的 CA（合约地址）2 小时倒计时，但不属于项目官方账号，因此不能按 ≤2h 规则处理。）, @donlymik3（多个项目的社区经理个人账号，内容为 GTD 抽奖和 NFT 地板推广，不属于项目官方账号。）, @BangPascol9988（研究、早期贡献者个人账号，发帖多为申请各项目白名单的邀请链接和游戏推广，不是项目官方账号。）, @perptools（DEXTools 官方永续 DEX，Season 2 与多市场上线运营中，已成产品非极早期。）, @ManekiaiX（AI 交易代理产品已上线并连日演示，属工具类，无 mint/白名单等参与入口。）, @LayerZero_Labs（LayerZero 官方主体账号，ZRO 早已上线多年，非极早期新项目。）, @MEFOlabs_（Solana NFT 创作项目已发行并上线 Magic Eden，MEFOSPIN 抽奖已开，非极早期打新。）, @INJ_Pass（Injective 上 Agent 钱包产品已上线，7 月免费 mint 已结束，当前无新参与入口。）, @axcess_finance（链上私募信贷产品已上线并有 DefiLlama 验证的真实贷款余额，属成熟 DeFi 基础设施。）, @hypecasinocc（$HYPEC 已发币上线并登顶 DEXScreener，链上赌场运营中，已发币不上新卡。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，无参与型动作。）, @1gateway_dev（AI agent支付/x402网关已上主网并有结算统计，属已上线基础设施，不满足打新收录）, @LoopScale（Solana借贷协议已上线多年、3.6万粉丝，属老项目且无新打新机会）, @PayBox（PayBox为已上线多端应用的AI agent钱包支付产品，4.5万粉丝，属成熟基础设施）, @Bakxys（LayerZero CBO个人号，非项目官方号，且ATLAS已正式上线）, @arilitan（前LayerZero高管个人生活账号，无项目官号属性与打新内容）, @amiasmg（QED Investors合伙人个人号，投资/行业评论为主，非项目官号）, @QEDInvestors（老牌风投机构官号，仅行业报告与播客，非打新项目）, @blakecduncan（Alchemy工程师个人号，谈以太坊PQ与infra，非项目官号）, @HalseyHuth（个人号，主要转发与推荐他人项目/求职，非自身项目官号）, @omniriskio（AI 加密风险数据/情报工具号，无任何 mint、白名单或发射预告，属数据服务类非打新标的。）, @PrimalsNFTx（Solana 老 NFT 集合（3,333 个），已在做 Evolved 质押进化，无新 mint/白名单窗口。）, @Nuddies_（已上线 Solana NFT 老项目（2024 年建号），近日仅节日抽奖与成交量宣传，无 mint/预售。）, @DecentricNFT（Solana NFT 已发行并在地板价促销，推文为拉盘与赠送活动，无新 mint/白名单。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3217)：ufNext=2931, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
