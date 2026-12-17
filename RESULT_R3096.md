# RESULT R3096

- 时间：2026-12-17 15:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 142.038 -> 141.867 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 21, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3115 -> 48 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=94 nonNft=92 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=435, bytes=2923025)

## 新收录 (6 张)

- grayai｜Gray｜@grayai｜打新｜focus:false｜links.x=https://x.com/grayai｜
- stratos-cash｜Stratos｜@stratos_cash｜打新｜focus:false｜links.x=https://x.com/stratos_cash｜
- tacetlabsxyz｜Tacet｜@tacetlabsxyz｜打新｜focus:false｜links.x=https://x.com/tacetlabsxyz｜
- vv-agen｜Vesper Agen｜@VV_Agen｜打新｜focus:false｜links.x=https://x.com/VV_Agen｜
- runtroika｜Troika｜@runtroika｜打新｜focus:false｜links.x=https://x.com/runtroika｜
- sorrisystems｜Sorri Systems｜@SorriSystems｜打新｜focus:false｜links.x=https://x.com/SorriSystems｜

## 观察 / 拒绝

- watch (2): @ValarGroup（）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期可编程发射台，官号活跃预告、测试网可参与，符合发射台收录。）
- reject (26): @EnvarAI（）, @CoinbaseNina（）, @_bendersgreat_（）, @perptools（已上线运营的成熟 perp DEX（DEXTools 官方），非极早期项目。）, @inkfndhq（Ink L2 官方基金会，$INK 预告 2027 Q1 才上线，非当前可参与极早期。）, @HBARSoot（已上线两年的 HBAR 生态 meme 币，非极早期。）, @crypto_ninjas（加密新闻媒体号，非项目官号，不属打新标的。）, @blockrailHQ（Robinhood Chain 上的 RPC/数据基础设施工具，已上线，属基础设施不收。）, @extendedapp（已发币 XTEN 并运营回购的成熟 perp DEX，非极早期。）, @pacifica_fi（已上线 Arbitrum 的成熟 perp DEX，非极早期。）, @OndoPerps（Ondo 旗下已运营的股票/商品 perp 平台，Season 2 进行中，非极早期。）, @dYdX（老牌成熟 perp DEX，已发币治理，非极早期。）, @edgeX_exchange（已上线的成熟永续合约 DEX，5 万粉、上线于钱包、积分等运营，并非极早期可参与的新盘。）, @tradeparagon（Power Perps 已在 Hyperliquid 上线交易，属已交付产品，非极早期。）, @popdex_（已运营三个月、$120M 未平仓量、DefiLlama 永续前十，非极早期。）, @risextrade（已上线成熟永续平台，3.8 万粉、多资产已交易，非极早期。）, @PhoenixTrade（Solana 上已运营永续交易所，3.6 万粉、多市场 live，非极早期。）, @bulktrade（已上线永续交易平台，4 万粉、正在推新市场，但无新币参与窗口，非极早期。）, @DecibelTrade（已上线 Aptos 永续平台，累计成交 $10B，属成熟项目非极早期。）, @Poly_Perps（已在 Polymarket 上线永续交易，属成熟平台新品，无极早期参与点。）, @QFEX（已上线 24/7 永续交易所，万粉、多资产交易，非极早期。）, @Canborsa_DEX（2021 年老号，Canton 上已运营永续 DEX、$100M 成交量，非极早期。）, @MonacoTrading（官方账号自述交易平台，产品已上线并公布 1 亿美元交易量，非极早期、无新认购或白名单入口。）, @ekidenfi（Canton 上的 perps 交易所 V2 已上线运营并跑积分，非极早期，仅移动端 App 预告不足以收录。）, @Hertzflow_xyz（主网已上线、测试网正关停，三季活动结束，属已发币运营的成熟项目，不满足极早期。）, @repponet（项目已在 Base 上发币并持续回购销毁，且属 AI 评估基础设施，非极早期打新标的。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3097)：ufNext=48, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
