# RESULT R3656

- 时间：2026-12-29 10:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.509 -> 110.504 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3062 -> 3112 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3051208)

## 新收录 (1 张)

- twinlayerfun｜Twinlayer｜@Twinlayerfun｜台子/Meme｜focus:false｜links.x=https://x.com/Twinlayerfun｜极早期双链发射台官号，仅1条推文即公布Solana与X Layer双毕业机制，仍可参与。

## 观察 / 拒绝

- watch (5): @renaissCLTB（YZi Labs 背书的成熟卡牌资产平台，12-28 预告与 @Stoxesfun 新合作「coming soon」但无发行细节与钟点，列观察待明确新一期发行。）, @CocoroShibaCoin（BSC 新 Meme 已在 Four.meme 联合曲线 fair launch 开卖，官号只有喊单无新的参与窗口，社区极小，列观察）, @HumanBehindArt（12-23 新建官号仍 0 推文，无任何预告图文或参与信息，暂列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态可编程代币发射台官号，官网/文档清晰，测试网已全面开放仍可参与，属极早期发射台且官号持续发进展）, @inkbitsv4（极早期Ink链收藏品项目但官号0推文，无任何预告或参与信息。）
- reject (28): @SubwayRunCoin（官号已于 12-29 00:27 宣布代币在 pump.fun 上线交易，属已发币上线，不再满足未开盘打新条件。）, @CrabStar_io（$CRAB 已流通、产品与浏览器小游戏均已上线运营，属游戏类老项目，不符合极早期打新。）, @runmoney_app（为 Base 上已运营的 USDC 储蓄跑量应用（Aave/Strava），非打新项目、无代币发行。）, @CyberBu11（个人 NFT 收藏/交易者账号，非项目官号，且仅讨论他人项目（Grimveil、Hooja 等）。）, @QuestAndTrade（$EGGS 已上线交易（24 小时成交百万级），且为浏览器 RPG 游戏类项目，按已发币上线与游戏排除。）, @HeyResearch（$HEY 已流通、为数据分析/安全审计型基础设施老项目，非极早期打新。）, @playlumenfield（浏览器像素农场游戏，2.0 已上线、免费游玩，无代币与发行预告，按游戏与无打新参与点排除。）, @farmingfungame（官号 12-29 仅发「Hi!」，简介明确声明无代币、无空投、无收益承诺，缺可参与打新点。）, @SaiyanCryptoZ（2017 年起的老 KOL 个人号，仅发链上叙事与代币点评，无自有项目发行。）, @leftclickbuynft（NFT 艺术家个人品牌号，2009 年老号 2 万推，非新项目发行，无任何打新/参与窗口）, @Oringold_（中文 KOL 个人号，只发 MEME 叙事、CA 与 CAS20 标准解读，非项目官号）, @amiasmg（QED Investors 合伙人个人号，内容为 fintech/VC 讨论，非加密打新项目）, @RGB_Pioneers（BTC RGB 生态资讯聚合号，汇总他方进展，非项目官号，也无自身发行或参与入口）, @EKG369PLS（PulseChain 行情/安全评分 DEX 看板，属工具基础设施类，无代币发行或参与窗口）, @QEDInvestors（老牌 fintech 风投机构官号，与极早期打新无关）, @meleemarkets（Solana 创作者预测市场，beta 已上线运营、2.8 万粉，非极早期打新窗口）, @Bakxys（LayerZero Labs CBO个人号，非项目官号，且ATLAS已上线。）, @MidasHandxyz（LitVM测试网预测市场已上线运行，属已发币/已上线项目非极早期。）, @clanker_world（成熟发射台官号，5.8万推文且已长期运营，非极早期。）, @LayerZero_Labs（LayerZero Labs官方实体号，已发币ZRO且为老项目。）, @auralaunchorg（LitVM上融资基础设施已公测运行，属已上线项目非极早期。）, @blakecduncan（Alchemy工程师个人号，非项目官号，内容为技术讨论。）, @LoopScale（Solana借贷协议已长期运营，属老项目非极早期。）, @HalseyHuth（Moonpay/Paybox个人号，非项目官号，内容为AI与x402讨论。）, @PayBox（MoonPay生态的AI代理钱包产品，多端已上线运营，属基础设施且无任何新发行或可参与额度，不符合「极早期、仍可参与」。）, @kleffew94（个人账号（x402共同作者Kevin），发的是AI代理与开发观点帖，非项目官号也无发行或可参与活动。）, @HODLonAnubis（Anubis链上$HODL meme币已上线交易并宣布$20M市值新高，属于已发币上线项目，无可参与窗口。）, @AstraCoreGlobal（2023年成立的Anubis链钱包产品官号，近期仅推广第三方$CALLDOG白名单与上线，自身无新发行、非极早期可参与项目。）
- 404/失效 (2): @giwa, @marygooneratne
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3657)：ufNext=3112, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
