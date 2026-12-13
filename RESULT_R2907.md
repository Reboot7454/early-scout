# RESULT R2907

- 时间：2026-12-13 16:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 37.14 -> 36.976 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 15, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3016 -> 3066 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=71 nonNft=65 | keywordSentToDs=20 | nonKwSentToDs=7 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2913797)

## 新收录 (1 张)

- minetrapad｜Minetra｜@minetrapad｜台子/Meme｜focus:false｜links.x=https://x.com/minetrapad｜今日创建的Elysium定制发射台，极早期且官号已发预告。

## 观察 / 拒绝

- watch (0): 无
- reject (26): @sadbryce（Turnkey 联合创始人的个人账号，属于安全基础设施公司，没有代币发行或打新预告）, @swunicorn（Creatorgen 创业者的个人账号，做 AI 创作者工具，没有代币发行预告）, @tj_littlejohn（Tapkit 开发者个人号，做 iPhone agent，不是加密打新代币项目）, @ryanli（SurfAI/Logits 创始人个人号，做 AI 金融研究，没有代币发行预告）, @shan3v（个人开发者号，做卫星模拟、Tesla 模拟等玩具项目，不是打新代币项目）, @JetJadeja（tiny.xyz 交易平台已 beta 上线并有真实成交，属个人技术号主导，非极早期打新）, @HoodRichies（Robinhood NFT 类 KOL 个人号，只发 giveaway 与转推，非项目官号）, @DiscoveryAlert（股票与矿业提醒订阅服务，仅表示 coming soon，属股票行情类分析，不是加密打新）, @tesoro_wtf（Robinhood Chain 发射台，$TORO 已发币上线并上 GeckoTerminal，非极早期）, @longbowlend（Robinhood Chain 借贷协议，产品已上线多个市场，没有新代币发行预告）, @perps（Solana永续合约资讯/排行榜聚合号，非打新项目且无发行预告）, @crypto_ninjas（加密新闻媒体号，仅科普CAS20标准，按规则不收）, @0xHedgehood（已上线运行的代币化股票期权协议，非极早期打新）, @newonpolsia（AI建站平台用户公告机器人号，非加密打新项目）, @GldstnOnChain（已发币上线运行的Robinhood链基金/铸造项目，非极早期）, @flarememecoins（Flare生态meme币数据核查/资讯号，非项目方发行）, @rooqtrade（已发币($ROOQ)并上线测试的隐私永续DEX，非极早期）, @NoosProtocol（已发币上线运行的AI Agent结算项目，非极早期）, @lumeotechnology（已发币($LUMEO)并上线产品的品牌生成工具，非极早期打新）, @AbsurdbunnyABSB（已发币老项目，内容为行情搬运+软文推广DBTC，非极早期）, @Payward（Kraken母公司，成熟金融基础设施，非极早期打新。）, @idlexnetwork（GPU算力网络，已有代币和产品，基础设施非打新。）, @pantheonvaults（创作者指数金库已运行6个月，非极早期打新。）, @qivaliseu（欧元稳定币项目，已发布白皮书并开始发行，非打新。）, @Anchorage（老牌加密托管银行，非极早期打新。）, @RWA_xyz（RWA数据平台已成熟，非极早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2908)：ufNext=3066, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
