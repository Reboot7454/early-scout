# RESULT R3089

- 时间：2026-12-17 11:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 143.377 -> 143.211 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2765 -> 2815 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=77 nonNft=75 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2892250)

## 新收录 (3 张)

- greendalegame｜Greendale｜@Greendalegame｜打新｜focus:false｜links.x=https://x.com/Greendalegame｜官号极早期（tw=10、fwing=6）且有独立官网与视频预告，Early Farmers 招募官网/Discord 可直接加入，按极早期预热官号必收。
- sumiandwashi｜Sumi and Washi｜@sumiandwashi｜打新｜focus:false｜links.x=https://x.com/sumiandwashi｜12-16 新建官号（tw=2、fwing=0）、有独立域名 playspeed.gg 且两则推文均为视频预告，按极早期预热官号必收。
- o-spireclub｜Obsidian Spire Club｜@O_SpireClub｜打新｜focus:false｜links.x=https://x.com/O_SpireClub｜BNB Chain 官方 NFT 号，2026-11 新建，明确公告免费 mint 与白名单 GTD 开放招募（12-18 13:00 UTC）。

## 观察 / 拒绝

- watch (0): 无
- reject (31): @achionpf（bio 直接挂 pump.fun 合约，代币已上线交易，不属极早期可参与；仅发 meme 图帖预热，无 mint/白名单入口。）, @kalaminus（官号 0 条推文，无项目定位、无任何可参与信息，无法判断打新内容。）, @mecalor0x（土耳其语 NFT/打新 KOL 个人号（4653 帖），只评论他人 mint 与项目，非项目官方推特。）, @JanRobertLeegte（2012 年老牌网络艺术家个人号，发布个人作品与展讯，非新打新项目。）, @johnzettler（Kraken 产品负责人个人号，发布自家产品上线动态，非独立新项目。）, @ret2jazzy（安全研究员个人号，内容为 CTF 与 Zellic 离职动态，无代币或打新项目。）, @KathalynDo（营销顾问个人号，内容为职场/创业吐槽与接单，与加密打新无关。）, @KambingBasih（Meteora DLMM 做市晒单号，仅记录个人 LP 收益与策略，无项目发行或可参与打新入口。）, @perptools（DEXTools 官方永续 DEX，产品已上线并已接入 LayerZero ATLAS，属成熟运营期项目，非极早期可参与。）, @Tokenized99（个人号兼 Pi/手机挖矿推广，主打邀请码返利，非项目官方号且非可参与早期发行。）, @crypto_ninjas（加密新闻媒体号，只做资讯与行情解读，无项目发行或早期参与入口。）, @AbsurdbunnyABSB（$ABSB 代币已发行多年，账号现以新闻搬运加导流 DBTC 为主，老项目不收录。）, @extendedapp（Extended 为成熟 perp DEX，XTEN 已发行并运行回购销毁与质押，属已上线项目。）, @SaimunSiam03（个人 KOL 号，内容为 TapeOut/$BEM 持仓喊单，非项目官号。）, @pacifica_fi（Pacifica 已上线 Arbitrum 主网永续产品，运营成熟，非极早期可参与。）, @OndoPerps（Ondo Perps 已上线运营，黄金永续累计成交超 100 亿美元并进入 Season 2，非早期。）, @dYdX（dYdX 为长期运营的老牌永续协议，内容为治理与参数变更，非极早期项目。）, @edgeX_exchange（官方账号自2023年就存在，已有$EDGE代币与持续空投活动，属于已经上线的成熟永续合约平台，不是极早期且仍可参与的项目。）, @tradeparagon（官方账号于2025年11月创建，已在Hyperliquid上运行多个股票和利率永续市场，并发布下架结算公告，属于已经上线运营的产品，不是极早期。）, @popdex_（已运行三个月，开放利息超过1.2亿美元、成交额超过10亿美元，是Ambassador奖励正在进行中的成熟平台，不属于极早期收录对象。）, @risextrade（在RISE链上已经上线多只股票永续和积分发放，属于Galaxy支持的成熟在营衍生品平台，不是早期打新。）, @PhoenixTrade（Solana上已上线100多个资产的永续合约，是成熟交易所，假日活动只是运营营销，不是极早期发行。）, @bulktrade（项目已经上线，并24/7交易宏观资产的永续合约；周五新增原油基准和OLP池只是产品迭代，不是新项目开盘。）, @DecibelTrade（Aptos上已上线十个月、成交额达100亿美元的全链上永续交易所，属于成熟项目，不是极早期。）, @Poly_Perps（这是Polymarket官方延伸的永续产品，已上线多资产交易并持续发布行情播报，属于成熟平台的新产品线，不是极早期打新。）, @QFEX（项目已经上线，24/7提供50倍杠杆的股票和商品永续交易，并开展亏损返还活动，属于成熟交易所，不是极早期。）, @Canborsa_DEX（在Canton Network上已经上线，并突破1亿美元永续成交额，官方账号自2021年运营且有6400多条推文，属于老项目，不是极早期。）, @MonacoTrading（已上线运营的 frontier markets 永续交易平台，官号自述 10 亿美元成交量、quickstart 文档公开，属成熟产品而非极早期可参与新盘，也无 mint/预售事件，不收。）, @ekidenfi（Canton 上机构级 perps 已上线 V2 并接入 trUSD 抵押，官号仅预告手机端 coming soon 属产品迭代，项目已成熟且无新代币/mint 发行，不满足极早期门槛。）, @Hertzflow_xyz（主网已上线、Season 1–3 交易与流动性赛季全部结束，官号当前只做股票交易推广与 Genesis Vault 绑定 X，属成熟永续平台而非极早期可参与新盘，不收。）, @repponet（已在 Base 发币（REPPO 持续回购销毁）、推理产品与 Eval API 已产生 ARR，属已上线 AI 基础设施，既非极早期也无参与型新盘，按已发币/基础设施规则不收。）
- 404/失效 (1): @OnzoreAI
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3090)：ufNext=2815, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
