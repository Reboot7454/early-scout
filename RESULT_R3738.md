# RESULT R3738

- 时间：2026-12-31 05:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.864 -> 108.862 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 928 -> 978 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=428, bytes=3039288)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上基于 Uniswap v4 的极早期发射台官号，已上线可参与，符合发射台收录）, @HumanBehindArt（官号零推文，仅官网与简介，无任何预告或可参与信息）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 旗下 GIWA 链官方号，Sepolia 测试网已跑硬分叉、主网未上线，极早期且测试网可参与。）
- reject (31): @UdyHighs（个人/KOL号，仅推广$EMU、STONK等meme币，非官方新项目预告，无mint或参与窗口。）, @hiiinternet（个人账号（FonziAI招聘负责人），内容为AI与招聘日常，非加密项目官号，无打新线索。）, @frontierreport_（AI前沿新闻资讯媒体号，非加密项目官号，无代币或铸造信息。）, @gpixelsfam（NFT项目mod个人号，非项目官方推特，内容为转发与LFG，无官方铸造预告。）, @albertbogoraz（个人NFT玩家账号，做Robinhood NFT抽奖与转推，非项目官方，无新项目参与窗口。）, @123_capital（做市/量化交易机构官方号，推文为市场深度周报，无新代币发行或早期参与机会。）, @Bullishboyx（个人KOL/社区营销号，转发NFT项目抽奖清单，非项目官方，无官方mint确认。）, @ehsan_3（ZIG Finance生态成员个人号，zEMS已上链并给合约地址，非极早期未开盘项目，也非官号。）, @vikdevs（West Kite创始人个人号，产品为物理世界数据API，无代币/mint/早期参与机制。）, @ncsgy（以太坊基金会研究员个人号，讨论PQAI、Kohaku等协议研究，非新项目官方或打新机会。）, @Treggs6（个人号，Seedplex 孵化器成员，非项目官号，无新项目预告）, @CHIBESTJP（KOL/推广号，转发他人移动挖矿项目并带邀请码，非项目官号）, @luciaprotocol（已发币 $LCI 并开启 Season 1 空投，TGE 定于 Q1 2027，属已上线项目）, @amiasmg（QED Investors 合伙人个人号，非项目官号）, @QEDInvestors（老牌 fintech VC 机构号，非加密打新项目）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号）, @LayerZero_Labs（LayerZero Labs 官方机构号，已发币 ZRO，属成熟项目）, @blakecduncan（Alchemy 工程师个人号，非项目官号）, @LoopScale（已成熟运营的链上借贷协议，多金库已上线多月且以存借产品为主，非早期可参与的新发行）, @HalseyHuth（个人号，内容为个人观点与行业点评，非项目官号）, @PayBox（产品已在 iOS/Android/桌面/网页全面上线，属成熟基础设施产品，无代币发行或可参与额度）, @newgodev（个人安全研究员账号，内容为开源工具与审计，非项目官号）, @kleffew94（个人号（前 Coinbase/Replit），内容为观点与转推，非项目官号）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，且无新发行或参与入口）, @arilitan（个人号（前 LayerZero COO），推文极少，无任何发行或参与信息）, @zksecurityXYZ（审计服务公司官号，产品已上线且无代币发行或可参与额度，属基础设施服务）, @0xTugg（个人号，仅提到在 pair.fund 做开发与 GIWA/LitecoinVM 兴趣，官号未发布任何可参与发行）, @syntral_（AI Agent 目录工具已上线，属应用/基础设施，非打新发行且无参与入口）, @omniriskio（AI 加密风险分析工具/内容号，无代币发行、mint 或预告线索，属基础设施类。）, @ZeroScanNet（Zero 链社区浏览器/数据面板，属基础设施工具，无自身代币或参与入口。）, @DannyHongBlog（NFT 艺术家个人博客号（项目官号为 @HumanBehindArt），属个人号不收。）
- 404/失效 (3): @marygooneratne, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3739)：ufNext=978, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
