# RESULT R3285

- 时间：2026-12-21 13:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 89（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 1、Mentions 0 + 候选复核 52）
- GetXAPI: balance_total 122.298 -> 122.198 | spendUsdEst≈0.0870
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 97 -> 147 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=19 nonNft=14 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2905752)

## 新收录 (2 张)

- inkdexpad｜Inkdex｜@inkdexpad｜台子/Meme｜focus:false｜links.x=https://x.com/inkdexpad｜Ink 链上多资产发射台官号，12-21 刚建、0 推文、仍处最早期待开盘，符合极早期可参与打新。
- beamlaunch｜Beam｜@BeamLaunch｜台子/Meme｜focus:false｜links.x=https://x.com/BeamLaunch｜Ink 链上代币发射台官号，官网 beam.fun 已上线、产品机制明确，尚未开盘属极早期可参与。

## 观察 / 拒绝

- watch (4): @LatentPhysics（仅有官网与「Actualizing Intelligence」定位、11-20 一条 Hello World，无任何加密或发行信号，先列观察。）, @OlympianRobots（12-11 新建、仅 1 条原创讲机器人基础模型，无代币/发行信号，先列观察。）, @AcaiWars（个人 NFT 收藏号非项目官号不收，但 12-15 推过 @Meatmarkrh 3,333 免费 mint 与 Early List，留观察待其官号说话。）, @ClutchMarkets（Robinhood Chain 发射台 StonkBrokers，但 $STONKBROKER 已发币并销毁 6 亿枚、产品全面上线，非极早期，列 watch。）
- reject (20): @santamousesol（Bio 已挂出 $SANTAMOUSE 合约地址并持续发 meme 视频，代币已发币上线，不属未开盘的极早期打新。）, @Almondgodd（个人号（anandmaj），内容为 PI 机器人 API 招聘与 AI 观点，无加密代币或打新发行。）, @Kiplingg_ETH（个人号仅 2 条推文提醒 GIWA 骗局链接，无自有项目或发行计划。）, @ProprXYZ（已运营的 perp/预测市场自营交易平台（宣称营收 $7.5M+），非极早期且无代币发行计划。）, @Moss_Eco（彭博专栏作家个人号，纯宏观财经评论，与加密打新无关。）, @sbs0x（个人 KOL 号，只发 $wld/$ant 行情观点，无自有项目或发行。）, @perptools（已上线运营的perp DEX，非极早期打新项目）, @instarbuilds（机器人硬件/AI项目，非加密打新，属基础设施/游戏类排除）, @Forma_Robotics（机器人RaaS项目，非加密打新，且项目停滞）, @AdamWeitsman（个人号，NFT抽奖/收藏，非项目官号）, @Tokenized99（手机挖矿推广/返佣KOL号，非项目官号）, @OxSimpleFarmer（个人KOL号，StonkBrokers创始人，非极早期新项目官号）, @MrBlack4384（个人艺术家号，NFT/龙舌兰，非项目官号）, @CminerB0x（空投猎人/KOL号，非项目官号）, @369GameStudios（游戏工作室，游戏类排除，且已上线）, @a_g_e_n_c（已上线运营的AI agent市场，非极早期打新）, @bull_and_bean（邀请制 NFT 互助/宣推社区，只发合作与抽奖，无自有代币/mint 或早期参与入口，不属打新项目。）, @ccshark64（个人创始人账号，内容为日常闲聊与 NFT 观点，无任何项目发行或参与线索。）, @hoopaverse（个人 NFT 玩家号，只评论和转推他人 mint 与浏览器小游戏，非项目官号。）, @itl_fdn（InterLink 基金会官号，$ITLG 已主网运行并持续推进，属已上线老项目非极早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3286)：ufNext=147, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
