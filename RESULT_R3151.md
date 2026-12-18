# RESULT R3151

- 时间：2026-12-18 18:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 59（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 34）
- GetXAPI: balance_total 132.321 -> 132.262 | spendUsdEst≈0.0570
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2748 -> 2798 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=4 nonNft=1 | keywordSentToDs=7 | nonKwSentToDs=10 (probed=21)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=17 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=435, bytes=2940079)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @PRH_Labs（官号极早期仅有官网、无推文与公告；无任何可参与信息，待首次预告）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain 首个后量子 NFT 发射台，官号亲宣 Genesis 免费 mint 与 WL 开放，极早期仍可参与）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain 首个后量子 NFT 发行平台，官号确认 12/18 免费 Genesis mint 并开放 WL 与测试网榜单，极早期仍可参与。）
- reject (21): @mhizzy_bby（个人日常/自拍类 KOL 号，无项目、无任何 mint 或参与入口）, @Crypto_Nerrd2（被停权重开的小号 KOL，仅喊单已上线 meme（$ETCHY），非项目官号）, @fiatovershadow（仅 1 条原创推文且为已上线 pump.fun 币喊单，非项目官号）, @LeeJacobs（LongJourneyVC 投资人个人号，内容为基金理念，非打新项目）, @H1G3GMGN（个人开发者做 GMGN 提醒插件的工具号，非发射台/项目方）, @btcbigshort（中文交易观点/行情号，「coming soon」指价格非 mint，非项目官号）, @0xStorm（个人 meme 喊单号，推已上线 pump.fun 币「Neet world order」）, @ThalexGlobal（2020 年成立的成熟期权/期货交易所，非极早期打新）, @HyperionDeFi（美股上市 Hyperliquid DAT 公司($HYPD)，已运营多季度，非极早期打新）, @LiquidiumWTF（已上线运营的 Ordinals/NFT 借贷协议，非极早期打新）, @chonksxyz（已发售多代、上线 CHONKSCAPE 的 NFT 老项目，非极早期）, @colinarms（Paragraph 创始人个人号，内容为个人项目与 AI 工具，非打新项目）, @paragraph_xyz（已运营多年的内容/SEO 平台官号，非极早期打新）, @dangertesting（软件文化媒体公司号，非代币首发项目）, @inscribenow_io（2023 年起运营的 OG Ordinals 发射台，属老项目，非极早期）, @LiquidiumWTF（成熟运营的 Ordinal/NFT 借贷平台，产品早已上线并有 15k+ 推文，不属于极早期打新。）, @chonksxyz（2024 年起的成熟 NFT/玩具类项目，游戏 CHONKSCAPE 已上线，无新 mint 或早期待参与机会。）, @colinarms（个人号（Paragraph 创始人），不是项目官号，不符合收录主体。）, @paragraph_xyz（成熟 AI 内容服务平台，无代币发行或极早期参与机会。）, @dangertesting（媒体与软件研究机构账号，无代币或 mint 计划，不属于打新标的。）, @inscribenow_io（2023 年起的成熟 Ordinals 发行平台，当前无新开盘项目，属于老项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3152)：ufNext=2798, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
