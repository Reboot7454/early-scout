# RESULT R3081

- 时间：2026-12-17 07:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 144.964 -> 144.795 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2365 -> 2415 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=74 nonNft=72 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2887735)

## 新收录 (1 张)

- glooplaunch｜Gloop｜@GloopLaunch｜台子/Meme｜focus:false｜links.x=https://x.com/GloopLaunch｜官号仅1条推文、17粉、0 fwing，发布带视频的 Solana memecoin 发射台并已开放使用，属极早期仍可参与的台子。

## 观察 / 拒绝

- watch (2): @swissjack888（没有简介，也没有项目定位，近期只有 1 条纯图片推文，无法确认它是项目官方账号；本轮列为观察，等该账号发文确认后再判断是否建卡。）, @OnzoreAI（这是 AI/具身智能 R&D 项目的官方账号，但目前 0 条推文，没有 mint、公示、白名单或其他可参与线索；按门槛本轮不建卡，列为观察，等该账号开始发文后再填补判断依据。）
- reject (31): @ret2jazzy（安全研究员个人号（@zellic_io / @v12sec），推文都是 CTF 与形式化验证讨论，不是项目官方账号，也没有任何预售或 mint 线索。）, @KambingBasih（这是个人使用 Meteora DLMM 做市和收益记录账号，晒 LP 收益与止损心得，不是项目官方账号，也没有任何新币发行或可参与发售。）, @samuel_vvvv（Genius.fun / @GeniusTerminal 创始人个人账号，不是项目官方账号；推文仅征集产品功能意见，没有 mint 或预售事件。）, @RayLiuApeHK（个人 KOL 账号，近期只发 $AGE、ETHGas 拉新邀请链接和空投晒图，不是项目官方账号，也没有极早期项目发售。）, @Ape1926（BAYC 持有人/Bored Vodka 品牌个人号，内容是持仓与身份晒图，不是极早期项目官方账号，也没有发售线索。）, @stefan_contiero（生成艺术家个人账号，作品《Effimero》9 月已在 artblocks 开 mint 并展示，属于已发售作品，不是极早期可参与打新。）, @JanRobertLeegte（老牌网络艺术家个人账号，近期内容为回顾展与已有作品（Orbits/Wanderer）链接，没有极早期可参与发售。）, @johnzettler（Kraken 产品负责人个人账号，推文是公司已上线产品（Onchain Borrow、EURC 金库）的宣传，不是极早期项目官方账号。）, @SpiderPool_com（2014年起运营的老牌矿池、约占全网8%算力，属成熟基础设施而非极早期打新项目，NAT联合挖矿已落地。）, @musinoot（链上投研自媒体/KOL号（Run @xlayerzh），非项目官方推特，发的是解读与观察而非首发或募集。）, @crypto_ninjas（新闻资讯媒体站（cryptoninjas.net），只做行情与标准科普解读，非项目官号，不收。）, @extendedapp（已发币上线的永续合约 DEX：XTEN 已流通并在做回购销毁、质押与验证者计划，属成熟项目而非极早期。）, @EMPEROR158519（个人分析师号，仅转发跟评 TapeOut/BEM 生态，非项目官方推特，也非仍可参与的早期首发。）, @93bitmap（个人KOL/硬件开发者号，讨论 $BEM 加仓与 TapeSmart 进展，属个人号且 BEM 已流通，非项目官号首发。）, @pacifica_fi（永续合约 DEX 已上 Arbitrum 主网并大规模运营（Print、Neptune 等），代币/积分活动已过早期，非极早期打新。）, @OndoPerps（Ondo 旗下永续平台，已上线且累计成交量超百亿、Season 1/2 奖励在发，属成熟上线项目。）, @dYdX（老牌 DeFi 永续协议官方号，v4 已运行多年，当前推文仅为联盟返佣与 USDC 迁移公告，非新收录。）, @edgeX_exchange（已上线运营的永续合约交易所，有代币空投与交易活动，非极早期可参与打新。）, @tradeparagon（已在 Hyperliquid 上线多市场永续产品，属成熟运营项目。）, @popdex_（已运营三个月、有交易量与奖励活动，属成熟永续 DEX。）, @risextrade（已上线多资产永续交易并有积分分发，属成熟项目。）, @PhoenixTrade（Solana 上已上线永续交易所，运营成熟。）, @bulktrade（已上线多市场永续交易，属成熟运营项目。）, @DecibelTrade（Aptos 上已上线永续交易所，累计交易量 100 亿美元，成熟项目。）, @Poly_Perps（Polymarket 旗下已上线永续产品，属成熟平台衍生业务。）, @QFEX（已上线 24/7 永续交易并有奖励活动，属成熟运营项目。）, @perptools（DEXTools 官方永续 DEX，已上线并运营 Season 2，成熟项目。）, @Canborsa_DEX（已上线的 Canton 生态 perp DEX，累计交易量破 1 亿美元并有 Creator Program，属已运行项目而非极早期可参与打新。）, @MonacoTrading（Monaco 已在运行 frontier markets perp，公开 1 亿美元交易量与 docs 文档，属已上线交易台而非极早期。）, @ekidenfi（Ekiden V2 已上线可交易，Canton 上机构级 perp 与多抵押运行中，属已上线项目。）, @Hertzflow_xyz（HertzFlow 主网已运行、三季交易与流动性赛季完结，属已上线 perp 平台。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3082)：ufNext=2415, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
