# RESULT R3147

- 时间：2026-12-18 16:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 132.659 -> 132.513 | spendUsdEst≈0.1380
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2548 -> 2598 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=91 nonNft=78 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=437, bytes=2942658)

## 新收录 (2 张)

- bonkiezink｜Bonkiez｜@bonkiezINK｜打新｜focus:false｜links.x=https://x.com/bonkiezINK｜官方推特明确 3333 个 NFT 免费 mint、可按地址/关注转推抢早期名额，极早期仍可参与。
- offminerdotcom｜OffMiner｜@offminerdotcom｜挖矿｜focus:false｜links.x=https://x.com/offminerdotcom｜Robinhood Chain 上极早期挖矿协议，官号已发完整参与指南与代币经济，仍可参与。

## 观察 / 拒绝

- watch (8): @orisondev（官方推特零推文，仅官网、简介和 Discord alpha-1，暂无参与动作，列观察。）, @PRH_Labs（零推文，仅官网/简介与 Discord alpha-1，缺官方预告和参与入口，列观察。）, @contrarian_hq（机器人研究实验室，官号 0 推文、无任何预告或参与入口，暂列观察。）, @karlinlabs（科学自动化基础设施，官号 0 推文无任何预告或参与入口，暂列观察。）, @caliofun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 上极早期发射台，官号自述为每个代币建 HyperCore 上币基金，仍可参与，符合打新收录。）, @ArenaLaunchPVP（自称 omnichain 发射台并挂 LayerZero 标签但未核验，官号原创少、多为转推，暂列观察。）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 该官号仅创建 10 天，fwing 为 3；Elysium 上的 agent swarm 运行环境 dapp 已免登录开放，仍可参与，且入围黑客松，属于极早期、仍可参与的项目。）, @unseendotmoney（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 该账号位于 Elysium、Hyperliquid 生态，官方号仅 22 天，fwing 为 9；私密永续终端已上线，UP-01 参与窗口还开放 4 天，因此属极早期且仍可参与。）
- reject (24): @cryppimagic（个人创始人观点号，非项目官号，无早期发行或可参与动作。）, @H1G3GMGN（个人开发者 GMGN 辅助插件，非项目官号，无早期代币发行。）, @btcbigshort（交易员个人号，内容为行情与交易理念，非项目官号。）, @MazeOfGains（链上游戏官号，虽有 Ink 迁移预热视频，但游戏类不收录。）, @SlaterHeil（个人高管号，非项目官号，内容为个人观点与任职动态。）, @z0tho（Quota AI 开发者个人号，非项目官号；项目官号为 @try_quotai。）, @try_quotai（Quota AI 已发币上线并有回购销毁与分账，非极早期未开盘项目。）, @ULTILAND（已发币上线（$ARTX/$EVHP1/$POP 均在交易、订阅已开），属老项目非极早期。）, @abliondotai（$ABLION 已上线并持续回购销毁，属已发币项目，非极早期。）, @perptools（DEXTools 官方永续 DEX，已上线运营并进入 Season 2，属成熟项目。）, @LiquidiumWTF（BTC Ordinals 借贷协议已上线多年、累计 11 万笔贷款，属老项目。）, @crypto_ninjas（加密新闻媒体号，仅做资讯解读，非项目方，不收。）, @Bound_Exchange（Beta 已上线 Hyperliquid 运营中，属已上线产品非极早期。）, @robtmb1（个人主播号，推广 $CHILDREN/$Bear 等 meme，非项目官方号。）, @DogiDrc20（2023 年已发币的 DRC20 老项目，非极早期，不符合收录。）, @Bcrypto00（个人 KOL/喊单号，已发币 meme 推广，非项目官号，不收。）, @OrdoLabs_（YC 实验室自动化公司，非加密打新项目，属基础设施/传统科技，不收。）, @harmonixfi（2023 年已上线收益优化协议，非极早期，且属 DeFi 基础设施，不收。）, @flarememecoins（Flare 生态数据科普/分析号，非项目官号，无发行或参与窗口，不收。）, @faceofsol（个人 meme 号，内容为喊单与调侃，非项目官号，不收。）, @Numpayapp（2025 年已上线跨境支付应用，非极早期，属支付基础设施，不收。）, @ApyPulsePro（DeFi 收益数据追踪媒体号，非项目官号，无发行窗口，不收。）, @0rxbt（该账号是 aixbt 创始人个人号，只有 1 条原创推文，内容是测试 @ubik_gold 创作工具，没有新项目或可参与的早盘动作。）, @crossfundxyz（该跨链聚合协议于 2025-08 上线，$CFPX 已流通并持续回购销毁，因此不属于极早期，也没有可参与的发行窗口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3148)：ufNext=2598, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
