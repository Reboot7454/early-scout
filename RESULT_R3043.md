# RESULT R3043

- 时间：2026-12-16 12:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 152.174 -> 152.017 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 17, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 465 -> 515 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=24 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2862251)

## 新收录 (2 张)

- ordgent｜Ordgent｜@ordgent｜打新｜focus:false｜links.x=https://x.com/ordgent｜官号极早期（tw=5、fwing=0）且已发币并宣布live，属可参与的极早期AI agent打新项目。
- btc-quantum｜Bitcoin Quantum｜@btc_quantum｜打新｜focus:false｜links.x=https://x.com/btc_quantum｜官号自报测试网阶段、外部审计完成、主网瞄准 2027 Q1 且发“Coming Soon”预告，属仍可参与的早期项目。

## 观察 / 拒绝

- watch (3): @anonymousdogbtc（2 天新号，持续发 Bdog/BTC 匿名主题视频图片，但官号未发任何 mint/白名单预告，无官网，先列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台（tw=23、fwing=14），官号预告launchpad，仍可参与，按发射台规则收录。）, @xlayer（0 推文、无简介无官网的空号，仅被 @tapeupio 关注链接提及，官号未发任何内容，暂不建卡。）
- reject (24): @ueisol（代币已在 pump.fun 发币上线（bio 带 CA），推文仅为 $UEI 段子营销，非预售打新）, @transcendxmcp（$TRDX 已上线 Robinhood Chain 并锁定团队供应，属已发币的基础设施/工具项目）, @riverbci（脑机/静默语音硬件公司，官号 0 条原创全是转推，与加密打新无关）, @mostrobotic（YC S26 机器人公司，仅一条线下晚宴直播预告，非加密项目）, @sososazesh（Substance Fund 合伙人个人号，内容是基金募投与招人，非项目官号）, @TobyLevy1014（Alumni Ventures 投资人个人号，内容为创投观点与融资点评）, @VartoDotCom（AI 数学形式化验证公司，推文讲 PutnamBench 成果，无代币无 mint）, @EnhancedRadar（航空监控系统公司，官号仅 1 条原创 API 案例，非加密项目）, @substratemag（前沿科技访谈媒体号，内容是 AI 算力/模型视频访谈，非项目方）, @perptools（已上线运行的perp DEX，非极早期项目，且为成熟产品。）, @crypto_ninjas（新闻研究类媒体号，非项目官号，不收录。）, @flarememecoins（Flare链上meme币数据追踪/科普号，非发射台或代币首发项目。）, @Dog_Planet_ERC（老项目（2021年创建）NFT/游戏生态，已发币上线，非极早期。）, @nomorelabs（2023年老项目链上艺术集体，已发币上线，非极早期。）, @baltexio（已上线运行的隐私跨链swap产品，成熟项目，非极早期。）, @upshift_fi（已上线稳定币收益基础设施，成熟项目，非极早期。）, @Kinetiq_xyz（Elysium已live上线，非极早期，且为成熟项目。）, @bittensor（TAO 主网运营多年、已发币上线，官号 0 条原创只有转推，不满足极早期。）, @silentguyy66（个人 AI 内容/KOL 号，只发产品演示与软文，无项目官网与代币发行。）, @HandlesLink（支付类产品已多链上线（Ethereum/Base/Eden 等），无代币或发行计划，不属极早期。）, @IhejirikaS48939（个人生活/足球播客账号，无任何加密项目或发行信息。）, @xing8047（中文个人 KOL，用返利链接拉群推广 Tape 类游戏，非项目官号且属游戏推广。）, @BurakEth33（土耳其个人 KOL/创始人账号，内容为项目点评与生活吐槽，非官方发行号。）, @EMPEROR158519（个人社区成员号，转发宣传 TapeOut/BEM，非项目官方账号。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3044)：ufNext=515, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
