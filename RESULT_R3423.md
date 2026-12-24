# RESULT R3423

- 时间：2026-12-24 11:27 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 115.494 -> 115.49 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 763 -> 813 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=78 nonNft=77 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2933611)

## 新收录 (2 张)

- runebeedotfun｜Runebee｜@RunebeedotFun｜台子/Meme｜focus:false｜links.x=https://x.com/RunebeedotFun｜BNB Chain 极早期发射台（12-18 建号、164 粉），仍可参与发射，属台子/Meme 收录。
- starkfiapp｜StarkFi｜@starkfiapp｜打新｜focus:false｜links.x=https://x.com/starkfiapp｜这是极早期的项目官方账号：仅有 19 个关注者、36 条推文，并有独立官网与开源产品；面向 Starknet 的 DeFi CLI 和 AI agent 工具仍在快速迭代，并且仍可参与。

## 观察 / 拒绝

- watch (1): @Testnetly（测试网导航/指南平台，属工具号，自身无 mint 或发行预告。）
- reject (29): @Rollins_eth（NFT 研究者个人号，内容为他人项目体验与数据观察，非项目官号，无自有 mint/预售）, @RichieRich_xyz（社区与合作经理 KOL，内容为替他方 NFT 项目抽 GTD 白单，非项目官号）, @deepenfi（Ink 生态 DeFi 官号但 $DEEPEN 已发币流通并销毁，属已上线项目，非极早期打新）, @thenetwork_com（美国 people search engine，非加密项目，官号无原创推文，无任何打新线索）, @ryanthawks（个人投资人号，内容为 AI 编码工具评测，非项目官号、非加密打新）, @hm_arnold（Turnkey COO 个人号，发布公司产品科普，非项目官号、无打新节点）, @jonasgeiping（AI 学者个人号，讨论 ML 论文与代理科研文化，与加密打新无关）, @MinoicAI（工业 AI 初创公司号（非加密），只招聘、融资与算力演示，无代币或 mint）, @krrishd（个人号（@naturalpay），随笔与观点为主，非项目官号、无发行节点）, @PalashKusumwal（CashApp 产品经理个人号，20 条全为转推、无原创动态，非项目官号）, @rivool_finance（传统金融 B2B neobank，非打新；仅 1 条原创推文、其余全为转推。）, @maestrobots（成熟多链交易机器人产品，Maestro One 已上线且无新发射预告，非极早期打新。）, @dobprotocol（RWA 代币化基础设施，已成熟运营，属基础设施类不收。）, @goldenwhalevip（低价 Meme 币+已上线多链发射台，疑似存量项目营销，非极早期可参与。）, @unseendotmoney（$UNSEEN 已发币上线并持续销毁，产品成熟，非极早期。）, @nadoHQ（Kraken 团队做的成熟期现货/永续交易所，已上线运营，非打新。）, @fixedratescan（DeFi 固定利率数据看板（52 关注），属数据分析媒体号非发行标的。）, @pocketcoded（仅 @pocketappx 的吉祥物/个人号，仅 1 条旧推，无项目与预告。）, @tydroHQ（Tydro 已上线成熟产品，其 TVL 超过 $1B，并已接入 Kraken Pro，因此不属于极早期项目。）, @maxibitcat（这是个人 KOL 视角的比特币、Kaspa 评论账号，不是项目官方账号。）, @nexchain_ai（$NEX 预售已结束，代币已上 Uniswap 并可 claim，项目已发币上线。）, @zama_fhe（这是已废弃的旧账号，简介仅写 "Now @zama"，官号没有原创内容，也没有可参与动作。）, @ElanInsights（该账号属于数据快讯和分析类媒体，并非项目官方号，且没有参与性内容。）, @KairosGems（这是 Meme 币喊单和复盘频道，属于 KOL 号；它推荐的币已经涨过，不是项目官方号。）, @BullishCalls_（这是付费 TG 群导流的 Meme 币信号号，属于 KOL，不收录。）, @Immortal_ADP（这是空投资讯和推广频道，并非项目官方号，而且近期内容多为行情解读。）, @SOCKETProtocol（Socket 是已成熟运行多年的跨链路由基础设施，已上线多年，不属于极早期项目。）, @phantom_web3（个人Web3 KOL/社区管理员号，只发社区感悟与体验早期项目 @QuberaNetwork，无自有项目或代币发行，非极早期项目官号，不收录。）, @mayan（成熟跨链兑换协议官号，2022年起运营、产品已上线并与 Enso 等多方集成，非极早期、无未开盘 mint/预售，不收录。）
- 404/失效 (3): @https, @giwa, @vy_network
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3424)：ufNext=813, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
