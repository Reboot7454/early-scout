# RESULT R3661

- 时间：2026-12-29 13:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.403 -> 110.4 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 195 -> 245 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=445, bytes=3050538)

## 新收录 (1 张)

- robloxsurfensin｜Roblox Surfens｜@RobloxSurfensIn｜打新｜focus:false｜links.x=https://x.com/RobloxSurfensIn｜极早期项目官号（tw21/fwing26），Ink链NFT免费mint且GTD名额招募进行中，仍可参与。

## 观察 / 拒绝

- watch (3): @HumanBehindArt（新号仅6天、0推文，无任何预告或mint线索，先列观察，待官号发出预告再判断。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期代币发射台官号，测试网已全面开放、可用$DOGE发币交易，仍可参与。）, @inkbitsv4（新建5天、0推文，无网站与预告素材，仅bio称Ink链上收藏品v4，暂列观察。）
- reject (30): @gminkonchain（Ink链上GM打卡工具，已上线运营，非极早期打新项目）, @DawnglassOnline（游戏项目且已发币上线（$DAWN），按规则游戏不收）, @SelectedInvests（KOL/内容创作者，非项目官号）, @AinaInterface（消费硬件AI戒指产品，非加密打新项目）, @SubwayRunCoin（已发币上线（$RUN pump），非极早期）, @CrabStar_io（已发币（$CRAB）且为游戏/社区项目，非极早期）, @runmoney_app（已上线DeFi储蓄应用，非极早期打新）, @CyberBu11（个人NFT收藏者/KOL号，非项目官号）, @QuestAndTrade（游戏项目且已发币上线（$EGGS），游戏类不收）, @HeyResearch（已发币（$HEY）的研究/数据平台，非极早期）, @leftclickbuynft（2009年老号、2万推的艺术家个人号，只发GM与艺术感慨，无任何新项目或可参与发行。）, @HODLonAnubis（$HODL 已上线并创20M市值新高，属已发币成熟meme，不符合极早期仍可参与。）, @RGB_Pioneers（每周RGB生态新闻汇总的资讯聚合号，仅纪念早期贡献者，自身无可参与发行或mint。）, @Oringold_（中文meme个人KOL号，只发概念解读与代币地址点评，无自有项目或发行。）, @AstraCoreGlobal（2023年已上线的多链钱包工具号，内容为自家钱包营销与他项推广，非极早期发行。）, @Anubis_Labs（AnubisChain核心生态孵化与资本机构号，发内容营销与声明，无自有可参与发行。）, @bittensor（Bittensor为已成熟运行的AI激励网络，本号几乎只转推，属老项目非打新。）, @Rocket_Swap_（已上线运营的Anubis链DEX，V2/V3/TWAP/DCA功能完备，非极早期新项目。）, @xploralx（Solana Mine-to-Earn App，XPLX已主网发币并开Open Beta，属已上线老项目。）, @AveaiGlobal（成熟多链行情与交易平台，运营多年，非极早期新项目。）, @briann1312（个人开发者号，meme币$2026已付费上DEX开盘，且非项目官方号。）, @DennisFurrer（Hyperliquid/Elysium个人开发者号，发布SDK更新，非项目官方打新号。）, @EMPEROR158519（TapeOut社区KOL个人号，多为转发与创意提案，非项目官方号。）, @maksimmoon（个人Doge爱好者号，自建小游戏已上测试网，非项目官方打新号。）, @easyforshopping（大KOL/博主号做giveaway与推广，个人号非项目官方号。）, @_itzsammy（个人政治/社会评论号，与加密打新无关。）, @0xOmnia（已发币项目 Kinetiq 团队成员的生态观察/个人号，非极早期可参与的一级打新官号。）, @xing8047（个人号且全部为转推，无官方项目或可参与打新信息。）, @playtcggo（浏览器位置游戏项目，beta 已上线仅 devnet 测试币调试，按规则游戏类不收。）, @JohnsmitMCN（中文交易员 KOL 号，点评 X Layer 量子猫 meme，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3662)：ufNext=245, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
