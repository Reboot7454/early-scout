# RESULT R3098

- 时间：2026-12-17 16:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 141.665 -> 141.498 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 9, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 98 -> 148 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=93 nonNft=89 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=436, bytes=2925340)

## 新收录 (1 张)

- decohereproof｜Decohere｜@Decohereproof｜挖矿｜focus:false｜links.x=https://x.com/Decohereproof｜极早期官号（10 粉、建号 12-14）自宣 Robinhood Chain 首个量子 PoW NFT，明确 mint coming soon、无白名单可参与

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台（52 粉、建号 2026-11），Chikyū 测试网可创建/交易，背靠 @DogeOS 仍可参与）
- reject (32): @novariscrop（已上线运营的加密法币出金服务，非极早期打新项目）, @epochmachine（$EPOCH已迁移上线，属已发币老项目）, @stratosdotcash（$STRATOS已正式上线交易，属已发币项目）, @VantixAgents（$vantixAI已上线交易，属已发币项目）, @olayiwolabuilds（个人开发者账号，非项目官号）, @rumptycloud（云基础设施项目，属基础设施类不收）, @StaxenAI（$STXN已上线并运行Earn分发，属已发币项目）, @web4dotapp（$COMPUTE已发币且项目已运营，非极早期）, @smolemaru（个人艺术家/KOL账号，非项目官号）, @4rdiansyahh（Web3 KOL/内容创作者个人号，非项目官号）, @perptools（DEXTools 官方永续 DEX，已上线 LayerZero ATLAS 并做 Season 2 积分，项目成熟且非极早期）, @crypto_ninjas（加密新闻媒体号（cryptoninjas.net），只做资讯与链上解读，无可参与的一级机会）, @XRPDemons（XRPL 已铸造 NFT 账号且频繁为多项目发推广帖的营销号，无可参与的新机会）, @extendedapp（永续 DEX 已上线并有 $XTEN 代币、回购与验证者质押，属成熟老项目）, @pacifica_fi（永续 DEX 已在 Arbitrum 上线并有交易/活动，属成熟项目非极早期）, @OndoPerps（Ondo 旗下已上线的股票/商品永续平台，Season 2 进行中，属成熟项目）, @dYdX（老牌去中心化永续协议主号，仅发治理/迁移公告，早已上线）, @edgeX_exchange（成熟永续交易所，已发 $EDGE 空投并运行多期活动，非极早期）, @tradeparagon（Hyperliquid 上的 Power Perps/指数永续已正式上线且持续挂盘交易，属已上线成熟台子，非极早期、无可参与的新发行。）, @popdex_（Arbitrum 永续 DEX 已运行三个月、$120M+ OI 并进入 DefiLlama 前十，属成熟已上线平台，不在极早期收录范围。）, @risextrade（RISEx 现货与永续已上线大量股票/外汇/加密市场并持续发奖，属已上线成熟交易台，非极早期。）, @PhoenixTrade（Solana 上 100+ 资产永续已正式上线运营，属成熟交易台，不符合极早期、可参与的新收录门槛。）, @bulktrade（BULK 交易所已上线多市场并持续做宏观行情分发与流动性计划，属成熟已上线台子，非极早期。）, @DecibelTrade（Aptos 上全链交易所已累计 $10B 交易量、支持抵押借贷，属成熟已上线平台，不在极早期范围。）, @Poly_Perps（Polymarket 旗下永续产品已正式上线并持续挂盘（私募公司、算力、股票等），属成熟平台，非极早期。）, @QFEX（24/7 股票与商品永续交易所已正式运营并持续发放亏损返还奖励，属成熟台子，非极早期。）, @Canborsa_DEX（Canton 生态 DEX 已累计 $100M 永续交易量并持续办活动，属已上线成熟平台，非极早期、无可参与发行。）, @MonacoTrading（前沿市场交易平台已上线并有 $100M 交易量与完整文档，属成熟运营项目，非极早期。）, @ekidenfi（Canton 生态永续 DEX 已上线运营，V2 多抵押品和手机端预告属于现有产品迭代，并非极早期、仍可参与的新项目。）, @Hertzflow_xyz（主网已运行且测试网逐步关闭、四季活动全部结束，44K 粉丝的成熟永续协议，不属极早期可参与项目。）, @repponet（代币已在 Base 发行并持续回购销毁，Inference 产品正式上线，属已发币运营的老项目。）, @LayerZero_Labs（LayerZero 官方实体公告号，仅 2 条增持公告，属已发币的基础设施且无任何项目预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3099)：ufNext=148, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
