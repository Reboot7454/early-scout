# RESULT R3790

- 时间：2027-01-01 07:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108 -> 107.992 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 411 -> 461 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=394, bytes=3003090)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布 Pre-TGE $LCI 空投 Season1 进行中、闭测开放申请，TGE 定 Q1 2027，仍可参与）, @GrinSightWallet（极早期 Grin 隐私钱包（0.6.7/0.6.8 紧迭代、请社区试用），但属基础设施且无任何代币/mint 计划，不建卡仅列观察。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期的代币发射台（OKB/USDC/代币化股票交易对、创作者打税与回购销毁），官号自述仍在扩张交易对，发射台仍可参与；虽 $ONE 已交易但平台本身仍属早期发射基础设施，按发射台类收录。）
- reject (31): @yalamega（社区经理/合作经理个人号，只发他人 NFT 抽奖，并非项目官号，也无自有项目预告。）, @xiaosu998（个人一级信息分享号，只零散转述 free mint 链接，并非项目官号。）, @BearGrizzzy（个人 degen 号，刷 OpenSea/ink 推荐链接与空投，非项目官号，无早期参与机会。）, @ashleywolf（GitHub 开源开发者个人号，内容为开源活动与公共领域，与加密打新无关。）, @collectible（天使投资人个人号，谈 Pumpfun 喊单返佣，非项目官号且非早期参与。）, @Phil_Holland（SpaceX AI 岗位个人号，讨论 AI/招聘，无加密项目或打新线索。）, @coleJJ3（韩语 AI 内容创作者个人号，讨论视频生成工具，非加密项目官号。）, @alexandrafted（加密 KOL 个人号，发日常与心情内容，无项目官方公告或早期参与入口。）, @dougen_btc（Ordinals 工具 OrdsBot 创始人个人号，属基础设施且无早期新发行线索。）, @nft_brewer（个人交易者号，讨论 $RingsSOL 等二级标的，非项目官方号，也无早期参与入口。）, @SentX_io（Hedera、XRPL 成熟 NFT 二级市场，$SENTX 已流通，非早期打新）, @Treggs6（个人号，主要观点输出与 Seedplex 推广，非项目官号）, @amiasmg（QED 基金合伙人个人号，风投内容，非打新项目）, @sonsofsatoshi0（Bitcoin Ordinals 艺术合集已运营多月并具 CA 与市场链接，无新 mint 入口）, @StarknetBro（Starknet 生态搞笑/喊单式社区号，无项目或代币发行）, @EKG369PLS（已上线的 PulseChain DEX 浏览器、安全评分工具，属工具基础设施，无代币首发）, @orderx（已在 Derive 上线做市的期权交易与研究台，代币 $DRV 已流通）, @QEDInvestors（老牌风投机构官号，仅发行业报告，与打新无关）, @StarkMoustache（$STACHE 已上线 82 天、175 持币，CA 公开，属已发币 Meme 非早期打新）, @Re7Labs（已是成熟 DeFi 金库/风控团队（Morpho、Jupiter 上有实盘 TVL），官号仅月度运营更新，无新币发行或极早期参与入口。）, @Bakxys（LayerZero Labs 高管个人号，ATLAS 已正式上线，非极早期项目官号。）, @YuzuMoneyX（已上线运行的收益金库/风控平台（yzUSD、yzPP 等实盘 APY 与兑换机制），无新币发行或极早期参与机会。）, @LayerZero_Labs（LayerZero 官方主体号，仅 2 条推文且为 $ZRO 财库增持公告，项目与代币早已上线，无新盘参与空间。）, @blakecduncan（Alchemy 工程师个人号，内容为 AI 智能账户/EVM 开发讨论，非项目官号也无任何发行信息。）, @LoopScale（Solana 上已运营的订单簿借贷协议（多金库实盘 TVL 与风控公告），属成熟项目非极早期发行。）, @HalseyHuth（MoonPay/PayBox 建设者个人号，内容为 AI 代理支付观点与产品推广，非项目官号、无发行信息。）, @PayBox（AI 代理钱包已全平台上线（iOS/Android/桌面、57 万用户、获奖），属成熟产品非极早期，且无代币或 mint 计划。）, @kleffew94（个人 KOL 账号（x402 共同作者、投资人），只发观点和技术讨论，没有项目官方发布或打新信号，属于个人号，不收录。）, @caleb_banister（该账号是 LayerZero 联合创始人的个人号，只发生活或观点推文（如 signing multisig），没有新项目、mint 或预售公告，个人号不收录。）, @arilitan（该账号是前 LayerZero COO 的个人号，原创推文只有 2 条，且最近无更新，不构成打新或挖矿机会，个人号不收录。）, @omniriskio（该账号是一个 AI 风险分析产品账号，推文都是鲸鱼动向或流动性等长文分析（截至 6 月），没有代币、mint 或预售公告，也不属于发射台；这类工具类基础设施不收录。）
- 404/失效 (2): @Santa999, @marygooneratne
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3791)：ufNext=461, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
