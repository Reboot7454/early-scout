# RESULT R3047

- 时间：2026-12-16 15:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 151.446 -> 151.278 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 665 -> 715 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=28 nonNft=25 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2861307)

## 新收录 (1 张)

- gundariumgame｜GundariuM｜@GundariuMGame｜挖矿｜focus:false｜links.x=https://x.com/GundariuMGame｜官方推特宣布首个 pre-launch 活动上线，Gundar-Frame NFT 可立即 mint，并预告可挖新代币，项目极早期且仍可参与。

## 观察 / 拒绝

- watch (3): @smolemaru（NFT/艺术家个人官号，已有 $zaibatsu、$TACHI 等已上线资产，仅发「想在 Ink 上做点新东西」的意向式口风，未公布项目名、发行方式或任何可参与入口，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期，宣布 DogeOS 上程序化代币发射台 PAWUP 已就绪，仍处测试网可参与阶段。）, @xlayer（官号 0 推文、无简介无官网、关注 58，仅被 @tapeupio 观察链接提及，主体真实性未确认，列观察。）
- reject (29): @khouuba（产品 odall 已上线（try it now），是 AI 推理 marketplace，非代币打新，无 mint/预售/白名单等可参与入口，且为 2019 年老号、4133 推非极早期。）, @sigdonator（个人号（预测市场交易员/小交易公司创始人），推文仅谈线下会议与体育闲聊，无项目官号预告或可参与打新动作。）, @1stprompt（个人 AI 技术/模型话题号（nFOXLab 开发者），内容为开源模型越狱、监管评论，与加密打新无关。）, @thisisan_dy（极低关注个人号，唯一相关推文是转发他人 free mint 推荐链接（Notties），非项目官号自身预告。）, @getmintmoney（极早期但为支付公司内容营销号（getmint.money），只有商户结算科普贴，无 mint/预售/白名单/等待名单等任何可参与发行线索，属基础设施/支付业务。）, @riverbci（「silent speech」硬件/技术公司官号，全部 20 条均为转推、0 条原创，无任何发行、预售或可参与线索。）, @mostrobotic（YC S26 机器人硬件公司官号，仅 1 条原创（机器人晚宴直播邀请），非加密打新项目，且无任何代币/空投/白名单线索。）, @sososazesh（风投机构 Substance Fund 创始人的个人判断号，内容为首支基金 $15M 上线与创作/招聘观点，非打新项目、无代币发行或参与入口。）, @TobyLevy1014（AlumniVentures 投资人个人号，内容为投融资观点与跟投公告，非项目官号、无发行或可参与动作。）, @perptools（已上线运行的 perp DEX，属于成熟产品而非极早期打新项目。）, @CallPutApp（已上线期权交易应用，属于成熟产品而非极早期打新。）, @vesuxyz（Starknet 老牌借贷协议，已运行多年，非早期打新。）, @crypto_ninjas（加密新闻媒体号，非项目官方发行或发射台。）, @Dog_Planet_ERC（老 NFT/游戏项目，已多次铸造并上线，非极早期。）, @EkuboProtocol（Starknet 上已上线 AMM 基础设施，老项目。）, @nomorelabs（老牌 NFT 艺术集体，新系列推迟至明年，非当前可参与极早期项目。）, @trovesfi（已上线 DeFi 策略协议且曾遭攻击，老项目。）, @baltexio（已上线跨链隐私兑换服务，非极早期发射项目。）, @poidhxyz（该账号是已运营三年的社交悬赏平台，无代币且非极早期打新窗口。）, @Re7Labs（该账号是已成熟的 DeFi 金库管理人，只发布产品与 APR 内容，没有早期打新。）, @bittensor（该账号是成熟大项目账号，且官号原创推文为 0，没有极早期可参与的机会。）, @PyroZeroX（该账号是 GundariuM 创始人个人号，按规则个人号不收，项目本身已另行评估。）, @silentguyy66（该账号是 AI 工具/Grok 使用技巧内容号，没有项目，也没有代币或 mint。）, @MaxGuruAI（该账号是中文信号/喊单 KOL 号，不是项目自己的官方推特，且高风险。）, @xing8047（该账号是个人推广号，用 TapeOut 游戏返佣拉人充值，没有官方 mint 信息。）, @IhejirikaS48939（该账号是尼日利亚个人播客与足球闲聊号，与加密打新无关。）, @EMPEROR158519（该账号是 TapeOut 社区成员个人号，BEM 无上线日期且非官方公告。）, @HandlesLink（产品已在 Ethereum/Arbitrum/Base/BNB/Eden 全面上线，属已上线的支付基础设施，官号没有 mint、预售或代币预告。）, @BurakEth33（个人 KOL/社区建设者账号，内容为土耳其语时评、澄清声明与项目转述，非项目官号，也无自身发行预告。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3048)：ufNext=715, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
