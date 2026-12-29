# RESULT R3662

- 时间：2026-12-29 13:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.388 -> 110.382 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 245 -> 295 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3048963)

## 新收录 (1 张)

- bcheckdev｜Bcheck｜@bcheckdev｜台子/Meme｜focus:false｜links.x=https://x.com/bcheckdev｜BNB Chain 极早期一口价 meme 发射台，Round 0 未开仍可参与，官号已发预告。

## 观察 / 拒绝

- watch (3): @HumanBehindArt（极新艺术账号仅有官网，零推文无任何官方公告，暂无法确认参与方式。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期代币发射台，测试网全面开放仍可参与，官号自发布预告。）, @inkbitsv4（Ink 链上收藏品极新账号但零推文，无官方公告或参与方式。）
- reject (30): @sebaudet26（这是个人账号（前 Zapper 联创、NFT 艺术家的个人动态），并非新项目的官方账号，也没有早期打新机会。）, @wiuwiu1189（这是个人画师、发烧友账号，主要在推 $BULLY 等二级 meme 和回购公告，并非参与早期项目的官方账号。）, @druidian（这是投资人 Dustin Trammell 的个人号，以转发为主，没有项目官方公告，也不是早期打新项目。）, @mecee（这是 TrammellVC 合伙人 Christopher Calicott 的个人生活号，并非项目官方账号，没有打新预告。）, @SubwayRunCoin（官方账号已明确宣布 $RUN 已上线并在交易，属于已发币的 meme 项目，不满足“极早期、仍可参与”的条件。）, @CrabStar_io（这是已经发币（$CRAB）的 Solana 游戏与社区项目，正在运营 TG 的 raid 和 XP 机器人，并非早期打新项目。）, @runmoney_app（这是已经上线运营的 Base 存币跑步理财产品（对接 Aave、Strava），属于成熟应用，而非极早期新发或打新项目。）, @CyberBu11（这是个人 NFT 收藏者的日常账号，发布冲地板、生活吐槽等内容，并非项目官方账号。）, @QuestAndTrade（这是 Solana 上的浏览器 RPG 游戏，$EGGS 已公开交易（数小时内成交 260 万），属于已经发币的游戏项目，按规则不收录。）, @HeyResearch（这是已经运营的开发者情报平台，$HEY 已流通，并开展付费安全审计；2027 计划只是产品预告，不是新项目的极早期参与窗口。）, @amiasmg（QED 合伙人个人号，仅金融科技投资观点，无加密打新项目。）, @RGB_Pioneers（RGB 生态资讯聚合/荣誉账号，非项目官方，无参与入口。）, @xploralx（Solana Mine-to-Earn 应用已发币上线（XPLX），非极早期打新。）, @Oringold_（中文 MEME KOL 个人号，仅分享叙事角度，非项目官方。）, @QEDInvestors（老牌 fintech 风投机构号，无加密打新项目或参与入口。）, @Bakxys（LayerZero CBO 高管个人号，ATLAS 已上线，非极早期打新项目。）, @AuraLayer（AI 收件箱产品，非加密打新项目，且已发币上线）, @LayerZero_Labs（LayerZero 官方实体号，非极早期打新项目）, @blakecduncan（个人号，Alchemy 工程师，非项目官号）, @LoopScale（已上线借贷协议，老项目，非极早期）, @HalseyHuth（个人号，Moonpay 员工，非项目官号）, @PayBox（已上线产品，AI 钱包工具，非极早期打新）, @kleffew94（个人号，非项目官号）, @HODLonAnubis（已发币上线 meme，非极早期）, @AstraCoreGlobal（已上线钱包产品，非极早期打新）, @Anubis_Labs（生态孵化器/资本机构，非极早期打新项目）, @caleb_banister（LayerZero 联合创始人个人号，内容为转推与零散闲聊，无任何新项目、发行或参与窗口，个人号不收。）, @Rocket_Swap_（Anubis 生态已正式运营的 DEX（V2/V3 流动性、TWAP、Range Limit 均上线），无新发行或可参与额度，属已上线项目。）, @arilitan（LayerZero 前 COO 个人号，原创仅 2 条且内容为闲聊与泛泛看好，无任何项目预告或参与方式。）, @omniriskio（AI 链上风险情报分析工具，属基础设施/数据产品，已运营且半年未更新，无 mint、预售或可参与额度。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3663)：ufNext=295, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
