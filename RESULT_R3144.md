# RESULT R3144

- 时间：2026-12-18 15:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 133.208 -> 133.057 | spendUsdEst≈0.1330
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2398 -> 2448 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=69 nonNft=67 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2932004)

## 新收录 (5 张)

- purr-rh｜PURR｜@purr_rh｜台子/Meme｜focus:false｜links.x=https://x.com/purr_rh｜官号极早期（tw=1、fwing=2），bio明确写 launching soon on Pons · Robinhood Chain，属官号自述预告，符合新收录门槛。
- sentrylauncher｜Sentry Launcher｜@sentrylauncher｜台子/Meme｜focus:false｜links.x=https://x.com/sentrylauncher｜官号自述 Token launch and trading product，有官网 sentry.trading，最新推文宣布 Sentry Ink Points 上线，属极早期发射台可参与。
- aegisseal｜AEGIS｜@aegisseal｜Elysium 生态｜focus:false｜links.x=https://x.com/aegisseal｜该账号是 Elysium 上预编译原生的 delta-neutral 金库官方号，创建仅约一个月，关注者仅 56 人；金库合约尚未上线、审计已申请，仍处极早期且代币仍在流通、激励可参与。
- hillelysium｜The Hill｜@HillElysium｜Elysium 生态｜focus:false｜links.x=https://x.com/HillElysium｜该账号是 Elysium 上的极早期社交交易终端，官号确认 Beta 很快开放，并给 Discord 前 25 名用户测试名额，仍可参与。
- hush-p00l｜Hush｜@Hush_P00L｜Elysium 生态｜focus:false｜links.x=https://x.com/Hush_P00L｜该账号是极早期 Elysium 隐身挂单协议，只有 48 粉，官号高频发布产品演示并参加 Precompiles 黑客松，目前仍处于测试和可参与阶段。

## 观察 / 拒绝

- watch (7): @boboboro_roboto（Discord #alpha-1 捕获但官号零推文、无官网无定位，无法确认项目性质，暂列观察。）, @orisondev（有官网 orison.dev 且 Discord #alpha-1 捕获，但官号零推文、无任何预告用语，暂列观察。）, @chip_in__（有官网 chip-in.exchange 且 Discord #alpha-1 捕获，但推文为算力市场内容、无明确打新预告，暂列观察。）, @PRH_Labs（有官网 prhlabs.xyz 且 Discord #alpha-1 捕获，但官号零推文无预告，暂列观察。）, @caliofun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 该账号是 Elysium 上极早期的发射台官方号，2026-11-30 创建、205 粉丝；每个新代币自带 HyperCore 上币基金且链上公开，尚未发币，仍可参与，且已报名 Elysium Precompiles Hackathon。）, @stray_fi（Elysium 上早期数据终端官号，$STRAY 已在 Montra 发币上线，目前没有可参与的新开盘或预售。）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 官方账号 12-08 才创建、fwing=3 的极早期项目，dapp 免登录试跑与开源 SDK 均已上线、可立即参与；虽无 mint 钟点，按新收录门槛照样收录。）
- reject (22): @MazeOfGains（已上线运营的游戏项目（playmog.xyz，迁移至 Ink 链），非极早期打新，游戏类不收。）, @SlaterHeil（个人号（KAST 增长负责人），非项目官号，个人号不收。）, @arney（个人号（Blockchain.com BD 负责人），非项目官号，个人号不收。）, @SouvToyDrive（已发币 $TOYS 并上线 souvenir.gg 的慈善玩具活动，非极早期打新，已发币项目不收。）, @abliondotai（项目已发行代币 $ABLION 并已在 Elysium 上线，且已多次回购销毁、运行 Atlas 产品，属于已发币上线的成熟项目，不再算极早期。）, @perptools（PERPTools 是 DEXTools 官方永续合约 DEX，已有 5.5 万粉丝，并于 2024 年创建；项目现已上线，并进入 Season 2 积分阶段；LayerZero Atlas 也已接入，属于成熟老项目。）, @contrarian_hq（该账号是机器人/仿真训练环境方向的 AI 实验室，没有代币、没有官号预告也没有可参与的加密打新信息，并且是基础设施类项目，因此按规则不收录。）, @crypto_ninjas（该账号是加密货币新闻与研究媒体，有 5.7 万粉丝和 7.7 万条推文，仅发布行业新闻解读，属于媒体号，按规则不收录。）, @LayerZero_Labs（该账号是 LayerZero Labs 企业官方号，仅发布 2 条关于用 1000 万美元回购 $ZRO 的公告，项目早已上线且已有代币，不属于极早期打新。）, @karlinlabs（该账号是科研实验室自动化方向的 AI 基础设施项目，关注者仅 10 人、共 0 条推文，无代币、无官号预告，也没有打新可参与信息，因此不收录。）, @Bound_Exchange（该账号是 Bound Exchange（无到期期权/边界交易）官方号，2024 年创建、3.2 万粉丝、1467 条推文，Beta 已上线并需私信申请，属于成熟上线的衍生品产品，非极早期。）, @OrdoLabs_（该账号是 YC F26 的湿实验室自动化 AI 公司，已有付费试点，与加密代币无关且已上线运营，无打新可参与内容，因此不收录。）, @caleb_banister（账号为 LayerZero 联合创始人的个人号，不是新项目，且 ZRO 已发行上线，不符合极早期条件。）, @DogiDrc20（该项目 2023 年发行的首个 DRC-20 老项目，已经上币并拥有上万持有者，不符合极早期条件。）, @DiogenesElysium（该预测市场平台已在 Elysium 发币上线，并开始销毁手续费；不属于未开售的极早期打新项目。）, @arilitan（该账号是 LayerZero 前 COO 的个人号，内容以招聘和投资观点为主，不是项目账号，也没有可参与的打新。）, @harmonixfi（该收益优化协议从 2023 年起已有成熟产品和代币，Elysium 新模块仍在开发中，没有可参与的未开售窗口。）, @amiasmg（该账号是 QED Investors 合伙人的个人号，内容只有风投观点，没有项目或打新。）, @QEDInvestors（该账号是通用风投机构号，内容为金融科技行业报告，不是打新项目。）, @Numpayapp（该账号是 2025 年中已上线运营的跨境支付应用，有营收、代币销毁记录和奖励活动，不是极早期仍可参与的新打新项目。）, @Bakxys（LayerZero 高管个人号，并非项目官方账号，而且 LayerZero 早已发币成熟，没有早期参与窗口。）, @blakecduncan（Alchemy 员工个人号，只讨论以太坊 bundler 与后量子签名，并非项目官方账号，也没有发行线索。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3145)：ufNext=2448, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
