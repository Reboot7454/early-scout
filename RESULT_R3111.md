# RESULT R3111

- 时间：2026-12-17 22:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 139.197 -> 139.036 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 748 -> 798 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2923363)

## 新收录 (1 张)

- tapetokfun｜TapeTok｜@TapeTokFun｜Tape/电路｜focus:false｜links.x=https://x.com/TapeTokFun｜TapeOut/TapeRelay 生态极早期官号（推文仅 10 条），全链上 AI 短剧平台已可访问并自由上传、观看，是明确的早期可参与生态项目。

## 观察 / 拒绝

- watch (4): @proteustrade（域名 proteus.trade 与官号同日新建但 0 推文，官号未开口，按规则只能列观察。）, @whalynxyz（官号 0 推文、无任何预告或可参与动作，仅简介称做 Robinhood Chain 链上分析；无 Elysium 部署证据，暂列观察待首条官号预热。）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 12-08 新建、69 关注，AI agent swarm 已在 Elysium 上部署并进入 Precompiles 黑客松；dapp 免登录可试运行，极早期可参与。）, @Hansaonelysium（12-11 新建但 0 推文、无简介无官网，仅名字带 Elysium，无任何官方预告或可参与动作，先列观察等官号发声。）
- reject (29): @axusdao（2022 年 NFT alpha 合作 DAO，仅转发其他项目白名单与抽奖，自身无发行/参与入口。）, @DROPALPHAA（1499 推全为转推，官号零原创，无任何自身预告或项目定位。）, @RiolaAdri58499（中文个人号（仅 3 推、发红包/表情），非项目官号。）, @ReemarhRee（NFT KOL/个人号，只罗列他人 mint 清单，非项目官号。）, @vtoxyz（$VETO 已上线并在 DexScreener 推广，属已发币上线，按规则不建新卡。）, @coinanalyst（2014 年建的 0 推空号，无任何项目或参与信息。）, @PiterMOOON（2025 年 SKYNET meme 持仓/文化账号，代币已在 Jupiter 上线，非极早期项目官号。）, @babble_by_bryan（个人号（1 粉、0 推），无加密项目相关信息。）, @igaincurrency（个人交易者/KOL 号，内容是亏损吐槽与返佣链接，非项目官号。）, @perptools（DEXTools 旗下午星合约 DEX，项目已上线运营并进入 Season 2 积分与 LayerZero Atlas，属已上线老项目非打新。）, @crypto_ninjas（加密新闻/研究媒体号，日更行业资讯，无任何项目发行或参与入口，按规则媒介号不收。）, @extendedapp（Extended 永续 DEX 已上线运营，$XTEN 已发行并进入回购销毁阶段，属已发币上线项目，非打新。）, @Dog_Planet_ERC（2021 年起的多链 NFT/游戏项目，已有 DP/DPC/DPS 代币挖矿与铸造玩法，属老项目+游戏，按规则不收。）, @pacifica_fi（Pacifica 永续 DEX 已上线并在 Arbitrum 上原生运行，积分/抽奖活动运行中，属已上线运营项目。）, @OndoPerps（Ondo 技术支持的股票/商品永续平台已上线运营，Season 1 奖励可取、Season 2 已启动，属成熟上线项目。）, @dYdX（老牌去中心化永续协议，链上升级与迁移治理进行中，完全非极早期项目。）, @edgeX_exchange（已上线成熟 perp DEX（5万粉、$EDGE 已发空投、活动在跑），非极早期未发射项目。）, @tradeparagon（Paragon 已在 Hyperliquid 上线多年交易 TradFi 永续，属成熟项目非早期打新。）, @popdex_（PopDEX 已上线三月、$1B+ 交易量并有大使计划和奖池，属成熟平台。）, @risextrade（RISEx 已在 rise 链上线现货与永续，列出多只美股代码，属成熟平台。）, @PhoenixTrade（Phoenix 已在 Solana 运营逾百资产永续，属成熟 DEX 非早期项目。）, @bulktrade（BULK 已上线并运行 OLP 流动性池与宏观永续，属成熟平台。）, @DecibelTrade（Decibel 已在 Aptos 上线并累计 $10B 交易量、有代币激励，属成熟平台。）, @Poly_Perps（Polymarket Perps 为 Polymarket 体系内已上线永续产品，非早期未发行项目。）, @QFEX（QFEX 已上线运营 24/7 股票永续，有返佣活动和线下活动，属成熟平台。）, @Canborsa_DEX（Canborsa 已有 $100M 永续交易量与创作者计划，2021 年创建，属成熟项目。）, @MonacoTrading（已上线的 perp/frontier markets 交易平台，有 1 亿美元成交量和完整文档，不是极早期项目，也没有打新参与动作。）, @ekidenfi（Canton Network 上机构级 perp 已上线并有 2200 万美元成交量，不属于极早期，也没有打新动作。）, @Hertzflow_xyz（测试网已关闭、主网 Arc 已上线，并有 219K 用户和 46 亿美元成交，属于成熟运营阶段，非极早期。）
- 404/失效 (1): @stacdotfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3112)：ufNext=798, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
