# RESULT R3479

- 时间：2026-12-25 18:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 114.643 -> 114.637 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 446 -> 496 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=24 nonNft=24 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2971159)

## 新收录 (2 张)

- afterpartyworld｜Afterparty｜@afterpartyworld｜打新｜focus:false｜links.x=https://x.com/afterpartyworld｜Solana 极早期 AI 共建游戏官号，$PARTY 奖池活动进行中，仍可参与。
- clawdybuddy｜CLAWDY｜@clawdybuddy｜台子/Meme｜focus:false｜links.x=https://x.com/clawdybuddy｜极早期像素宠物项目，官号发布预告并已发 $ANT，仍可参与。

## 观察 / 拒绝

- watch (1): @dokivaxyz（81 粉、建号 10 天的极早期 Meme 发射盘评分工具，有独立官网与 DokivaBot，但暂无自身代币或参与机制。）
- reject (29): @david_decato（个人开发者 3D 贺卡工具，非加密打新项目。）, @asbryx（个人 KOL 号，讨论他人项目，非项目官号。）, @ordinalOS（已发币上线（BAWK mint live），非极早期。）, @PlayMintXYZ（已上线并运行 24 小时，有代币经济，非极早期。）, @jellyjellyreal（Venmo 创始人项目已上线 App，非极早期。）, @rira20233（个人 KOL/大使号，非项目官号。）, @chris_anm01（机器人公司核心贡献者个人号，非加密打新项目。）, @DGK_dogking（已开启交易（12/24 20:08），且为资金盘式挖矿模式。）, @MaestroBots（老牌 Telegram 多链交易机器人，已成熟运营并上线 Maestro One，非极早期也不是新发行。）, @unseendotmoney（Hyperliquid/Elysium 隐私交易引擎，代币已上线并持续回购销毁，属已发币的基础设施。）, @Hannah_juzi（中文个人 KOL，内容为行情与政策解读，非项目官号。）, @AnubisLayer1（EVM 兼容 L1 主网 4 月已上线，2.8 亿交易、200 万账户，属成熟链而非极早期项目。）, @BitgetWalletPK（Bitget Wallet 巴基斯坦区域营销号，只做返现活动与内容征集，无项目发行。）, @world_of_stark（Starknet 全链上卡牌游戏，测试网 playtest 已开但游戏类按规则不收。）, @J72MeDia（足球集锦剪辑媒体号，与加密打新无关。）, @Rocket_Swap_（已上线 DEX，V2/V3 池、Range Limit 等功能齐全，属运营中的成熟产品。）, @0xKashan（视频创作者个人号，推广 Bitget Wallet 活动等，非项目官号。）, @CryptoWthPasha（个人KOL/大使号，内容为Bitget活动与空投教程，非项目官号）, @0xfa（僵尸号，仅6条推文且为2011年垃圾链接，无项目信息）, @Avimanyutwt（个人号，内容为Devin免费额度与AI新闻，非项目官号）, @ai2humannetwork（已发币上线（Base合约已运行数月），属老项目非极早期）, @mefta_（个人号，内容为TapeMind原型与TapeOut生态讨论，非项目官号）, @liveaudio_fes（日本线下电影音响放映活动官号，与加密无关）, @Jiajia_OKX（OKX官方社区大使/品牌经理个人号，非独立项目官号）, @HODLonAnubis（Anubis链上已上线meme币社区号，非极早期新项目）, @EMPEROR158519（个人号，内容为TapeOut生态讨论与转发，非项目官号）, @xing8047（个人号，内容为游戏推广与个人观点，非项目官号）, @BenCryptoShow（个人加密视频KOL账号，主要推广已上线代币，非极早期项目官号。）, @HandlesLink（已上线的多链支付基础设施产品，非极早期打新/发射台项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3480)：ufNext=496, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
