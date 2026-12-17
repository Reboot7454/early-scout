# RESULT R3088

- 时间：2026-12-17 11:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 143.586 -> 143.41 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2715 -> 2765 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=95 nonNft=91 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=412, bytes=2889089)

## 新收录 (5 张)

- tapfamily｜Tap｜@tapfamily_｜打新｜focus:false｜links.x=https://x.com/tapfamily_｜官号自曝「A tap-based prediction market on BNB Chain… Soon」，创建 12-15 仅 1 条推文，属极早期官号预告，无钟点不构成排除。
- resetonmeteora｜reset｜@resetonmeteora｜台子/Meme｜focus:false｜links.x=https://x.com/resetonmeteora｜官号简介明确为 @MeteoraAG 驱动的公平发射台并挂独立官网，创建 12-07 极早期仍可参与，非第三方转述。
- etch404｜404｜@Etch404｜打新｜focus:false｜links.x=https://x.com/Etch404｜官号简介即产品定位（Bitcoin Runes 刻印 + Solana 领 relic + ERC404 式平台，关联 @EtchyDotFun），创建 12-15 极早期，属官号自己说话。
- blooponink｜Bloop｜@BloopOnInk｜台子/Meme｜focus:false｜links.x=https://x.com/BloopOnInk｜Ink 链官号级发射台，官网 thebloop.ink 已上线且连续发图文预热 $INK 与 Launch 功能，创建 12-15 极早期仍可参与。
- bonsaipad｜Bonsai Launchpad｜@bonsaipad｜台子/Meme｜focus:false｜links.x=https://x.com/bonsaipad｜极早期 Solana 发币台，官号昨日新建并已上线可交易，后量子卖点仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期可编程发币台，官号规模小，仍在测试网且可参与，符合收录。）
- reject (28): @sumiandwashi（官号明确为 Playspeed 开发中的双狐冒险游戏，无代币/发射线索，按「游戏仍不收」排除。）, @kalaminus（0 条推文、简介为空泛「mir nicht」，无任何项目定位或官网，疑为个人号。）, @mecalor0x（土耳其语 KOL 个人号，内容为对 halfface/civviesart 等第三方 mint 的评论，非项目官方推特。）, @Greendalegame（Solana 上像素农场游戏，官号内容为玩法与 collab 招募，按「游戏仍不收」排除（Grain 仅为游戏内进度）。）, @JanRobertLeegte（荷兰网络艺术家个人号，内容为艺术史回顾与 OpenSea 作品，无打新/发射线索。）, @johnzettler（Kraken 产品负责人个人号，发布 Kraken 产品上线与行业评论，非可参与的打新官号。）, @perptools（DEXTools 旗下已上线的老牌 perp DEX，非极早期，无法在上线前参与。）, @Tokenized99（个人挖矿推广 KOL，并非项目官方极早期账号。）, @crypto_ninjas（加密新闻资讯媒体号，并非极早期项目官方。）, @AbsurdbunnyABSB（$ABSB 是已发行 Meme，内容多为行情搬运与软文带货，并非早期打新。）, @extendedapp（已上线 perp DEX 并发行 XTEN 代币，属于老项目，非极早期。）, @pacifica_fi（已在 Arbitrum 上线的成熟 perp DEX，35k 关注，非极早期。）, @OndoPerps（Ondo 旗下 perp 平台，已有 $10B 成交量和 Season 2，非极早期。）, @dYdX（知名成熟 DeFi 协议官方号，非极早期，不收。）, @edgeX_exchange（已上线成熟的 24/7 股票、商品永续交易所（5万关注、已发 $EDGE 空投），非极早期，没有可参与的新 mint/预售。）, @tradeparagon（Hyperliquid 上成熟盘前/利率永续产品（$2Y、$10Y、HYPE²），已长期运营，非极早期，没有可参与的新发行。）, @popdex_（已上线三个月的成熟永续 DEX（$1B+ 单日峰值、$2M+ 已返还），非极早期，没有新 mint/预售可参与。）, @risextrade（@risechain 上已上线成熟的股票/外汇永续平台（3.8 万关注、积分周报长期运行），非极早期，没有新发行。）, @PhoenixTrade（Solana 上已上线成熟的永续交易所（3.6 万关注、100+ 资产），仅节日活动与上新，非极早期，无新发行。）, @bulktrade（已上线成熟的 24/7 全球市场永续交易所（4 万关注），仅大宗商品新上线预告，非极早期，无新发行。）, @DecibelTrade（Aptos 上已上线成熟全链交易所（$10B 成交量、2.6 万关注），非极早期，没有新 mint/预售。）, @Poly_Perps（Polymarket 官方永续产品，已上线运营（私募与算力永续等），属成熟平台延伸，非极早期，无新发行。）, @QFEX（已上线成熟的 24/7 股票/指数/商品永续交易所（1 万关注、50x 杠杆），仅上新与赔付活动，非极早期。）, @Canborsa_DEX（Canton 上已上线成熟的 AllFi 永续 DEX（$100M 成交量、6401 推），属于创作者的运营活动，非极早期。）, @MonacoTrading（前沿市场交易平台已上线运营（自报1亿美元成交、999人TG、文档齐备），属成熟产品非极早期打新。）, @ekidenfi（Canton 上机构级永续所 V2 已上线并接入 trUSD 抵押，属成熟产品非极早期。）, @Hertzflow_xyz（主网 Arc 已上线、前三季活动结束，股票/永续交易在跑，属已上线老项目。）, @repponet（代币已发并持续回购销毁、推理产品已上线且有ARR收入，属已发币成熟项目。）
- 404/失效 (1): @OnzoreAI
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3089)：ufNext=2765, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
