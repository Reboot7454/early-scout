# RESULT R3084

- 时间：2026-12-17 09:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 161（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 144.378 -> 144.205 | spendUsdEst≈0.1590
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2515 -> 2565 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=93 nonNft=88 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=65)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=411, bytes=2885766)

## 新收录 (1 张)

- sznfun｜SZN｜@SZNFUN｜Elysium 生态｜focus:false｜links.x=https://x.com/SZNFUN｜Elysium 链上极早期项目，官号成立仅数日并已发预告、SZN 01 刚上线仍可参与，合「Elysium 生态」收录。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期可编程代币发射台官号，社群刚开放、处测试网阶段仍可参与，符合极早期发射台收录标准。）
- reject (32): @KambingBasih（Meteora DLMM 流动性做市个人号，无项目/代币发行，非打新标的）, @kalaminus（无任何推文、无项目信息，无法判断为打新项目）, @mecalor0x（土耳其语 NFT/空投资讯 KOL，仅转述他人 mint，非项目官号）, @tubterfly（自建 Octlets NFT 已 mint live 上线，非极早期未开盘项目）, @RayLiuApeHK（个人 KOL 号，仅转发 ETHGas 等第三方活动，非项目官号）, @Ape1926（Bored Vodka 品牌个人号，无打新/发行计划）, @stefan_contiero（生成艺术艺术家个人号，Art Blocks 作品已 mint live，非打新项目）, @JanRobertLeegte（网艺艺术家个人号，仅分享作品与展览，无打新发行）, @johnzettler（Kraken 产品负责人个人号，发布的是 Kraken 既有产品，非极早期打新）, @ret2jazzy（安全研究员个人号，CTF/审计内容，非打新项目）, @crypto_ninjas（加密新闻媒体号，只发新闻解读，非发射台或项目官号，按规则不收。）, @extendedapp（Perp DEX 已上线且 $XTEN 已发币并持续回购，属于已上线老项目。）, @pacifica_fi（Perp DEX 已在 Arbitrum 上线运营并有完整产品线，属已上线项目非极早期。）, @OndoPerps（Ondo 旗下 perp 平台已上线并累计巨额成交、正发行情活动，属已上线成熟项目。）, @dYdX（成熟老牌 perp DEX，官号只发协议公告，无任何早期打新机会。）, @edgeX_exchange（已上线 perp DEX，官号在发空投名单与活动，属成熟运营项目。）, @tradeparagon（已在 Hyperliquid 上线多市场 perps 并持续运营，非极早期打新项目。）, @popdex_（Perp DEX 已运行三个月、成交额破十亿并发放奖金，属已上线运营项目。）, @risextrade（已在 RISE 主网上运行的成熟现货/永续交易平台（周度积分发放、$BB/$SAMSUNG 等股票永续已上线），非极早期、非打新对象。）, @PhoenixTrade（Solana 上已成熟运营的永续平台（JPM/BofA/外汇等 100+ 资产已上线），属存量基础设施而非极早期打新。）, @bulktrade（BULK 交易所已成熟运营（宏观行情交易、OLP 流动性池已运行），本周五上大宗商品属常规上新，非极早期打新。）, @DecibelTrade（Aptos 上全链上交易所已累计 100 亿美元成交，功能与激励成熟，属存量基础设施。）, @Poly_Perps（Polymarket 官方衍生永续产品，已上线多资产交易，属成熟平台侧业务，非极早期项目。）, @QFEX（24/7 股票/指数/商品永续交易所已上线并运行返利活动，属成熟平台，非极早期打新。）, @perptools（DEXTools 官方永续 DEX，已在 LayerZero Atlas 上线并进入第二季积分，属存量基础设施。）, @Canborsa_DEX（Canton Network 永续 DEX 已累计 1 亿美元成交并办创作者活动，运营成熟，非极早期。）, @MonacoTrading（已累计 1 亿美元成交并开放文档与 TG 社群的前沿市场永续平台，属成熟运营，非极早期打新。）, @ekidenfi（Canton 上的机构级永续 V2 已上线运行并整合抵押品，属成熟平台；仅手机端 soon 属常规迭代，非打新。）, @Hertzflow_xyz（项目已主网上线，并完成三个赛季的交易，因此不属于极早期；它属于永续合约交易平台类基础设施，没有可供参与的新开盘窗口。）, @repponet（项目已经发币并持续进行回购销毁，推理产品也已在 12-13 上线，因此不属于极早期可参与的新盘。）, @LayerZero_Labs（这是 LayerZero 官方机构账号，ZRO 早已上线；该账号只发布国库增持公告，没有早期打新窗口。）, @caleb_banister（这是 LayerZero 联合创始人的个人账号，只发布日常闲聊，并非项目官方账号，也没有可参与的新盘。）
- 404/失效 (1): @OnzoreAI
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3085)：ufNext=2565, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
