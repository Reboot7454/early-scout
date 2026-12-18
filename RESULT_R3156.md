# RESULT R3156

- 时间：2026-12-18 21:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 132.059 -> 132.015 | spendUsdEst≈0.0410
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2998 -> 3048 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=432, bytes=2937048)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @chexx_bet（已运营多年的线上博彩/菠菜站，推特2591条、非打新项目，属老项目且非加密一级机会。）, @mhizzy_bby（个人/KOL号，发GM、生活段子与视频，无任何项目或代币预告，非官方项目号。）, @MazeOfGains（Onchain Heroes 生态游戏迷宫项目，官号称即将迁移到 Ink 重开；游戏类按规不收。）, @LeeJacobs（Long Journey VC合伙人个人号，讨论投资理念与人物，无项目打新信息。）, @H1G3GMGN（个人开发者发布GMGN钱包监控插件（GitHub开源），非项目官号也非发射台。）, @btcbigshort（中文交易KOL个人号，发观点与生活内容，声称'4000+ coming soon'指行情非项目发行。）, @0xStorm（个人号反复喊单已上线pump.fun的NEET代币，属已发币老项目与个人喊单。）, @ThalexGlobal（成熟加密衍生品交易所，2020年至今持续运营，非极早期打新项目。）, @HyperionDeFi（美国上市Hyperliquid概念公司（$HYPD），已发币挂牌并披露季报，非极早期。）, @ScalpingX（交易行情快讯/策略机器人号，输出清算图与宏观要闻，非项目方也非发射台。）
- 404/失效 (2): @hoodopsNFT, @ScrapCage
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3157)：ufNext=3048, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
