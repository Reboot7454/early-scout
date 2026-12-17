# RESULT R3102

- 时间：2026-12-17 18:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 140.866 -> 140.702 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 298 -> 348 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=77 nonNft=75 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=434, bytes=2925651)

## 新收录 (1 张)

- tryhypraxyz｜Hypra｜@tryhypraxyz｜台子/Meme｜focus:false｜links.x=https://x.com/tryhypraxyz｜极早期官号（tw=7、fwing=5），已发布产品预告视频并上线 Solana 代理交易与 Meteora 发射台，仍可参与。

## 观察 / 拒绝

- watch (2): @MuseByMonday（艺术家个人号，Pharos 为艺术/叙事项目，非代币打新，暂列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期 DogeOS 发射台官号（tw=8、fwing=16），发布多条预告视频，仍可参与。）
- reject (31): @4rdiansyahh（Web3 KOL/内容创作者，非项目官号，无打新或发射台属性）, @EvilPanda（Meteora LP 交易员个人号，无项目或打新预告）, @HashlessZero（个人 NFT/社区身份号，无项目发射或打新预告）, @novariscrop（加密转法币出金服务，已上线运营，非极早期打新）, @olayiwolabuilds（软件工程师个人号，无项目或打新预告）, @rumptycloud（云基础设施服务商，非打新/发射台，属基础设施不收）, @StaxenAI（已发币 $STXN 并上线 Robinhood Chain 运营，非极早期）, @Xara_fun（发射台已上线运营且 $XARA 已毕业，非极早期）, @vtoxyz（$VETO 已上线 Solana 并发币，非极早期）, @near_intents（NEAR 官方跨链意图协议，已上线成熟基础设施，非极早期打新。）, @perptools（DEXTools 官方永续 DEX，已上线成熟产品，非极早期。）, @crypto_ninjas（加密新闻研究媒体号，非项目官号，不收录。）, @ShieldedLabs（Zcash 独立组织，非打新项目，属基础设施/研究机构。）, @extendedapp（已上线永续 DEX 并已发币 XTEN，属成熟项目。）, @pacifica_fi（已上线 Arbitrum 的成熟永续 DEX，非极早期。）, @OndoPerps（Ondo 旗下成熟永续产品，已上线并运行 Season 2，非极早期。）, @dYdX（老牌成熟 DeFi 永续协议，非极早期。）, @edgeX_exchange（已上线 50K+ 粉丝 perp DEX，$EDGE 空投与复制交易活动均落地，属已发币成熟平台，非极早期。）, @tradeparagon（Hyperliquid 上永续市场已上线交易（ANSEM 即将下架清算），属成熟产品，非极早期。）, @popdex_（上线三个月、$120M 未平仓/峰值单日 $1B、DefiLlama 永续第 9，成熟非极早期。）, @risextrade（38K 粉丝 perp DEX 已上线多只股票/ETF 永续并周发积分，成熟非极早期。）, @PhoenixTrade（Solana 上成熟 perp DEX，36K 粉丝、100+ 资产，非极早期。）, @bulktrade（40K 粉丝 perp DEX 已上线，新增原油基准属产品迭代，非极早期新盘。）, @DecibelTrade（累计 $10B 成交量的 Aptos 成熟 perp DEX，26K 粉丝，非极早期。）, @Poly_Perps（Polymarket 永续已上线，依托成熟预测市场平台，非极早期。）, @QFEX（已上线 24/7 股票/指数/商品永续交易所，10K 粉丝，非极早期。）, @Canborsa_DEX（$100M 成交量的 Canton 上 perp DEX，28K 粉丝，非极早期。）, @MonacoTrading（已上线运营的链上前沿市场交易平台，累计成交 $1 亿，非极早期，官号“Get ready”只是功能预告，没有 mint/预售可参与）, @ekidenfi（Canton 上机构级 perp DEX，Ekiden V2 已开放交易，仅预告手机 App，没有 mint/预售，非极早期）, @Hertzflow_xyz（主网已上线、测试网 21.9 万用户 / $46 亿量收官、三季活动结束的成熟 perp 平台，未见可参与的新发行）, @LayerZero_Labs（LayerZero 官方机构号，仅 2 条推文谈从二级市场增持 ZRO，ZRO 早已发币，属已上线基础设施，不收）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3103)：ufNext=348, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
