# RESULT R3080

- 时间：2026-12-17 07:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 158（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 145.162 -> 144.984 | spendUsdEst≈0.1560
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2315 -> 2365 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=93 nonNft=88 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2888924)

## 新收录 (3 张)

- tradetheflow｜Caracal Finance｜@tradetheflow_｜台子/Meme｜focus:false｜links.x=https://x.com/tradetheflow_｜创始人官号自曝 caracal.fi 刚获 Solana Colosseum 黑客松赛道冠军并称「nearly ready」，属极早期可参与项目预告
- papertrade-xyz｜papertrade｜@papertrade_xyz｜台子/Meme｜focus:false｜links.x=https://x.com/papertrade_xyz｜官方账号自述首个 SP500 0 日到期市场已开盘、LP 预筹刚结束，整个交易与做市都在链上进行，仍处最初期且可参与
- plether-fi｜Plether｜@plether_fi｜台子/Meme｜focus:false｜links.x=https://x.com/plether_fi｜美元指数永续 DEX 主网刚上线、测试网交易赛获胜者费用分成刚启动，粉丝仅 2.3k，仍属极早期且可参与

## 观察 / 拒绝

- watch (4): @OnzoreAI（极早期具身智能 R&D 号，但零推文、无打新或 mint 线索，先观察）, @samuel_vvvv（宣传 genius.fun 与 GeniusTerminal 的创始人号，但近三个月无新预告、无发行安排，列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（26推/47粉，2026-11创建），DogeOS 生态可编程代币发射台，社区刚开放、测试网仍可参与，获 @DogeOS 背书。）, @Poly_Perps（Polymarket 旗下永续产品已上线，可实物参与但属大品牌成熟产品延伸，无打新/激励入口）
- reject (27): @kanjun（AI 公司 CEO 的个人号，发布 Honest Tech 文章，与代币打新无关）, @swissjack888（零原创推文、全为转推的 KOL 个人号，无项目官号预告）, @KambingBasih（个人 Meteora DLMM 晒收益号，无项目官号预告或可参与的发行）, @RayLiuApeHK（NFT 收藏者个人号，推文为返利链接与空投领取，非项目官号）, @Ape1926（BAYC 持有人/Bored Vodka 品牌个人号，无项目打新动作）, @stefan_contiero（生成艺术家个人号，Effimero 已在 Art Blocks 开盘，非极早期）, @JanRobertLeegte（互联网艺术老牌艺术家个人号，作品为开放版藏品类，无早期发行）, @SpiderPool_com（老牌矿池、贡献全网约8%算力并推进纳斯达克合并，非极早期新项目。）, @crypto_ninjas（研究型加密新闻媒体号，非项目官号，纯资讯解读不收。）, @extendedapp（XTEN 已发币并上线回购与质押，产品成熟，非极早期可参与项目。）, @pacifica_fi（产品已上线 Arbitrum 并可实盘交易，35k 粉成熟项目，非极早期打新。）, @OndoPerps（Ondo 旗下已上线永续产品，Season 2 进行中、累计成交超百亿，属成熟产品。）, @dYdX（老牌去中心化永续协议，内容以治理规则与链升级为主，非极早期项目。）, @edgeX_exchange（已上线运营的永续 DEX，正做跟单上线与空投补贴，非极早期打新。）, @tradeparagon（Power Perps 已上线 Hyperliquid 可实盘交易并持续上/下架市场，产品成熟非极早期。）, @popdex_（已运营三个月的永续 DEX，成交与 OI 规模大、在做大使激励，非极早期项目。）, @risextrade（已运行 21 周积分并累计数十亿美元成交，属成熟 perp DEX 非极早期）, @PhoenixTrade（Solana 成熟永续交易所，已上线多类资产合约，非极早期）, @bulktrade（BULK 已上线运行且有 OLP 做市池，仅新增商品合约，非打新阶段）, @DecibelTrade（Aptos 上永续 10 个月成交已达 $100 亿，属成熟项目）, @QFEX（QFEX 已上线 24/7 股票永续并跑多轮亏损返还活动，非极早期）, @perptools（PERPTools 已进入 Season 2 积分，5.5 万粉丝属成熟 perp DEX）, @Canborsa_DEX（Canborsa 永续成交已达 $1 亿、活动与创作者计划常态化，非极早期）, @MonacoTrading（官号自报已成交1亿美元、Telegram满员、docs已上线，产品成熟运营中，非极早期。）, @ekidenfi（Ekiden V2已上线交易、trUSD已作抵押，产品成熟，非极早期。）, @Hertzflow_xyz（Season1-3已结束、股票交易已上线，产品成熟运营中，非极早期。）, @repponet（代币已流通、回购销毁、推理产品上线且有$381K ARR，属成熟AI基础设施，非极早期。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3081)：ufNext=2365, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
