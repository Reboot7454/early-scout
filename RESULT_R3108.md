# RESULT R3108

- 时间：2026-12-17 21:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 139.743 -> 139.591 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 598 -> 648 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=87 nonNft=83 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=2921707)

## 新收录 (3 张)

- theinfamousclub｜Infamous｜@theInfamousclub｜打新｜focus:false｜links.x=https://x.com/theInfamousclub｜官号自宣极早期1/1动画NFT（供应500，ETH/OpenSea），Mint date VERY SOON且计时已启动，仍可参与。
- occultalis｜Occultalis｜@Occultalis｜打新｜focus:false｜links.x=https://x.com/Occultalis｜极早期官号(tw=2, fwing=0, Discord alpha-1)发布视频/图片预热并让提交ETH地址，属纯媒体预热必收。
- bonspadbnb｜Bons｜@BonspadBNB｜台子/Meme｜focus:false｜links.x=https://x.com/BonspadBNB｜BNB Chain 极早期公平发射台，官号已发上线预告，仍可参与

## 观察 / 拒绝

- watch (4): @whalynxyz（Robinhood Chain 链上分析工具，官号零推文无任何预告）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 生态极早期 AI agent 基础设施，官号活跃并参与 Elysium 黑客松）, @Hansaonelysium（官号 0 推文、无简介无官网，仅关键词命中 Elysium，未见官号自身任何预告，按新门槛只列观察不建卡）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台官号，处于 Chikyū 测试网、社区已开仍可参与，满足新门槛两条）
- reject (27): @Grimbytez（个人开发者/KOL号，只点评他人代币与Elysium叙事，非任何项目官方号，无自身发行。）, @axusdao（NFT alpha社区/白名单分发群，只推广合作方mint，自身不发行项目或代币。）, @rumptycloud（云基础设施/CLI开源产品号，无代币、无mint或预售，属基础设施不收。）, @StaxenAI（$STXN已发币上线Robinhood Chain并已多轮派息，属已上线项目不收。）, @vtoxyz（$VETO已在Solana上线交易并推Boost，属已发币项目不收。）, @coinanalyst（0条推文、无官网、无项目定位的空壳号，无法确认为项目官号。）, @PiterMOOON（SKYNET meme币社区/持币者号，代币已上线且以转推为主，非极早期新发行。）, @babble_by_bryan（个人号(1关注、0推文)，简介为投资人/诗人，非项目官方账号。）, @perptools（已上线成熟 perp DEX，非极早期项目）, @pandorfsol（个人开发者号，非项目官号）, @flipwf（发射台已上线且 $FLP 已毕业上 Uniswap，非极早期）, @crypto_ninjas（新闻研究媒体号，非项目官号）, @Heft_official（$HEFT 已发币并已开启 mint，非极早期）, @arxoninfra（隐私 L1 已上线并已发币，非极早期）, @Chidi_Onchain（KOL 分析号，非项目官号）, @extendedapp（$XTEN 已发币并公开回购、质押与主网永续交易，属已上线项目不符合极早期门槛）, @pacifica_fi（已上线 Arbitrum 主网永续交易并长期运营活动，属成熟项目而非极早期）, @OndoPerps（Ondo 旗下已上线 24/7 股票永续产品并运行 Season 奖励，非未参与的早期项目）, @dYdX（dYdX 为早已发币运行的老牌永续协议，仅发布治理与迁移公告）, @edgeX_exchange（edgeX 已上线运营并已分发 $EDGE 空投，属成熟交易所非极早期）, @tradeparagon（已在 Hyperliquid 上线多类利率/指数永续并持续交易推广，非极早期仍可参与阶段）, @popdex_（PopDEX 已上线三个月、$120M+ 持仓量并大规模派发奖励，属成熟运营项目）, @risextrade（RISEx 已上线多市场永续并按周发放 RISE Points，属已上线成熟项目）, @PhoenixTrade（Solana 上的成熟永续合约交易所，产品已上线且已发币，官号有 3.6 万粉丝，最新推文是节日活动和上新公告，无 mint 或预售，不属于极早期打新对象。）, @bulktrade（BULK 是已上线的永续合约交易所（40k 粉丝），推文主要是宏观数据解读和上新商品，没有 mint 或预售，不属于极早期打新对象。）, @DecibelTrade（Aptos 上的在链交易所，已达成 100 亿美元交易量，用户规模成熟；TL 均为产品运营与活动内容，不属于极早期打新对象。）, @Poly_Perps（Polymarket 官方的永续产品线，已接入 polymarket.com 并常态化运营，无 mint 或预售，不属于极早期打新对象。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3109)：ufNext=648, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
