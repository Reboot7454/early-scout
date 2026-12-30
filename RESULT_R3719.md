# RESULT R3719

- 时间：2026-12-30 19:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.155 -> 109.14 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3095 -> 28 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3064249)

## 新收录 (1 张)

- onrushfun｜ONRUSH｜@Onrushfun｜台子/Meme｜focus:false｜links.x=https://x.com/Onrushfun｜这是官方账号，处于极早期（关注 64、仅 2 条推文），已发布「OnRush Is Coming」预告视频/图片，定位为后量子时代发射台，仍可参与。

## 观察 / 拒绝

- watch (5): @HumanBehindArt（极早期 NFT 艺术项目官号有独立官网但零推文，无任何官号预告，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期模块化发射台官号，测试网已开放、仍可参与，符合发射台收录。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上极早期募资发射台官号，公开 beta 进行中并预告主网临近，仍可参与。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上基于 Uniswap v4 的新发射台，官号仅 1 个月、12 条推文，新币仍在持续发射，属极早期仍可参与。）, @GoBroHQ（$GoBro/$GPRO 已上线交易被多钱包农场，官号自称要转交账号，无新打新窗口，仅列观察。）
- reject (28): @asanso（以太坊基金会密码学研究者的个人号，只发布密码学/Project ManhattAIn 研究讨论，非项目官号且无打新动作。）, @vickkypure（个人 KOL 号，主要内容为行情吐槽与转推，无项目官号身份也无任何打新线索。）, @justsaksss（个人 NFT KOL 号，为 @Inkubit_nft 等第三方项目做白名单抽奖转推，非项目自身官号。）, @Qromerolauro（个人开发者号，内容是 AI agent 编排工具与 Radius 周报，非加密打新项目官号。）, @Jeetius（个人交易喊单号，转发 pump.fun 上的行情晒单，非项目官号，也无新项目打新线索。）, @INKpawnFi（这是已在 Ink 上线运营的 NFT 借贷协议，$PAWN 也已流通并接入多币种，因此属于已发币的基础设施/DeFi，不属于极早期打新项目。）, @bloodclientapp（这是 Solana 客户端和 RPC 开发基础设施，以及黑客松，不属于代币打新项目，因此按基础设施排除。）, @MrCampbell（这是 Ink Foundation CMO 的个人号，内容为观点与 TGE 表态，并非其自身项目官方号，而且 Ink 已是大体量成熟生态。）, @Gabyyweb3（这是 AI 资讯与分析类个人账号，内容是 AI agent 安全/行业数据点评，不是项目官方号，也没有打新动作。）, @interlinklabsas（已上线主网前的成熟挖矿项目，非极早期打新，且为印度区域号。）, @Treggs6（个人 KOL 号，讨论代币经济与 Launch to Seed 观点，非项目官号。）, @OnChainGm（已上线多链的日常签到/水龙头工具平台，非极早期打新项目。）, @DYORSWAPDEX（老 DEX 项目，近期推文为退款与安全事件处理，非极早期打新。）, @luciaprotocol（已开启 Season 1 空投与预售 TGE 活动，属已发币/成熟项目，非极早期。）, @ZeroScanNet（LayerZero Zero 链的第三方区块浏览器，属基础设施，非打新项目。）, @BOCCHI_GDL（日本偶像团体官号，与加密打新无关。）, @0xOBSlDlAN（加密新闻与宏观日报类 KOL 号，非项目官号，无任何打新或发射动作。）, @DannyHongBlog（生成艺术创作者个人博客号，仅在讲创作心得，非项目官号也无 mint 预告。）, @etherfuse（2016 年至今的 RWA 债券项目，产品与虚拟账户已在墨西哥上线运营，属老项目非极早期。）, @0xBiZzy（个人交易 KOL 号，喊单 pump.fun 代币，非项目官方，无发射或预售。）, @AnubisLayer1（EVM 兼容 L1 主网已上线并已有多家生态伙伴，属已上线基础设施，非极早期打新；LayerZero 关联未核验。）, @RWAFoundation_（RWA 数据统计与资讯类账号，只发榜单与快讯，非发射方也无打新动作。）, @ustarmax（Web3 创作者/KOL 经纪与播客媒体号，非项目官方，也无代币发行计划。）, @sarathms97（个人 AI/机器人与自动驾驶研究者号，内容为论文解读、与加密打新无关。）, @ZeroCool_AI（已运营的AI+人工智能合约审计服务商，无代币、无mint或发售计划，并非打新标的。）, @LayerZWallet（比特币自托管钱包已上线一年余（1.6.1），无代币销售或mint，仅预告Utexo USDT集成且明确无公开日期。）, @EMPEROR158519（个人/KOL社区号，视频与文案均在推广@TapeOutWorld，非项目官号，也无任何mint或参与入口。）, @madebyshun（创始人个人号，quadra已在Base上线并有实际交易量，无新代币发售或可参与的早期mint。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3720)：ufNext=28, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
