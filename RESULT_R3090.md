# RESULT R3090

- 时间：2026-12-17 12:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 143.178 -> 142.998 | spendUsdEst≈0.1540
- smartFollow: {"calls": 18, "newHits": 8, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2815 -> 2865 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=95 nonNft=92 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2892778)

## 新收录 (1 张)

- usevelour｜Velour｜@useVelour｜打新｜focus:false｜links.x=https://x.com/useVelour｜官号仅 1 条推文、tw=1/fwing=2，发布视频预告「Soon on @RobinhoodCrypto」，定位明确且仍可参与，按极早期官号预告原文收录。

## 观察 / 拒绝

- watch (2): @kalaminus（官号 0 条推文、无官网无项目描述，仅出现在 Discord #alpha-1，信息不足先列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台官号，仍处测试网可参与，官号持续发布预告）
- reject (31): @isotrace_L2（Solana 暗池 DEX 已上主网、产品文档与终端齐备，属已上线基础设施，非代币/铸造打新机会。）, @Degotoken（代币已在 @degensafefun 上线并公开合约地址，属已发币上线项目。）, @Mizd1r（Solana 个人开发者号，主要自述在造 Runefi，属个人号不建卡。）, @getrunefi（代币 $RUNEFI 已上线 pump.fun、应用与借贷产品同日上线，属已发币上线项目。）, @TryHoodArch（Robinhood Chain 交易情报工具，已发行 $HOODARCH 代币并上线产品，属已发币的基础设施工具。）, @tastelabs（旧金山 AI 设计搜索初创官号（2025 年创建，已上线 API 与论文），非加密打新项目。）, @mecalor0x（土耳其语 NFT/mint 资讯 KOL 个人号，内容为点评他人项目，非项目官号。）, @ret2jazzy（安全研究员个人号（zellic/Cognition），与加密打新无关。）, @perptools（已上线运营的成熟 perp DEX（DEXTools 官方），非极早期项目）, @Tokenized99（Pi Network 社区 KOL/推广号，非项目官方号）, @crypto_ninjas（加密新闻媒体号，非项目官方号）, @AbsurdbunnyABSB（已发币老项目，内容为新闻搬运+自家代币推广）, @extendedapp（已上线成熟 perp DEX，已发 XTEN 代币）, @pacifica_fi（已上线成熟 perp DEX，刚登陆 Arbitrum，非极早期）, @OndoPerps（Ondo 旗下已上线成熟 perp 产品，Season 2 进行中）, @dYdX（老牌成熟 DeFi 协议官方号，非极早期）, @edgeX_exchange（已上线成熟 perp DEX，已发 EDGE 代币）, @tradeparagon（Paragon 是 Hyperliquid 上已上线的指数/永续交易台（para:2Y 等），官号只发行情与下架公告，不属于极早期可参与项目。）, @popdex_（PopDEX 已运营约三个月、峰值单日 $1B+、周奖励发放中，属于成熟永续 DEX 运营，并非极早期打新。）, @risextrade（RISEx 是 RISE 链上的成熟现货/永续交易台，背靠 Galaxy，官号只发新标的与积分分发，并非极早期项目。）, @PhoenixTrade（Phoenix 是 Solana 上已成熟运营的永续交易所（2023 年建号），近期仅为新上股票与外汇标的，并非打新。）, @bulktrade（BULK 是已上线交易的交易所，当前预告仅为“黑金”商品标的与 OLP 池，并非代币发行或早期参与机会。）, @DecibelTrade（Decibel 是 Aptos 上已累计 $10B 成交量的成熟链上交易所，只有交易激励与科普，并非极早期项目。）, @Poly_Perps（Polymarket Perps 是 Polymarket 的已上线永续产品，官号只做行情播报，没有早期参与窗口。）, @QFEX（QFEX 是已上线运营的股票、商品永续交易所，近期以亏损返现活动和线下见面会为主，并非极早期打新。）, @Canborsa_DEX（Canborsa 是 2021 年建号的 Canton 生态 DEX，已突破 $100M 永续成交量，并正在运行创作者活动，并非极早期项目。）, @MonacoTrading（Monaco 已累计 $100M 交易量，正在限制名额并在 Telegram 运营社群；它是成熟交易平台，并非极早期打新。）, @ekidenfi（Canton 上已上线 V2 的机构级永续 DEX，非极早期打新，属成熟基础设施。）, @Hertzflow_xyz（已跑完三季的永续/股票代币交易平台，属成熟台子，非极早期。）, @repponet（已发币并上线推理产品的 AI 评估基础设施，非极早期打新。）, @LayerZero_Labs（LayerZero 官方实体号，仅发 ZRO 增持公告，非打新项目。）
- 404/失效 (1): @OnzoreAI
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3091)：ufNext=2865, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
