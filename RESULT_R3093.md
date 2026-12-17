# RESULT R3093

- 时间：2026-12-17 13:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 142.611 -> 142.434 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2965 -> 3015 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=82 nonNft=80 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=424, bytes=2907820)

## 新收录 (4 张)

- mimicoins0l｜MimiCoin｜@MimiCoinS0L｜台子/Meme｜focus:false｜links.x=https://x.com/MimiCoinS0L｜12-15 新建的 Solana 迷因官号，低粉低关（fwing=3），官网 mimionsol.com 已上线，连续发布高互动视频/图片预热，并称「2021 年错过 BillyM2k 杰作的人迎来第二次机会」，属于极早期官号预告，符合 ADMISSION_RULE 的两条硬性要求。
- memeland-lol｜MemeLand｜@MemeLand_Lol｜台子/Meme｜focus:false｜links.x=https://x.com/MemeLand_Lol｜Solana 发射台（Powered by @Raydium），官号仍处早期（followers=435、fwing=6），并持续解释 copy-thesis 分佣玩法，属于仍可参与的极早期发射台，因此收录进「台子/Meme」。
- blandafun｜Blanda｜@blandafun｜台子/Meme｜focus:false｜links.x=https://x.com/blandafun｜12-16 新建的 Solana 发射台 Blanda（fwing=2、followers=337），产品刚上线并宣布：0.25% 发射费将 100% 用于回购销毁主币，属于极早期仍可发币参与的台子，因此按 ADMISSION_RULE 收录。
- latarisnetwork｜LATARIS｜@latarisnetwork｜挖矿｜focus:false｜links.x=https://x.com/latarisnetwork｜极早期PoW公链官号，主网刚上线、无预挖，矿工可立即参与，符合挖矿类收录。

## 观察 / 拒绝

- watch (1): @murmura_dex（这是 Robinhood Chain 上的股票代币 bin 型做市协议，主网合约本周才上线，但 $MURMURA 已经发币并可交易；目前没有新的发行或参与时间点，因此先列入观察，除非官号宣布新的开盘安排。）
- reject (29): @gostealth_sh（BNB Chain 隐私支付/终端的基础设施项目，$STEALTH 已在 PancakeSwap 上线并运行销毁机制；这属于已发币上线的基础设施，不在本轮打新窗口内。）, @JustDAOItPod（这是 2021 年就开始更新的 DAO 主题播客、媒体号，并非项目官号，也不存在打新或参与窗口。）, @atrislabs（这是通用 AI agent、办公助理软件，非加密打新项目，且最后更新停在 2026-07，没有可参与的发行窗口。）, @mecalor0x（这是土耳其个人 KOL 号，粉丝 1303、fwing 750、推文 4653；内容多为转述他人 mint 观察，并非项目官号。另：其所提 halfface.app、civviesart 等应另查官号。）, @PlayDGreed（这是 Solana 上的像素风放置 RPG（免费注册、开局免费 Summon），属于游戏类项目；按收录标准，游戏类仍不收录。）, @smolemaru（这是个人艺术家、KOL 号（7.4k 粉丝、3.5 万推文），不是项目官号；它预告的 Ink 链「Primordia」全链生命 NFT（2500 个世界，日期 TBA）应改查 @PrimordiaInk 官号。）, @useautonomo（已发币$AUTONOMO并运行多日，属已上线项目，非极早期打新。）, @perptools（已上线perp DEX且接入LayerZero Atlas，属成熟项目，非极早期。）, @blockrailHQ（已上线Robinhood Chain的RPC/行情工具，属基础设施且已上线，非打新。）, @ReaperMan78（已发币$REAPER的社区生态项目，NFT发射台计划2027年，非极早期打新。）, @crypto_ninjas（新闻媒体号，非项目官号，按规则不收。）, @CloudyEthx（个人KOL号，推广他人项目与meme币，非项目官号。）, @extendedapp（已发币XTEN的成熟perp DEX，非极早期。）, @kivotoken（已运行多月的挖矿奖励项目，已有代币KVO与大量会话，非极早期。）, @pacifica_fi（已上线Arbitrum的成熟perp DEX，非极早期打新。）, @OndoPerps（已上线运营的永续合约平台，Season 2 已开始，非极早期可参与项目）, @dYdX（老牌成熟协议，2022年创建，非极早期打新标的）, @edgeX_exchange（已上线运营的永续交易所，有交易量与空投记录，非极早期）, @tradeparagon（基于 Hyperliquid 的成熟市场产品，已上线多市场，非极早期）, @popdex_（已上线三个月、有交易量与奖励发放的成熟永续 DEX）, @risextrade（已上线运营的现货与永续平台，有积分与活动历史，非极早期）, @PhoenixTrade（Solana 上成熟永续交易所，已上线大量资产，非极早期）, @bulktrade（已上线运营的永续交易所，有 OLP 与活动，非极早期）, @DecibelTrade（Aptos 上已上线、成交超100亿美元的成熟永续交易所）, @Poly_Perps（Polymarket 旗下已上线永续产品，成熟运营，非极早期）, @QFEX（线上永续合约交易所已在7x24运行，持续上新交易对与活动，非极早期、无新币或预售可参与。）, @Canborsa_DEX（2021年创建、已达$100M永续交易量的成熟DEX，多轮创作激励与活动，非极早期。）, @MonacoTrading（已$100M交易量、Telegram限999人的成熟平台；「Get ready」为新功能预告而非新项目，非极早期。）, @ekidenfi（Ekiden V2 已上线可交易、trUSD抵押上线；仅手机版coming soon属功能预告，非极早期新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3094)：ufNext=3015, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
