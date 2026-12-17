# RESULT R3087

- 时间：2026-12-17 10:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 159（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 143.781 -> 143.61 | spendUsdEst≈0.1570
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2665 -> 2715 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=75 nonNft=73 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=410, bytes=2885681)

## 新收录 (2 张)

- noosprotocol｜Noos (Noema X)｜@NoosProtocol｜台子/Meme｜focus:false｜links.x=https://x.com/NoosProtocol｜官号宣布 Agent Token PoB Fair Launch「Coming Soon」，且 ACN L1 以上可预存 NOOS 参与新 Agent 资产发射，属官宣且仍可参与的早期发射机制。
- glaze-corp｜GlazeCorp｜@glaze_corp｜挖矿｜focus:false｜links.x=https://x.com/glaze_corp｜官号详解基金发行台 GlazeCorp 的矿位荷兰拍机制，付 USDG 竞拍仍在进行即可持续挖出新 fundcoin，属官宣且仍可参与的早期机制。

## 观察 / 拒绝

- watch (1): @Hertzflow_xyz（主网已上线且完成三季，非极早期；但 Genesis Vault 早期积分仍可绑定参与，官号暗示「下一阶段」，留观察。）
- reject (31): @kalaminus（仅2条推文、无任何项目预告或官网，Discord 捕获但无实质内容，非可参与打新项目）, @mecalor0x（土耳其语 NFT/空投资讯 KOL，内容为转述他人项目，非项目官方号）, @RayLiuApeHK（个人 NFT 收藏/空投玩家号，非项目官方）, @Ape1926（个人 BAYC 持有者/品牌推广号，非项目官方）, @stefan_contiero（生成艺术个人艺术家号，Art Blocks 作品已 mint 上线，非极早期打新）, @JanRobertLeegte（个人网络艺术家号，作品为既有 NFT 收藏，非极早期打新项目）, @johnzettler（Kraken 产品负责人个人号，发布的是 Kraken 产品上线，非独立极早期打新项目）, @ret2jazzy（安全研究员个人号，内容为 CTF/职业动态，非打新项目）, @KathalynDo（个人营销/创业吐槽号，无任何加密项目或 mint 线索）, @yfazar22（印尼语个人内容创作者号，视频/日常内容，非加密项目官方）, @perptools（PERPTools 已在 LayerZero Atlas 上线并开启 Season 2 交易积分，属成熟运营产品，非极早期打新。）, @crypto_ninjas（加密新闻资讯媒体号，非项目官方号，不产生可参与的打新标的。）, @Tokenized99（Pi Network 社群推广个人号，以邀请码返佣推广手机挖矿 App，非项目官方。）, @extendedapp（Extended 永续 DEX 已发行 XTEN 并运行回购销毁、质押与验证者计划，属成熟项目。）, @AbsurdbunnyABSB（以搬运 BTC 行情新闻为主并夹带自家 DBTC 喊单，代币已在流通交易，非极早期官宣。）, @pacifica_fi（Pacifica 永续 DEX 已在 Arbitrum 正式上线并运行常规促销活动，非极早期。）, @OndoPerps（Ondo Perps 已上线并进入 Season 2，单品种成交量已破百亿美元，属成熟产品。）, @dYdX（dYdX 为成熟老牌去中心化永续协议，推文仅治理与升级公告，不属打新。）, @edgeX_exchange（已全面上线运营的永续合约 DEX，团队已完成 $EDGE 空投发放与复制交易活动，非极早期仍可参与的新发项目。）, @tradeparagon（Paragon 是 @HyperliquidX 上的永续市场模块，Power Perps 与 $2Y/$10Y 等标的已上线可交易，无新 mint 或预售。）, @popdex_（PopDEX 已上线三个月、累计成交超 $1B、向交易者发放 $2M+ USDT，属成熟永续 DEX，非极早期打新。）, @risextrade（RISEx 已在 RISE 链上线并连续上新股票永续标的、积分周发，属成熟交易平台，非仍可参与的极早期项目。）, @PhoenixTrade（Phoenix 已是 Solana 上成熟永续 DEX，支持 100+ 标的并持续上新，非极早期仍可参与项目。）, @bulktrade（BULK 是已上线运营的 24/7 多市场永续交易所，仅做宏观行情与上币预热，无 mint/预售可参与。）, @DecibelTrade（Decibel 在 Aptos 上已达 $10B 交易量并上线 BTC/APT 抵押借贷，属成熟平台，非极早期可参与项目。）, @Poly_Perps（Polymarket Perps 为 Polymarket 官方延伸产品，已上线多标的永续，无 mint/预售，属成熟平台新品而非极早期项目。）, @QFEX（QFEX 已上线 24/7 股票与商品永续并持续发返还活动、线下聚会，属成熟平台，非极早期可参与项目。）, @Canborsa_DEX（Canborsa 已达 $100M 永续成交量并持续办创作者大赛与返奖活动，属成熟 Canton 生态 DEX，非极早期打新。）, @MonacoTrading（已上线运营的 frontier markets 交易平台（自报累计成交 1 亿美元），非极早期且无任何 mint/预售/空投参与入口，不收。）, @ekidenfi（Canton 上机构级 perps 已上 V2 正式交易（trUSD 抵押已上线），属已运营交易平台而非极早期打新，仅「手机端 coming soon」为产品功能预告，不收。）, @repponet（$REPPO 已在 Base 流通并持续回购销毁、Eval API 有年化收入，属已发币老项目而非极早期打新，不收。）
- 404/失效 (2): @OnzoreAI, @reply
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3088)：ufNext=2715, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
