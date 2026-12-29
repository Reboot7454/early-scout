# RESULT R3660

- 时间：2026-12-29 12:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.415 -> 110.408 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 145 -> 195 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3051808)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @HumanBehindArt（极早期艺术项目官号但0推文无任何预告，暂观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期可编程代币发射台，测试网已开放仍可参与）, @inkbitsv4（Ink 链上藏品项目极早期官号，0推文无预告，暂观察）
- reject (31): @SubwayRunCoin（Solana pump.fun 地址已公开并宣布「now LIVE」，属已发币上线，不在仍可参与的极早期窗口。）, @CrabStar_io（已运行的 Solana 游戏/社区项目（$CRAB、免费试玩、Telegram raid bot），非仍可参与的极早期发行。）, @runmoney_app（2024 年起的 Base 上 USDC 存钱+跑步产品，已上线运营并接入 Aave/Strava，属老项目非打新。）, @CyberBu11（个人 NFT 收藏/交易者账号（@HOOJAFUN 收藏、转发他人 drop），非项目官方号。）, @QuestAndTrade（$EGGS 已在市场大量成交（数百万枚、8 小时内），属已发币上线且为游戏，非极早期打新。）, @HeyResearch（2022 年起运行的 builder 情报/收费审查平台，已有 $HEY 代币，属成熟基础设施而非极早期打新。）, @playlumenfield（免费浏览器像素农场游戏（2.0 刚上线，无代币/无 mint），按规则游戏类不收。）, @farmingfungame（官号自述「no token, no airdrop, no expected profit」，且为 MMO 游戏，无打新标的。）, @DankoWeb3（个人交易/挖矿 KOL 账号（27k 推文、接推广折扣码），非项目官方号。）, @KKirikov（个人 AI 工程师账号（datrics.ai），主题为 Claude/agent 工具，非加密打新项目。）, @launch（成熟创业加速器/VC，非极早期加密打新项目）, @amiasmg（QED 合伙人个人号，非项目官方账号）, @RGB_Pioneers（RGB 生态资讯汇总/媒体号，非打新项目本身）, @Oringold_（中文MEME个人KOL号，非项目官方账号）, @QEDInvestors（VC机构官号，非加密打新项目）, @Bakxys（LayerZero CBO 个人号，非打新项目官号）, @firstholder_eth（免费mint收集服务号，非打新项目本身）, @LayerZero_Labs（已发币的成熟跨链基础设施；$ZRO 已经上线，而且官号只有2条推文，没有新的打新机会。）, @xploralx（XPLX 已在 Solana 主网上线，公测已满一年，属于成熟产品，并非极早期项目。）, @blakecduncan（这是 @alchemy 工程师的个人账号，讨论区块链基础设施和对 AI 的看法，并非项目官方账号。）, @LoopScale（这是 Solana 上成熟的借贷产品账号（粉丝3.6万），已有多个金库市场在运行，并非早期打新。）, @HalseyHuth（这是 Moonpay、Paybox 员工和投资人类型的个人账号，发布内容多为技术讨论。）, @PayBox（已有 iOS、Android 和 Web 全端的成熟产品，粉丝4.5万，并非极早期项目；推文只是节日视频和预热内容，没有 mint 或参与入口。）, @kleffew94（这是投资人、x402 合著者 Kevin 的个人账号，内容为观点分享。）, @HODLonAnubis（$HODL 已上线，并且市值升至 2000 万美元的新高，属于已经涨上来的老 meme 币，并非极早期项目。）, @AstraCoreGlobal（这是 2023 年就上线运营的 Anubis 链钱包官方账号，只转发其他项目的白名单（CallDog），自身没有打新资产。）, @Anubis_Labs（这是 Anubis 生态的孵化与资本机构账号；推文为品牌宣传和风险声明，不是可参与的早期发行项目。）, @caleb_banister（LayerZero 联合创始人的个人号，只有转发和闲聊，没有任何项目发行、mint 或预售动作。）, @Rocket_Swap_（RocketSwap 是 2023 年已上线的成熟 DEX，V2 和 V3 池、TWAP、DCA 均已上线运行；本轮没有新币、预售或白名单动作。）, @arilitan（Ari Litan 是 LayerZero 前 COO 的个人号，仅 2 条原创且多为转推，无项目发行信息。）, @omniriskio（OmniRisk 是链上风险分析工具号，时间线只有鲸鱼资金流解读，无代币、无 mint、预售或白名单，且最新推文停在 6 月。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3661)：ufNext=195, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
