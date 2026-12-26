# RESULT R3524

- 时间：2026-12-26 16:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.993 -> 113.992 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2696 -> 2746 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=32 nonNft=30 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2998495)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @arbarbhype（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号（8 推/24 粉，Discord alpha-1 捕获），自称在 Elysium 上构建套利基础设施并已发「soon」预告，仍可参与。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 支持的发币发射台官号，官网与社群齐全，testnet 已全面开放、可用 DOGE 创建与交易代币，仍可参与。）, @Deoksangi（GIWA 链吉祥物号，官号虽活跃但未见任何代币/铸造/白名单或参与入口，暂列观察。）, @PayBox（AI Agent 钱包/卡片官方号，产品已全平台上线且无代币或白名单线索，暂列观察不建卡）
- reject (30): @Sanity（Ian Clarke/Freenet 老牌基础设施项目官号，仅有技术讨论，未见任何新发行或参与入口。）, @KrakenWalletHQ（Kraken 官方钱包产品号，已上线运营，仅发版本更新，非极早期打新项目。）, @karnsaroya（Re 创始人个人号，内容为再保险/宏观观点，非项目官方号也无打新动作。）, @didi_xbt（个人 KOL 号，内容为 AI 提示词/漏洞赏金工具分享，非项目官方号也无打新要素。）, @PlotsOnSolana（Solana 农场游戏项目，官号明确表示无 mint、无代币、无需连接钱包，属游戏类不收。）, @Nusantaralpha（印尼宏观投资研究号，内容为股票与债市分析，与一级打新无关。）, @liquidity4yew（个人生活吐槽号，刷屏随感，无项目定位或任何发行信息。）, @Tokenized99（Pi 生态个人挖矿推广号，用邀请码推广手机挖矿 App，非项目官方推特）, @LibertySwapFi（PulseChain 上成熟 DEX 与 Launchpad，$PCOCK/$DEX 已上线发币，非极早期）, @amiasmg（QED Investors 合伙人个人号，内容为 fintech 投资观点，非项目官号）, @QEDInvestors（全球 fintech 风投机构官号，发布行业报告，非加密打新项目）, @Bakxys（LayerZero Labs CBO 个人号，发言为已上线 ATLAS 等行业评论，非新项目官号）, @LayerZero_Labs（LayerZero Labs 官方账号，但 ZRO 已发币且仅 2 条财库买币公告，不属极早期）, @blakecduncan（Alchemy 工程师个人号，谈 AI agent 账户与以太坊升级，非项目官号）, @LoopScale（Solana 上已上线运营的订单簿借贷协议，36k 粉丝，非极早期）, @HalseyHuth（个人号（PayBox/MoonPay 成员、前投资人），内容为 AI 与 x402 评论，非项目官号）, @kleffew94（个人 KOL 号（x402 合著者、天使投资人），只发 agent 与支付协议观点，无项目官网式发行、无 mint/白名单等参与入口。）, @caleb_banister（LayerZero Labs 联合创始人个人号，近期仅表情与旧帖互动，无任何新发行/预售/白名单预告。）, @arilitan（前 LayerZero COO 的个人号，原创仅 2 条且停更数月，无项目发行或可参与线索。）, @omniriskio（AI 风控分析内容号，仅发交易心理与巨鲸行为评论，无代币发行、无 mint/白名单等可参与入口。）, @bitcoin2themars（个人 KOL 号（火星人 Ryan），内容为社区情绪与 TapeOut 生态背书，非项目官方发行号。）, @J72MeDia（足球集锦剪辑媒体号，内容与加密资产、代币发行完全无关。）, @ryanzarick（LayerZero Labs 联创兼 CTO 个人号，谈 post-quantum 路线图与 ATLAS/Zero 已上线，属已上线老项目，无新发行。）, @SteakhouseFi（成熟 DeFi 金库资管机构（2022 年起、管理 Morpho 金库），执行已多年，无新代币或预售安排。）, @reservoir_xyz（金库收益产品（Agua Global Carry）已上线 4 个月、TVL 超 2000 万，属已上线项目，无新 mint 或早期名额。）, @Avimanyutwt（个人号自称 stealth 创始人，但无项目名、无官网、无任何 mint/预售/白名单预告，近期推文为 AI 工具推广与日常吐槽。）, @deanhollis99（个人搬运/刷 bounty 链接的小号，非项目官号，无任何开盘或参与入口）, @Izero_313（Tape 生态 KOL/大使内容号，非项目官号，且混有 GrokBot/Bitget 返佣推广）, @doginaldogs（2023 年已上线老 NFT 项目，已发币/已铸造，非极早期）, @Jiajia_OKX（OKX 社区大使个人/媒体号，交易所宣发与直播抽奖内容，非极早期项目）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3525)：ufNext=2746, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
