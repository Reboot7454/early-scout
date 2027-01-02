# RESULT R3847

- 时间：2027-01-02 12:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 103.927 -> 103.914 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 144 -> 194 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=25 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=376, bytes=2991330)

## 新收录 (1 张)

- robinmonhq｜Robinmon｜@RobinmonHQ｜打新｜focus:false｜links.x=https://x.com/RobinmonHQ｜官号 2026-12-07 新建、仅 8 条推文，已公布 1/2 13:00 UTC 创世 NFT 铸造时间，项目仍可参与，因此符合收录条件。

## 观察 / 拒绝

- watch (3): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号自身表示代币尚未TGE，Season1空投和封闭beta仍开放参与，属极早期项目，因此收录。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是X Layer上的极早期发币台（launchpad），官方号自己发布一键发币与流动性锁定规则，任何人都可以参与，因此收录。）, @EMPEROR158519（TapeOut 生态构建者账号，Fusebox 9 条电路已在主网运行，TapeTape 已上线，但无新 mint 或预售窗口，列观察。）
- reject (24): @oslopraiz（这是 NFT 玩家兼 KOL 的个人账号，推文都是日常闲聊和转发他人项目，没有自家项目官号，也没有可参与的 mint 或预售。）, @Twinspalace（这是第三方 WL 和 alpha 汇总号，不是项目官方账号；它提到的 @whalesonink、@Wizart_INK 等项目要找官号另行核对，不替这个账号建卡。）, @ATLASDegens（这是 Ink 链的 NFT 官号，也算极早期，但 10 月 26 日已经 sold out 并停更两个月，现在无法参与，不符合极早期且仍可参与这一条。）, @KazzYuzaNFT（这是链上 trader 兼 KOL 的个人号（Lurk_Labs 创始人），分享的是别的项目的 alpha，不是项目官方账号，不收。）, @RebelAnts（这是 Robinhood 链上的 NFT 和游戏项目，3,333 枚于 1 月 1 日在 6 秒内售罄，现在只有持有人能参与，属于已上线和偏游戏类，不收。）, @XEvrenAksel（这是个人科技和时评账号，内容谈 AI 模型、欧洲生活和代码评测，与加密打新无关。）, @KanghailinA（这是中文 AI 电商带货日记号，记录用 AI 开店卖货，与加密资产或打新完全无关。）, @0xOuyk（这是中文个人 KOL/返佣号，推文是生活闲聊和「Gemini、Claude 收费群收付款」这类推广，不是项目官方账号。）, @RemyBlaireNews（这是纽约证券交易所财经主播的个人账号，发布宏观和行情新闻，属于媒体或个人号，不收。）, @jzl86（这是 Google DeepMind 研究员的个人账号，发布论文与学术讨论，不是加密项目，不收。）, @Treggs6（这是创始人个人号，谈的是行业观点与给同行背书，并非项目官号在发打新预告，也没有可参与的窗口，因此按个人号不收。）, @sonsofsatoshi0（这是BTC序数赛道的老项目官号，最新原创停在6月，只有品牌宣传和“Happy Sunday”一类问候，没有新的打新预告与可参与动作。）, @ZKProofport（这是GIWA上的隐私ZK基础设施，推文都是技术进展与生态集成，没有代币或mint参与窗口，按基础设施不收。）, @DogiDrc20（这是2023年公平发行的首个DRC20代币，已经上线并有一万多持有人，属于老项目，没有新的打新窗口。）, @colony_fund（$COLONY已经于16天前上线交易，并且持续讨论基金净值与回购，属于已发币项目，没有新的打新参与窗口。）, @BOCCHI_GDL（这是日本地下偶像团体的官方号，推文是演出与票务日程，与加密打新毫无关系。）, @SpringX_Finance（这是Monad上的收益与自动流动性协议，已经运行数月，推文主要是周报与矿池Season II说明，并非极早期项目，也没有新的参与窗口。）, @yanzhimin1987（这是个人KOL账号，推文是AI观察、生活与文化随笔，偶尔提到TapeOut，并非项目官方号，也没有可参与的打新窗口。）, @scout_sensei（纯 Web2 产品目录站，0 条推文，无任何加密资产或 mint 线索，不属打新雷达范围。）, @uncommongoods_（DMT-NAT 已在矿池分发的老资产宣传号，非新开盘或仍可参与的极早期项目。）, @gmk_julie（个人生活/烹饪号，21 条推文全为日常，无任何加密或打新内容。）, @cryptolution101（新闻/KOL 号，内容为 RUNES 数据播报与 $DOG 喊单，非项目官号且无新开盘。）, @xing8047（个人 KOL 号，20 条中仅两条纯链接推文，自述个人观点，非项目官号且无 mint/预告可参与。）, @0x_in4nn（个人推广号，仅两条 hype 推文围绕 $BEM 与 TapeOut 影片，无项目官号预告、无新 mint 窗口。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3848)：ufNext=194, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
