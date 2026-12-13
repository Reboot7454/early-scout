# RESULT R2915

- 时间：2026-12-13 20:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 35.735 -> 35.571 | spendUsdEst≈0.1540
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 299 -> 349 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=58 nonNft=53 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=65)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2880567)

## 新收录 (3 张)

- monzeroxmz｜Monzero (XMZ)｜@MonzeroXMZ｜挖矿｜focus:false｜links.x=https://x.com/MonzeroXMZ｜官号自述为社区运行的门罗风格隐私链，RandomX CPU公平挖矿，无预挖，链上仍可挖且有空投可参与
- hashpinwallet｜Hashpin Wallet｜@HashpinWallet｜打新｜focus:false｜links.x=https://x.com/HashpinWallet｜新注册官号，极早期且仍可参与：基于Espresso PQSB的抗量子比特币钱包，Testnet4预览已在官网开放候补申请
- stankmarkets｜stank｜@stankmarkets｜台子/Meme｜focus:false｜links.x=https://x.com/stankmarkets｜Starknet 极早期发币台官号，任意资产配对、一键发币，仍可参与。

## 观察 / 拒绝

- watch (1): @PoiseFinance（Solana 上 conviction 指数代币产品，beta 已过、动态停滞，暂列观察。）
- reject (25): @kv4rl（个人号，仅发布一句梗图配文，无项目定位、无官网、无任何打新或上线预告。）, @JetJadeja（个人号推广 tiny.xyz 交易应用内测，靠私信邀请，属于已上线交易基础设施，不是极早期打新项目。）, @HoodRichies（NFT 推广与抽奖转发号，非项目官方首发，无新发行或 mint 预告。）, @TelcoinTAO（Telcoin 协会运营实体官号，发布年终会议与行业活动，属成熟老项目，无新发行或可参与早期机会。）, @lanceyyan（个人 AI 安全研究者账号，仅发表观点评论，无项目发行或可参与机会。）, @shan3v（个人开发者账号，发布自建模拟器与游戏演示，属下个人作品与游戏，非打新项目。）, @LordWarship（个人号发布个人品牌估值与行情闲聊，无项目、无发行、无早期参与窗口。）, @duitkripto（BNB Chain 社区 KOL 个人号，发布科普与日常，非项目官方且无新发行预告。）, @TSCwatch（为已上线 tensorcash:native 提供数据的第三方看板，非项目官号，链已运行出块，不属极早期。）, @ComputeSub（社区运营的 Compute Substrate 链已在出块运行（高度15万+），属已上线 PoW 项目，仅发布协议升级与周报，非早期打新。）, @crypto_ninjas（加密新闻研究媒体，只做资讯解读，无自有可参与项目）, @newonpolsia（内容为各类小微企业SaaS产品上线推送，非加密打新项目，也无代币或参与机制）, @NoosProtocol（NOOS代币与主网早已上线并持续产出，属成熟项目而非极早期）, @AbsurdbunnyABSB（已有合约与流通的代币号，主体内容是搬运新闻并夹带自我喊单，非极早期新盘）, @Payward（Kraken母公司级大型金融集团，属既有机构而非极早期打新项目）, @Anchorage（2018年起的机构级托管平台，老项目且无任何极早期参与机制）, @RWA_xyz（2022年起的RWA数据看板与合规合作方，老项目，无打新参与点）, @nodemonkes（2023年发行的Ordinals老蓝筹合集，早已上线流通，非极早期）, @LSEGplc（伦敦证交所集团老牌金融基础设施，非极早期加密打新项目。）, @fantasyfunded（已上线的自营交易prop firm，非代币/打新项目。）, @CapitalMintMkt（迪拜自营交易prop firm，非代币或发射台打新。）, @PerpsElite（自营永续合约prop firm，非代币打新且非极早期可参与新盘。）, @STARKPerps（已发行 $STARKPERPS 代币并上线的 Starknet prop firm，非极早期打新。）, @daydreamsagents（AI Agent 任务市场产品，非代币打新，属基础设施类。）, @EkuboProtocol（Starknet 已上线成熟 DEX 基础设施，非极早期打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2916)：ufNext=349, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
