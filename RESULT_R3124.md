# RESULT R3124

- 时间：2026-12-18 05:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 136.818 -> 136.668 | spendUsdEst≈0.1350
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1398 -> 1448 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=94 nonNft=82 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=2923731)

## 新收录 (1 张)

- superinusonink｜Super inu’s｜@SUPERinusONink｜打新｜focus:false｜links.x=https://x.com/SUPERinusONink｜项目官号已官宣 INK 链免费 mint NFT 合集并开放官网 GTD 白名单申请（applications/whitelist open、coming soon to OpenSea），极早期且仍可参与，按新门槛收录（无钟点不影响）。

## 观察 / 拒绝

- watch (1): @orisondev（这是标注 @OrisonLabs 官号的零推文账号，只有官网 orison.dev，没有预告或参与入口，暂列观察，等它发声后再重新判断。）
- reject (32): @falcosc（MOA 是 AI 耳挂硬件预购账号，不属于加密打新项目，没有代币、mint 或链上参与入口，因此不收录。）, @Hasdot313（这是个人 KOL 兼域名投资人账号，20 条推文中 19 条是转推，只帮第三方 @DustBunnies_RH 发放 FCFS 名额，不是项目自己的官方账号。）, @FreshAlpha_（这是 pump.fun 和 INK 链上喊单的个人 KOL 账号，没有自有项目、官网或预售入口，因此不是打新项目官号。）, @am_kyrian（这是 96 粉丝的新号，只发了一条『旧号被封、请关注』，没有项目、官网或参与入口，属于纯个人号。）, @AgentBotega（这是 AI agent 支付话题的评论分析号，推文只是观点和图片解读，没有自有产品官网，也没有 mint、白名单或预售，因此不收录。）, @SnsorXbt（这是个人号或第三方社区管理员号，替 @AlienatedRH 做合作并转述其 OG/GTD 免费 mint，不是该项目自己的官方账号。）, @GrantBradford（这是 Robinhood 客服负责人的个人账号，11 条推文全是转推，没有任何项目或打新信息。）, @coopwrenn（这是 Instaclaw 创始人的个人号，推文是 AI agent 钱包与 x402 的长文，没有代币、mint、预售或白名单入口，属于工具型产品，不收录。）, @Logan_Onchain（这是 Web3 产品评测或尽调媒体号，每篇『Desk read』都点评第三方项目，不是自有项目官号。）, @perptools（已被 DEXTools 官方永续 DEX 全面上线并运行 Season 2 积分，属已上线产品而非极早期打新，触犯「已发币上线/基础设施不收」。）, @Divert_Security（网络安全反侦察平台，无代币、无白名单/预售入口，属基础设施类，不在收录范围。）, @crypto_ninjas（研究型加密新闻媒体号，纯新闻科普与分析，按门槛「媒体/KOL 号不收」。）, @robtmb1（个人 KOL/主播号，推的 $CHILDREN、$Bear 等已在 pump.fun/DEX 上线交易，属个人号＋已发币，不收。）, @EverValueCoin（EVA 代币已发行上线并长期运营（每日 Burn Vault 分配、Locker、Paraguay 矿场），属老项目已发币，按门槛不收。）, @caleb_banister（LayerZero Labs 联合创始人个人号，仅发零散闲聊与旧梗，无新项目官宣，按「个人号不收」。）, @Bcrypto00（个人 KOL/开发者的 pump.fun 发币号，所推代币已上线且 DEX 已付费（DEX IS PAID），属个人号＋已发币。）, @RapidChainIO（虽官号宣布 RAPID「MEXC 上市私募轮」在售，但代币已有 DEX 价 $0.14（$0.10 折价募资）、主网/钱包/DEX/Launchpad 全上线且项目自 2021 年，属已发币上线老项目，非极早期。）, @arilitan（前 LayerZero Labs COO 个人号，微博式闲聊与转推，无新项目官宣，按「个人号不收」。）, @Dog_Planet_ERC（2021年起的多链狗狗主题项目，已发币(DP/DPC/DPS)并上线挖矿与游戏，非极早期打新，不收录。）, @DogiDrc20（2023年3月发行的首个DRC-20代币，已上线并有1.1万+持有人，属老项目，非早期打新。）, @faceofsol（个人KOL/玩梗号，仅发模糊"COMING SOON"，无明确官方项目或可参与预售，不收录。）, @HypedLaunches（Hyperliquid NFT市场/发射台已上线运营并追踪156个系列，非极早期新项目，不收。）, @0rxbt（个人开发者账号，仅1条原创展示AI agent实验，无项目预售或mint，不收录。）, @amiasmg（QED风险投资人个人号，旧推文谈金融科技，无加密打新内容，不收录。）, @QEDInvestors（传统金融科技风投机构官号，内容为行业报告与IPO分析，无加密打新，不收录。）, @Bakxys（LayerZero CBO个人号，仅谈ATLAS上线与合作，无新打新或预售，不收录。）, @LayerZero_Labs（LayerZero已成熟且ZRO已发行，该号仅发2条ZRO增持公告，无早期打新，不收录。）, @blakecduncan（Alchemy工程师个人号，谈以太坊/后量子技术，无项目打新，不收录。）, @dumbnamenumbers（Tom Lehman 的个人号：推文讲 EIP-8182 和以太坊隐私，发布的是观点和基础设施内容，没有 mint、预售或白名单等可参与入口。）, @fiveoutofnine（纯个人号，内容多为回忆数字、跑马拉松等日常闲聊，没有项目主体，也没有任何发行或参与入口。）, @punk4464（vapeape.eth 是 Nouns DAO 生态的个人号，近期推文多为 KOL 观点和日常，没有早期发行或白名单入口。）, @LoopScale（这是已在 Solana 主网运行的、基于订单簿的链上借贷协议，已有多个 vault 和机构资产接入，并非极早期项目，也没有新发行可参与。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3125)：ufNext=1448, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
