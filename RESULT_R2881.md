# RESULT R2881

- 时间：2026-12-13 03:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 48）
- GetXAPI: balance_total 41.034 -> 40.875 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1716 -> 1766 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=74 nonNft=69 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=65)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=436, bytes=2999179)

## 新收录 (1 张)

- backedfund｜Backed.fund｜@BackedFund｜台子/Meme｜focus:false｜links.x=https://x.com/BackedFund｜Base 上极早期代币发射台官号，仍可参与，属台子/Meme。

## 观察 / 拒绝

- watch (1): @candybookfun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Solana 极早期 NFT 发射台官号，已上 dApp Store、移动端 Coming soon，仍可参与。）
- reject (22): @Debot_Official（已上线多年的交易终端工具，本次仅为产品功能更新，并非极早期新盘。）, @eCalmAlpha（付费社群型 alpha 群，内容是喊单和推荐机器人，不是可参与的项目。）, @thib0ault（Polymarket 商务人员个人号，无任何自身项目或发行动作。）, @kubimensah（Gattaca/Titan Builder 创始人个人号，属基础设施讨论，无新盘可参与。）, @JReedRosenthal（Index Industries CEO 个人号，讨论资产指数化，无早期项目可参与。）, @Rjected（Tempo 工程师个人号，仅技术闲聊，无项目发行或参与入口。）, @wolfqing（中文个人号，内容为 AI 绘图 prompt 与融资科普，非项目方。）, @0xjoshglobal（个人账号，播客与杂谈为主，无自身可参与的早期发行。）, @0xtanishk（Tempo 核心开发者个人号，讨论账户抽象与签名，无发行可参与。）, @0xb17z（Coinbase AI 平台员工个人号，推文极少且无项目预告。）, @BreathOfEstova（像素MMORPG，Public Alpha已上线并有免费试玩，属已运营游戏，非极早期打新。）, @crypto_ninjas（行情新闻与研究媒体号，非项目官号，不收。）, @abtonmoy00（个人 KOL 号，主要推广 TapeOut 等项目，非项目官号。）, @DeVinci__Bot（Elysium 上的喊单/选币机器人，属工具类，非可参与打新项目。）, @playcambria（MMO 游戏且 $RSGP 已上线交易，非极早期打新。）, @rwaperp（已运营的 RWA 永续交易平台，12/11 起进入 reduce-only 且关闭入金，非早期且难参与。）, @NoosProtocol（NOOS 代币已发行并有主网排放/销毁，属已上线基础设施，非极早期打新。）, @Payward（Kraken 母公司级成熟金融基础设施，非极早期打新项目。）, @flarememecoins（Flare 链上 meme 币数据看板/日报号，非项目官号也无任何 mint 或预售，属数据工具类。）, @qivaliseu（欧洲银行联合的欧元稳定币，MiCA 白皮书已发布并已在以太坊发行 EURqi，属已上线机构稳定币。）, @Anchorage（2018 年成立的合规加密银行/托管基础设施巨头，非极早期项目也无发行参与窗口。）, @RWA_xyz（RWA 数据仪表盘/合规数据服务商，已与多家机构合作，无发行或可参与动作。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2882)：ufNext=1766, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
