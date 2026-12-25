# RESULT R3483

- 时间：2026-12-25 20:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.597 -> 114.596 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 646 -> 696 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=402, bytes=2965186)

## 新收录 (1 张)

- bitcoinshrooms｜BitcoinShrooms｜@BitcoinShrooms｜打新｜focus:false｜links.x=https://x.com/BitcoinShrooms｜官号仅 1 条推文、低关注，发布「Catch you in Shroomland. Soon.」预告且高互动，属极早期官号预告。

## 观察 / 拒绝

- watch (0): 无
- reject (33): @Inkwell_trade（Ink 链上交易终端已上线可交易，属已发币/已上线产品，非极早期打新。）, @0xiodotxyz（Octra 网络非托管钱包，已发布多版本，属基础设施且已上线。）, @SolguruNFT（NFT 分析师/KOL 个人号，非项目官号。）, @InkChann（已公布官方 CA 并在 Hookit 上线，属已发币 meme，非极早期。）, @GiggleLearning（0 推文、0 关注、无官网无定位，无任何项目信息。）, @jellyjellyreal（Venmo 创始人项目，已上线 App 并发行多枚代币，属成熟项目。）, @rira20233（Soneium 大使个人号，内容为推广与日常，非项目官号。）, @jelly_stamps（已发行 $STAMP 并在 Meteora 加流动性，属已发币上线项目。）, @YumiC001（个人生活号，内容为日常照片，无项目信息。）, @MynerBtcMine（Solana 上 MBTC 已在 Raydium 上线并可买卖，属已发币上线项目，不是极早期仍可参与的打新窗口。）, @genesis_L1（2021 年成立、主网与桥早已运行的成熟 L1，后量子钱包等均为既有产品进展，非极早期打新。）, @MaestroBots（2021 年成立的成熟交易机器人，Maestro One 已多链上线，属老项目产品扩展，非极早期。）, @orxyne（只提供只读代币索引 API 的基础设施工具，官方未提及任何代币发行或 mint 参与方式，不属打新标的。）, @franggun12（个人账号，内容为 GIWA 生态测试网签到与撸毛交互，非项目官方推特。）, @unseendotmoney（私密余额产品与代币均已上线运行（已销毁 5.5% 供应并持续回购），非极早期仍可参与的发行阶段。）, @clanker_world（2024 年起的成熟发币机器人，5.7 万余推文的大号，属老项目无新发行窗口。）, @nautiloapp（$NAUTILO 代币地址已公开且产品已大规模运行，属已发币上线项目，非极早期。）, @dokivaxyz（仅为第三方项目打分/风险检测终端，自身无代币或发行安排，属基础设施工具，不构成打新标的。）, @AnubisLayer1（4 月主网已上线、交易量 2.8 亿的成熟 L1，LayerZero/Stargate 跨链已运行，非极早期项目。）, @Hannah_juzi（中文个人KOL号，仅做BTC/AI行情与宏观解读，非项目官号且无任何打新或预售线索。）, @openservai（AI Agent 企业级基础设施，SERV 代币早已发行并转向企业市场，属老项目非极早期。）, @world_of_stark（Starknet 链上卡牌游戏，仅开放测试网免费试玩，属游戏赛道不收。）, @YikunChen1983（中文个人KOL号，主写AI工具教程与TapeOut科普，非项目官号。）, @Jackie1101081（游戏行业评论型个人号，输出AI游戏与IAA长文，非项目官号无打新线索。）, @zhongtiansee（个人生活与交易日记号，无项目方身份及任何打新参与入口。）, @LT_DCA（个人定投打卡号，日更 $BEM 定投进度，非项目官号。）, @Rocket_Swap_（已上线的DEX，主打V2/V3流动性与代币化股票，属成熟老项目。）, @bitcoin2themars（中文个人KOL号，发布信仰与组织类感悟，无项目发行或参与入口。）, @J72MeDia（足球集锦剪辑媒体号，与加密打新无关。）, @ai2humannetwork（代币已在Base上线且官号推文停更至10月，属已上线老项目，非极早期仍可参与阶段）, @web3lgx（个人KOL号，仅发布TapeOut日报与AI教程，非项目官方号）, @Jiajia_OKX（OKX社区大使个人品牌号，发布品牌宣传与直播预告，非项目方新资产）, @HODLonAnubis（$HODL已在Anubis Chain上线流通并有积分活动，属已发币meme而非极早期可参与新项目）
- 404/失效 (2): @nautiloap, @handle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3484)：ufNext=696, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
