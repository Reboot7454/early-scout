# RESULT R3650

- 时间：2026-12-29 07:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.643 -> 110.63 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2762 -> 2812 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3052211)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @Bitcat_RGB（RGB 生态社区项目，官号仅提 3% 空投与「something cooking」，无明确可参与入口或时间，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: PAWUP 是 DogeOS 上的极早期可编程代币发射台，官方账号持续更新，测试网已全面开放，仍可参与，因此收录。）, @HumanBehindArt（账号于 2026-12-23 新建，只有官网和简介，官方账号 0 条推文，没有官方预告可核实，因此只能观察。）, @inkbitsv4（账号于 2026-12-27 新建，简介称是 Ink 上的链上收藏品 v4，但官方账号 0 条推文且无网站，因此暂列观察。）
- reject (30): @Slime_Genesis（游戏已正式上线并已发币，属已上线老项目，非极早期可参与打新。）, @playbreakwater（浏览器 FPS 游戏已上线并发币，属游戏类且非极早期。）, @CarrotOverload（浏览器农场游戏，属游戏类，且已公布上线时间并进入发行阶段。）, @InkHubHQ_（Ink 链资讯/行情聚合媒体号，非项目官号，属媒体类不收。）, @TheLandink（Ink 链村庄建设 NFT 游戏，属游戏类不收。）, @SubwayRunCoin（Meme 币已正式上线并发 CA，非极早期可参与阶段。）, @CrabStar_io（Solana 社区项目已发币 $CRAB 并运营多时，属已上线老项目。）, @runmoney_app（Base 上跑步存币收益产品，属基础设施/DeFi 应用，非打新项目。）, @Sumitboy_007（个人号运营的 Internet Court Room 已发币 $COURT 并上线，属个人号+已上线项目。）, @tudum（该账号只有 8 个关注者，0 条推文，无简介、无官网、无任何项目信息，因此无法评估。）, @Oringold_（中文区的 MEME 交易 KOL 个人号，只发布角度和叙事解读，自身并非项目方，不收录。）, @amiasmg（这是 QED 投资人的个人账号，内容为金融科技与 AI 观点，与加密项目首发无关。）, @QEDInvestors（这是传统 fintech 风险投资机构账号，只发布行业报告与观点，不是加密一级市场的打新项目。）, @clanker_world（这是 Base 和 Farcaster 上的成熟代币发射台，运营已超过一年且体量巨大，不属于极早期或仍可参与的窗口。）, @MynerBtcMine（该代币已在 Solana 和 Raydium 上线，账号以高频复制刷屏方式营销，既非尚未开盘的极早期项目，也不是官方预告型。）, @Bakxys（这是 LayerZero Labs 高管的个人账号，只发布公司战略观点，不是需要建卡的新项目官方账号。）, @LayerZero_Labs（LayerZero 官方金库公告，$ZRO 已上线流通的成熟大项目，非极早期打新。）, @blakecduncan（Alchemy 工程师个人号，谈 AI 智能账户/以太坊升级，非项目官号。）, @LoopScale（Solana 上借贷协议，产品与金库已长期运营，属成熟老项目。）, @HalseyHuth（Moonpay/PayBox 员工个人号，讨论 x402 与 AI 工具，非项目官号。）, @PayBox（已上架 iOS/Android 的 AI Agent 钱包产品，成熟基础设施，非极早期项目。）, @kleffew94（x402 白皮书作者个人号，谈 AI 界面与工具，非新项目官号。）, @HODLonAnubis（$HODL 已在 OFTFUN 发行并上 CoinGecko，属已上线 meme，不收。）, @AstraCoreGlobal（AstraCore 钱包为已上线基础设施，仅推广别家白名单，非自身早期首发。）, @Anubis_Labs（Anubis 生态孵化器/资本机构，属基础设施与投资方，不收。）, @caleb_banister（LayerZero 联合创始人个人号，推文稀少且无任何打新信息。）, @Rocket_Swap_（产品已上线运营的 Anubis 链上 DEX，推文全是功能宣传与互动问答，无任何早期参与窗口或 mint/预售。）, @arilitan（个人号（前 LayerZero 高管），推文为个人投资感想，无项目官方发布或早期参与入口。）, @omniriskio（AI 风险情报工具，内容为行情风险科普帖且已停更 6 个月，无 mint/预售/早期参与入口。）, @fab2（半导体制造公司（已完成 5 亿美元 A 轮），非加密打新项目，无代币或早期参与机制。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3651)：ufNext=2812, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
