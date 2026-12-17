# RESULT R3094

- 时间：2026-12-17 14:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 142.418 -> 142.26 | spendUsdEst≈0.1440
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3015 -> 3065 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=96 nonNft=93 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=34 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2910131)

## 新收录 (3 张)

- mutantcatsnfts｜Mutant Cats｜@MutantCatsNFTs｜打新｜focus:false｜links.x=https://x.com/MutantCatsNFTs｜官号明确预告明日免费 mint，BNB Chain 2000 供应，极早期可参与。
- degotoken｜Dego｜@Degotoken｜台子/Meme｜focus:false｜links.x=https://x.com/Degotoken｜极早期 meme 代币官号，已公布合约地址，仍处早期可参与。
- getrunefi｜Runefi｜@getrunefi｜打新｜focus:false｜links.x=https://x.com/getrunefi｜极早期 Runes 借贷平台官号，已发币并持续预告更新，仍处早期可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号活跃有预告视频，仍可参与。）
- reject (51): @poetQv（个人号，内容为 meme 币喊单与病毒话题，非项目官号。）, @PlayDGreed（游戏项目，按规则游戏类不收。）, @smolemaru（个人艺术家号，非项目官号。）, @postquantumgame（Play to Earn 游戏项目，游戏类不收。）, @4rdiansyahh（Web3 KOL 内容创作者，非项目官号。）, @tastelabs（AI 搜索 API 基础设施项目，非打新且非加密资产。）, @Mizd1r（个人开发者号，非项目官号。）, @poetQv（个人号，发的是已上线meme币推广，非项目官号。）, @PlayDGreed（游戏项目，按规则游戏类不收。）, @smolemaru（个人艺术家号，非项目官号。）, @postquantumgame（游戏项目，按规则游戏类不收。）, @4rdiansyahh（个人KOL/内容创作者号，非项目官号。）, @tastelabs（AI基础设施/API工具，非打新项目。）, @Mizd1r（个人开发者号，非项目官号。）, @ReaperMan78（老项目（2025年创建），NFT Launchpad生态，非极早期未开盘。）, @perptools（老项目perp DEX，已上线，非极早期。）, @blockrailHQ（基础设施/RPC工具，非打新项目。）, @useautonomo（代币$AUTONOMO已上线，产品已live，非极早期未开盘。）, @crypto_ninjas（新闻媒体/KOL号，非项目官号。）, @extendedapp（老项目perp DEX，已上线，非极早期。）, @kivotoken（挖矿奖励项目，非打新，且已运行较久。）, @pacifica_fi（老项目perp DEX，已上线，非极早期。）, @OndoPerps（老项目perp DEX，已上线，非极早期。）, @dYdX（老项目perp DEX，已上线，非极早期。）, @edgeX_exchange（老项目perp DEX，已上线，非极早期。）, @tradeparagon（老项目perp DEX，已上线，非极早期。）, @popdex_（老项目perp DEX，已上线，非极早期。）, @risextrade（老项目perp DEX，已上线，非极早期。）, @PhoenixTrade（老项目perp DEX，已上线，非极早期。）, @bulktrade（老项目perp DEX，已上线，非极早期。）, @DecibelTrade（老项目perp DEX，已上线，非极早期。）, @Poly_Perps（老项目perp DEX，已上线，非极早期。）, @QFEX（老项目perp DEX，已上线，非极早期。）, @Canborsa_DEX（老项目perp DEX，已上线，非极早期。）, @MonacoTrading（老项目perp DEX，已上线，非极早期。）, @ekidenfi（老项目perp DEX，已上线，非极早期。）, @Hertzflow_xyz（老项目perp DEX，已上线，非极早期。）, @dYdX（老牌成熟 perp DEX，已发币上线并运行多年，非极早期新卡，不收。）, @edgeX_exchange（已上线成熟 perp DEX，已放出 $EDGE 空投与复制交易，非极早期，不收。）, @tradeparagon（基于 Hyperliquid 的成熟衍生品台，已上线多市场与 Power Perps，非极早期。）, @popdex_（已运行三个月、有 $120M+ 仓位与 $1B+ 交易量，成熟 perp DEX，非极早期。）, @risextrade（由 risechain 支持的成熟永续/现货平台，已上线大量标的，非极早期。）, @PhoenixTrade（Solana 上成熟 perp DEX，已上线 100+ 标的并运营，非极早期。）, @bulktrade（已上线成熟 perp 交易台，持续上新标的与排名赛，非极早期。）, @DecibelTrade（Aptos 上成熟 perp DEX，累计交易量达 $10B，非极早期。）, @Poly_Perps（Polymarket Perps 已上线成熟，持续上新资产与行情，非极早期。）, @QFEX（已上线成熟 24/7 永续交易所，支持股票/商品/杠杆，非极早期。）, @Canborsa_DEX（2021 年老号，Canton 上永续 DEX 已上线，自称累计 $100M 交易量，非极早期且无任何可参与窗口。）, @MonacoTrading（产品已上线，并称有 $100M 交易量；只是功能预告（create markets），项目本身不是极早期，不构成新卡条件。）, @ekidenfi（Ekiden V2 已上线、可正常做保证金交易；“手机上 coming soon”只是功能预告，项目不满足极早期条件。）, @Hertzflow_xyz（主网 Arc 已上线，测试网 219K 用户收尾，由 YZiLabs 背书；这是成熟项目，不是极早期新卡。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3095)：ufNext=3065, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
