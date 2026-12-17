# RESULT R3082

- 时间：2026-12-17 08:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 159（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 144.763 -> 144.592 | spendUsdEst≈0.1570
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2415 -> 2465 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=92 nonNft=87 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2887931)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @swissjack888（Discord #alpha-1 捕获，但原创仅 1 条图片短链、无项目定位与官网，先列观察待官号明示。）, @OnzoreAI（名称/简介指向具身智能 R&D 项目且被 #alpha-1 捕获，但 0 推文、无官网无预告，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（仅 26 推、48 粉），DogeOS 官方背书的可编程代币发射台，Chikyū 测试网已开放创建/交易与 TG 社区，仍可参与。）
- reject (31): @mecalor0x（土耳其打新 KOL 个人号，非项目官方，仅转述 halfface 等他人 free mint，按个人号不建卡。）, @KambingBasih（Meteora DLMM 个人 LP 晒收益与策略号，非项目官方，无任何打新或发射信息。）, @kalaminus（奥斯汀个人号，仅 2 条原创推文，无项目定位、官网或打新信号。）, @samuel_vvvv（创始人个人号（Genius.fun/leequid），产品已上线且近 3 月无新动作，非项目官号。）, @RayLiuApeHK（香港个人收藏/分享号，内容为推荐链接空投与 NFT 持仓，非项目官方。）, @Ape1926（BAYC 藏家与 Bored Vodka 品牌个人号，内容为信仰/RWA 品牌，无任何打新。）, @stefan_contiero（生成艺术家个人号，Effimero 已于 ArtBlocks 完成 mint，非极早期且非项目官号。）, @JanRobertLeegte（荷兰网络艺术家个人号，内容为作品、展览与历史回顾，无任何打新或发射预告。）, @musinoot（个人链上投研KOL号（莫信），发布解读类内容，非项目官方账号，不收。）, @crypto_ninjas（加密新闻媒体站，只做资讯报道，非项目官号，按规则不收。）, @extendedapp（XTEN 已发行并进入回购销毁与质押阶段（已认领 2.8 亿枚），属已上线项目，非早期。）, @EMPEROR158519（TapeOut 社区成员/分析型个人号，非项目官号，且 $BEM 早已流通。）, @93bitmap（个人加仓/硬件开发者号，非官方，$BEM 已上市交易（市值约 3M），非早期。）, @pacifica_fi（perp DEX 已上线 Arbitrum 主网并开放交易，代币与产品均已成熟，非极早期；perp 类亦硬排除。）, @OndoPerps（已上线运营并完成 Season 1、进入 Season 2，黄金合约累计成交 100 亿美元，成熟项目非早期。）, @dYdX（老牌 DeFi 协议官号，v4 链与代币早已成熟运营，非极早期新项目。）, @edgeX_exchange（已上线运营的 perp 交易所，且已完成多轮 $EDGE 空投发放，非极早期。）, @tradeparagon（Perp 平台已上线运行（Power Perps、para:2Y 等在 Hyperliquid 正常撮合），属已运营产品，非极早期可参与新盘。）, @popdex_（PopDEX 已运营三月、成交破十亿并持续发放大使/交易奖励，属成熟上线产品，非极早期新收录对象。）, @risextrade（RISEx 已上线多标的股票永续并跑完 21 周积分活动，属成熟交易所，非极早期新盘。）, @PhoenixTrade（Phoenix 已在 Solana 上线 100+ 资产永续并日常上新，属已运营平台，非极早期打新对象。）, @bulktrade（BULK 已上线大宗与指数交易并运行流动性池招募，属已运营交易所，非极早期新盘。）, @DecibelTrade（Decibel 已在 Aptos 上交易十个月、成交破 100 亿美元，属成熟上线产品，非极早期。）, @Poly_Perps（Polymarket Perps 已上线多资产永续并实时行情播报，属已运营产品，非极早期新盘。）, @QFEX（QFEX 已上线 50 倍杠杆股票/指数永续并开展亏损返还奖励，属成熟交易所，非极早期。）, @perptools（PERPTools 已是 DEXTools 官方永续 DEX 并上线 LayerZero Atlas、开启 Season 2，属成熟平台。）, @Canborsa_DEX（Canborsa 已上线 Canton 链 AllFi 永续、成交破 1 亿美元并办创作赛，属成熟平台，非极早期。）, @MonacoTrading（项目已运行且核心产品上线，称累计成交1亿美元，Telegram成员名额也快满，极早期参与窗口已过，因此不收录。）, @ekidenfi（Ekiden V2 已上线交易并接入 trUSD 抵押，属于运营中的 Canton 永续合约 DEX，不是仍可参与的极早期项目。）, @Hertzflow_xyz（已完成三季交易与流动性周期，并有 YZi Labs 背书、4.4 万粉丝，属成熟运营项目，非极早期，营收或分发阶段已过。）, @repponet（REPPO 代币已在 Base 发行，并运行持续回购销毁与营收披露（Eval API 38 万美元 ARR），属已发币上线项目，不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3083)：ufNext=2465, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
