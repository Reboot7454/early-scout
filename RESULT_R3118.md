# RESULT R3118

- 时间：2026-12-18 02:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 137.871 -> 137.716 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1098 -> 1148 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=99 nonNft=86 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=432, bytes=2925644)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @staycloakedxyz（隐私收款钱包 Cloaked 官号，app与浏览器扩展均已上线，但无代币、积分、白名单或 mint 钟点，属已上线支付基础设施，仅列观察待其出现可参与机制。）, @faceofsol（该号是个人 KOL 号，不是明确的官方项目号。其推特只写了“COMING SOON”并指向 mihaopfps.com，疑似为 PFP 项目预热。该号已积累大量粉丝和推文，不属于极早期小号，因此列为观察，待确认项目主号 @mihaopfps 后重新判断。）
- reject (32): @Logan_Onchain（个人产品测评/尽调线程号，逐条评测第三方Web3产品，无自有项目、无代币或发射预告，属媒体KOL而非项目官号。）, @DROPALPHAA（官号原创0条、全为转推，无项目名称、官网或任何自身预告，属纯搬运/聚合账号。）, @RiolaAdri58499（中文个人生活号，仅3条推文、发红包视频，无项目、无官网、无加密打新定位。）, @ReemarhRee（NFT 玩家/Mod 个人号，转发每日他人 mint 清单与资格查询，非任一项目官号，属第三方路人口播。）, @Hasdot313（域名投资人/社群Mod个人号，仅做 @DustBunnies_RH 抽奖FCFS名额，项目官号是对方号而非本号。）, @freesystemslab（斯坦福AI与政治经济学研究机构（Free Systems），做研究资助与Almanac，与加密打新无关。）, @amyxlu（个人AI/生物研究员号（前Isomorphic Labs），发数学史与AI for biology讨论，无项目、无代币、无打新。）, @J5jayfive（个人股票/AI行情分析号（PQC主题、美股个股），非加密项目官号，也无任何极早期项目。）, @StatlyHQ（喊单/推广号，连发 $VELOUR、$Miipuvuchi 合约地址与「还能涨到百万」话术，代币已上线交易（20-30k MC），既非项目官号也非未开盘。）, @perptools（DEXTools 官方永续 DEX 已上线多时、Season 2 运行中，属成熟已发币项目，非极早期打新。）, @longbowlend（Robinhood Chain 上借贷协议已主网上线多个市场并接入第三方产品，无代币发行或早期参与入口。）, @crypto_ninjas（加密新闻媒体号，纯资讯解读，非项目官号也无可参与的打新。）, @robtmb1（个人主播号在 pumpfun 推自己的 meme 币且已发币上线（DEX 已付费），属个人号不做新卡。）, @choplogsapp（$CHOP 已于 10-07 公平发射上线两个月、产品与看板上线，属已发币项目而非未开盘打新。）, @caleb_banister（LayerZero 联创个人号，仅零散互动推文，无任何新项目公告或可参与入口。）, @DogiDrc20（DOGI 是 2023 年发行的 Dogecoin 首个 DRC-20 老项目，已发币多年并有 DAO，不收。）, @Bcrypto00（个人 KOL 号推自推 meme 币 CATEMAS，CA 已公布且 DEX 已付费，属已发币个人号。）, @ixsfinance（IXS 为 2021 年成立的 RWA 收益协议，金库 TVL 1.05 亿美元，成熟运营中非极早期。）, @arilitan（LayerZero 前高管个人号，仅两条旧推文且无具体项目预告，无法建卡。）, @UpochTech（这是 AI 代理风控和检查点基础设施。产品已经上主网并在 npm 上发布，简介也公布了代币合约，属于已发币且已上线的基础设施，不是极早期打新。）, @0rxbt（该时间线共有 20 条内容，全部是转推，没有任何官号原创内容。这个号是个人技术号，并且关联已经发币的 aixbt 老项目。）, @amiasmg（该号是 QED Investors 合伙人的个人号，发布内容只是转推和行业评论，不是项目官方账号。）, @QEDInvestors（该号是 VC 投资机构官方账号，发布内容为行业报告和活动，并非打新项目。）, @Bakxys（该号是 LayerZero CBO 的个人号，推文以转推为主，并提及 ATLAS 上线；没有可参与的新项目。）, @Dog_Planet_ERC（这是 2021 年的老项目，结合了 NFT 铸造、多链代币挖矿和游戏玩法。DP、DPC、DPS 已流通多年，不属于极早期打新。）, @LayerZero_Labs（这是 LayerZero 官方子号，但 ZRO 已经发币上线多年。内容只是披露在公开市场增持 1000 万美元 ZRO，没有打新机会。）, @blakecduncan（这是 Alchemy 开发者的个人号，讨论以太坊升级和哈希签名等技术话题，并非项目官号。）, @dumbnamenumbers（这是 Facet 联合创始人的个人号，主讲 EIP-8182 隐私提案和 AMA，并非项目官号；Facet 是已经公开的 Rollup，也不是极早期。）, @fiveoutofnine（知名个人开发者号，内容为发数字列表、跑马拉松与生活杂谈，无任何项目预告、mint 或可参与入口。）, @punk4464（NFT 玩家个人号，最新推文停在 5 月且均为观点吐槽，无自有项目官号或打新预告。）, @LoopScale（已上线的 Solana 借贷协议老项目，推文是新增抵押品与金库运营公告，已发币运营，不属极早期打新。）, @tarrence（Cartridge 联创个人号，推文稀少且为生活/技术随笔与第三方推荐码，非新项目官号预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3119)：ufNext=1148, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
