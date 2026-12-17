# RESULT R3091

- 时间：2026-12-17 12:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 142.97 -> 142.82 | spendUsdEst≈0.1380
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2865 -> 2915 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=85 nonNft=84 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=420, bytes=2900585)

## 新收录 (8 张)

- powmachina｜PowMachina｜@powmachina｜打新｜focus:false｜links.x=https://x.com/powmachina｜极早期 PoW 项目，官号确认主网创世 12-21 09:00 UTC，仍可参与
- stingzar｜STINGZ｜@STINGZar｜打新｜focus:false｜links.x=https://x.com/STINGZar｜Robinhood Chain 极早期 NFT，官号宣布 12-18 开盘且 GTD 申请开放
- moona-launch｜MOONA｜@moona_launch｜台子/Meme｜focus:false｜links.x=https://x.com/moona_launch｜极早期发射台，官号预告 Coming soon 且正在招募创世创作者、可参与
- nolimitbnb｜No Limit｜@nolimitbnb｜打新｜focus:false｜links.x=https://x.com/nolimitbnb｜极早期官号预告 Coming soon on OpenSea，申请入口已开放可参与
- bitrotz｜Bit Rot｜@bitrotz｜打新｜focus:false｜links.x=https://x.com/bitrotz｜Robinhood Chain 极早期 NFT，官号发放 GTD 名额、仍可参与
- mirailabs｜Mirai｜@MiraiLabs_｜打新｜focus:false｜links.x=https://x.com/MiraiLabs_｜官号明确预告 1,111 件 NFT「Minting Soon on OpenSea」并征集 whitelist，极早期仍可参与。
- alloy-fi｜Alloy｜@alloy_fi｜打新｜focus:false｜links.x=https://x.com/alloy_fi｜官号预告 Base 测试网 Season 0 已 live 并开放 waitlist，极早期仍可参与。
- viralfunio｜VIRALfun｜@VIRALfunio｜台子/Meme｜focus:false｜links.x=https://x.com/VIRALfunio｜官号预告 VIRAL Mode 公测 Coming Soon，跨 BSC/Robinhood Chain/Solana 的 meme 发射台，极早期仍可参与。

## 观察 / 拒绝

- watch (1): @JumpDotJE（SEI生态工具/发射台，官号未确认开盘时间，先观察。）
- reject (25): @PlayLootSol（浏览器FPS游戏，已上线运营，属游戏类不收。）, @bitBeanies（Solana NFT 已开mint，非极早期且属NFT收藏。）, @galnagli（个人安全研究员账号，非项目官号。）, @kalaminus（无推文、无项目信息，无法判断。）, @mecalor0x（土耳其KOL/个人号，非项目官号。）, @PlayDGreed（Solana像素RPG游戏，属游戏类不收。）, @TryHoodArch（Robinhood Chain链上分析工具，属基础设施不收。）, @isotrace_L2（Solana暗池执行层，已上主网，属基础设施。）, @Degotoken（代币已上线，非极早期。）, @perptools（DEXTools 官方 mature perp DEX，已上线并已有交易/积分，非极早期）, @crypto_ninjas（加密新闻研究媒体号，非项目方或极早期打新）, @Tokenized99（个人挖矿/KOL 推广号，只发手机挖矿 App 推荐码，非项目方）, @extendedapp（已上线的成熟 perp DEX（XTEN 已发行并回购），非极早期）, @AbsurdbunnyABSB（新闻搬运+已发币老项目（$ABSB/DBTC 合约已公开），非极早期）, @harnyx_ai（Bittensor SN67 深度研究 API 已上线并有免费额度，属已上线基础设施/工具，非打新。）, @pacifica_fi（Perp DEX 已在 Arbitrum 上线运营，属成熟基础设施，非极早期打新。）, @usesharedig（代币 $SDIG 已发币并在 Pons 上线交易，属已发币项目，不收。）, @OndoPerps（Ondo 旗下股票/商品永续合约已上线并进入 Season 2，属成熟产品，非极早期。）, @dYdX（dYdX 为老牌成熟 DeFi 永续协议，非极早期项目。）, @blockrailHQ（Robinhood Chain 上 RPC/行情/agent 工具已 live，属基础设施类，不收。）, @edgeX_exchange（edgeX 为已上线运营的永续合约交易所，属成熟台子，非极早期。）, @tradeparagon（Paragon² 在 Hyperliquid 上已上线运行数月，属于成熟的 Power Perps 平台，既不在极早期，也没有 mint 或白名单可参与。）, @popdex_（PopDEX 已上线三个月，$120M+ 持仓量、单日成交峰值 $1B+，已是成熟永续 DEX，不是极早期可参与打新。）, @risextrade（RISEx 是 Rise Chain 上已上线的现货与永续交易平台，有 Galaxy 机构背书，并有每日行情、分红公告，不属于极早期可参与打新。）, @PhoenixTrade（Phoenix 是 Solana 上已成熟运营的永续合约交易所，交易标的多达 100+ 资产，不是极早期可参与打新项目。）
- 404/失效 (1): @OnzoreAI
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3092)：ufNext=2915, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
