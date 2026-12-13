# RESULT R2908

- 时间：2026-12-13 16:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 36.964 -> 36.812 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3066 -> 3116 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=95 nonNft=83 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2914359)

## 新收录 (2 张)

- gldstnonchain｜Goldstein Group｜@GldstnOnChain｜打新｜focus:false｜links.x=https://x.com/GldstnOnChain｜Robinhood Chain 链上投资基金，官号仍在开放 0.025 ETH 席位 mint，极早期且可参与
- avantarts｜AVANTI (Avant)｜@AvantArts｜打新｜focus:false｜links.x=https://x.com/AvantArts｜官号自宣 AVANTI 400 个 NFT 免费 mint、GTD 白名单申请仍在开放，并在 Robinhood/OpenSea 上线，属于极早期且仍可参与

## 观察 / 拒绝

- watch (3): @JetJadeja（创始人个人号推广 tiny.xyz 交易应用 beta，可 DM 申请体验，但无代币、铸造或空投窗口。）, @odetteonchain（Base 上极早期 0DTE 期权官号，产品已上线并有周赛，但目前无代币、铸造或积分可埋伏。）, @perps（Solana perps 主题社区/竞赛号，官号未公布自身发行或可参与名额）
- reject (29): @LordWarship（个人 KOL 号，只发行情和品牌计算器玩梗，无任何项目或打新预告。）, @HoodRichies（NFT 抽奖转发号，只是帮他人合集做 giveaway，自身无项目、无打新。）, @TelcoinTAO（成熟老项目（Telcoin 协会运营实体）官号，只发会议与科普，非极早期可参与打新。）, @sadbryce（Turnkey 联创个人号，内容为公司安全与 PQC 观点，属基础设施个人号。）, @swunicorn（个人号，内容为 Creatorgen 政策活动与获奖日常，无项目发行。）, @tj_littlejohn（tapkit 创始人个人号，发日常与产品思考，无铸造或代币发行。）, @ryanli（SurfAI/Logits 联创个人号，内容为 AI 金融模型，非打新项目官号。）, @shan3v（个人号，发自制模拟器与游戏 demo，属个人作品与游戏，按规则不收。）, @DiscoveryAlert（面向 ASX 矿业股的资讯订阅服务，属股票情报而非加密打新项目）, @longbowlend（Robinhood Chain 借贷协议已上线运营并连发新市场，非未开盘的极早期发行）, @LayerZero_Labs（ZRO 已发币的成熟项目公司号，全部推文仅公告自购 ZRO）, @BitMask_App（RGB/BTC 钱包产品，GOAT 官方 mint 已于 12-08 结束，当前无打新窗口）, @crypto_ninjas（加密新闻媒体号，只做资讯解读，无自有发行）, @RGB_Bitcoin（RGB 协议资讯聚合/教程号，未见自身发行或可参与额度）, @0xHedgehood（代币化股票期权协议已在 web 与 iOS 测试版上线运行，非未开盘的极早期项目）, @caleb_banister（LayerZero 联创个人账号，非项目官方发行号）, @arilitan（个人号，LayerZero前高管，无项目预告）, @BlowFlyHQ（NFT项目已上线运营，非极早期打新）, @rooqtrade（已发币$ROOQ并上线交易，非极早期）, @amiasmg（QED投资人个人号，无项目预告）, @fulvioapezzi（个人艺术家号，STOODERS为个人NFT作品，非项目官号打新）, @lumeotechnology（已发币$LUMEO并上线产品，非极早期）, @QEDInvestors（风投机构号，非打新项目）, @Payward（Kraken母公司成熟企业号，非极早期打新）, @idlexnetwork（已发币CA并上线GPU网络，非极早期）, @Bakxys（LayerZero高管个人号，ATLAS已上线）, @blakecduncan（Alchemy 工程师个人号，只谈后量子签名与钱包基建，无自有项目、无打新或 mint 动作）, @AbsurdbunnyABSB（$ABSB 已发币并有合约地址，主页内容为新闻搬运加热门叙事、喊单 DBTC，非极早期新盘）, @pantheonvaults（创作者指数金库已上线运营约半年、已有 $LNOC 等存量资产，属于成熟项目而非极早期可参与打新）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2909)：ufNext=3116, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
