# RESULT R3105

- 时间：2026-12-17 20:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 140.315 -> 140.15 | spendUsdEst≈0.1460
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 448 -> 498 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=429, bytes=2919619)

## 新收录 (1 张)

- blinkonink｜Blinkers｜@blinkonink｜打新｜focus:false｜links.x=https://x.com/blinkonink｜官号 bio 明确「10,000 agents on Ink, Soon on @inkonchain」的极早期 mint 预告，仍可参与。

## 观察 / 拒绝

- watch (1): @konektpq_（0 推文、仅 2 关注，无任何官号预告或可参与信息，暂列观察。）
- reject (32): @MuseByMonday（个人艺术家号，内容为绘画与 Zora 作品，非项目打新。）, @HashlessZero（个人号，内容为 GM 与头像，非项目官号。）, @ladyzeraone（混合媒体艺术家个人号，作品与商店预告，非加密打新。）, @blinkers（2008 年老号、0 推文、无任何项目信息。）, @olayiwolabuilds（个人开发者号，内容为日常吐槽与转推，非项目官号。）, @rumptycloud（云基础设施产品号，非打新/发射台，属基础设施不收。）, @StaxenAI（已发币 $STXN 并上线运行多轮，属已上线项目，不收。）, @vtoxyz（$VETO 已 LIVE 上线 Solana，属已发币项目，不收。）, @swarmiumio（Elysium 生态基础设施项目，非打新/发射台，且已上线 dapp 与 SDK，非极早期可参与打新。）, @perptools（已上线运行的 perp DEX（DEXTools 官方），老项目且已发币/积分，非极早期打新。）, @SaxAi_io（Proof-of-Phone 挖矿平台，已运行多期并推 Visa 卡等，属老项目挖矿类，非极早期打新。）, @crypto_ninjas（加密新闻研究媒体号，纯资讯解读，非项目官号，按规则不收。）, @Hansaonelysium（Elysium 相关账号但 0 推文、3 粉丝、无官网与任何预告，无项目实质信息。）, @spongemochi（TapeOut 生态个人开发者号，发 SDK 与个人观点，非项目官号，按规则个人号不收。）, @extendedapp（已上线 perp DEX 并已发 $XTEN 代币与回购，老项目，非极早期打新。）, @pacifica_fi（已上线 perp DEX 并刚登陆 Arbitrum，老项目运营中，非极早期打新。）, @OndoPerps（Ondo 旗下已上线股票/商品永续平台，Season 2 进行中，老项目非极早期。）, @dYdX（dYdX 老牌 DeFi 永续协议，已发币治理运营多年，非极早期打新。）, @edgeX_exchange（已上线成熟永续DEX，有大量交易量与活动，非极早期）, @tradeparagon（已上线Hyperliquid上的成熟产品，非极早期）, @popdex_（已上线三个月、有$1B交易量的成熟永续DEX）, @risextrade（已上线成熟交易平台，有大量交易量与积分活动）, @PhoenixTrade（已上线Solana成熟永续交易所，非极早期）, @bulktrade（已上线成熟交易平台，有大量交易与活动）, @DecibelTrade（已上线Aptos成熟永续交易所，$10B交易量）, @Poly_Perps（已上线Polymarket成熟永续产品，非极早期）, @QFEX（已上线成熟永续交易所，有大量交易与活动）, @Canborsa_DEX（已上线Canton成熟DEX，$100M交易量）, @MonacoTrading（已上线perp市场平台并自报1亿美元交易量，属成熟项目，不符合「极早期仍可参与」两条门槛。）, @ekidenfi（基于Canton的perp已上线运行且有XP活动与抵押品集成，属成熟DeFi，非极早期。）, @Hertzflow_xyz（测试网已收尾、主网全面上线（219K用户/46亿美元量），三季活动结束，属已上线项目。）, @perpltrade（官号12-11宣布决定关停Perpl并清算，项目已终止，无参与价值。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3106)：ufNext=498, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
