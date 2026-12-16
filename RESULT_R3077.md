# RESULT R3077

- 时间：2026-12-17 05:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 145.721 -> 145.557 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 13, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2165 -> 2215 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=82 nonNft=79 | keywordSentToDs=24 | nonKwSentToDs=9 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2889411)

## 新收录 (1 张)

- tickoxyz｜Ticko｜@tickoxyz｜台子/Meme｜focus:false｜links.x=https://x.com/tickoxyz｜官号反复预告 Public Mainnet：等待名单（12-9至12-19）仍可参与，存5 USDT 可解锁返佣并抽10万USDT体验金，属极早期且仍可参与。

## 观察 / 拒绝

- watch (2): @ekidenfi（官号仅有手机端“coming soon”预告与XP积分，V2 主网交易与多抵押保证金已上线运营，非极早期，列观察。）, @Hertzflow_xyz（主网 Arc 已跑完三季、4.3万粉，仅 Genesis Vault 绑 X 入口仍开放，非极早期，列观察。）
- reject (30): @tradetheflow_（个人号，仅转发/评论他人项目，无自有极早期打新项目）, @samuel_vvvv（个人号，仅推广Genius.fun，非项目官号）, @RayLiuApeHK（个人号，内容为推荐链接与空投领取，非项目官号）, @Ape1926（个人号，内容为NFT/品牌推广，非极早期打新项目）, @stefan_contiero（艺术家个人号，作品已在Art Blocks上线，非极早期打新）, @JanRobertLeegte（艺术家个人号，内容为作品展示，非极早期打新项目）, @swissjack888（个人号，无官号原创内容，仅转推）, @KambingBasih（个人LP交易记录号，非项目官号，无打新预告）, @fair_vc（已发币(CA已公布)的VC基金/数据号，非极早期可参与项目）, @ks（个人生活号，内容与加密打新无关）, @SpiderPool_com（老牌矿池，已运营多年且推进美股合并，非极早期可参与项目）, @crypto_ninjas（加密新闻媒体号，仅做资讯解读，非项目官号）, @extendedapp（已发币XTEN并上线主网，属成熟perp DEX，非极早期）, @pacifica_fi（已在Arbitrum上线交易，属已上线perp DEX，非极早期）, @OndoPerps（已上线运营并有Season奖励活动，属成熟perp平台）, @dYdX（老牌DeFi协议，已发币并治理运营多年）, @edgeX_exchange（已发币EDGE并上线运营，属成熟perp DEX）, @tradeparagon（已在Hyperliquid上线多市场交易，属成熟运营平台）, @popdex_（已上线运营三个月并有交易量与奖励活动，属成熟perp DEX）, @papertrade_xyz（已上线主网并开放交易，属成熟运营协议）, @risextrade（已上线 perp DEX（RISE 链），有周积分发放和多市场上线，不在极早期，也仍可参与发行）, @PhoenixTrade（Solana 上已上线的 perp DEX，持续上线外汇、股票市场，非极早期）, @plether_fi（主网已上线且费用分成已开始（live），属于运行中产品，不是极早期）, @bulktrade（已上线交易平台，本周新增商品市场，不是新发行项目）, @DecibelTrade（Aptos 上已上线 perp DEX，累计交易量 $10B，非极早期）, @Poly_Perps（Polymarket Perps 已上线实时交易，不是极早期发行项目）, @QFEX（24/7 永续交易平台已上线运行，有退款活动，不是极早期）, @perptools（已上线 LayerZero ATLAS 并运行 Season 2 积分，不是极早期）, @Canborsa_DEX（Canton 生态 DEX 已上线，累计 $100M 交易量，不是极早期）, @MonacoTrading（已上线 perp 交易平台，累计 $100M 交易量，不是极早期）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3078)：ufNext=2215, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
