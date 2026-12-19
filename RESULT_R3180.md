# RESULT R3180

- 时间：2026-12-19 09:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 66（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 1 + 候选复核 32）
- GetXAPI: balance_total 130.574 -> 130.507 | spendUsdEst≈0.0640
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1081 -> 1131 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=6 nonNft=6 | keywordSentToDs=6 | nonKwSentToDs=10 (probed=22)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=425, bytes=2944468)

## 新收录 (2 张)

- sterlinglabs｜Sterling Labs｜@sterlinglabs｜打新｜focus:false｜links.x=https://x.com/sterlinglabs｜官号简介写了「Waitlist Open」，并多轮发布 waitlist/产品预告；项目极早期（2026-11 建号）且仍可参与，按新门槛收录。
- antcolonyink｜Colony (ANTCOLONY)｜@antcolonyink｜打新｜focus:false｜links.x=https://x.com/antcolonyink｜官号宣布 $COLONY 债券/NFT 将在 launch 后 24 小时内开放，并绑定 Ink 与 $ANTx；项目极早期建号于 2026-12-19，仍可参与，按新门槛收录。

## 观察 / 拒绝

- watch (0): 无
- reject (14): @_bankr0bb3r（个人号（bio 写 @69jaburs，并自我调侃在麦当劳上班），仅用推荐链接推广他人项目 scrapcage，并非项目官号。）, @just_zazi（该账号是个人号，只发布自己申请第三方 @whalespaint 白名单的记录；项目官方推特并不是它。）, @MisterMilard（该账号是个人 NFT 玩家，只晒自己 mint 到 GTD/FCFS 的体验，没有自有项目的官方预告。）, @KurtG（该账号属于 Ink 生态团队成员的个人号，其内容多为生态宣传；它不是独立新项目的官方推特。）, @nft_mint_speed（该账号是 NFT mint 追踪机器人或媒体号，只播报已上线完成的铸造数据，不会成为可参与的打新项目。）, @kus_inaa（该账号是 NFT 收藏者和语音主持人的个人号，只转述第三方 Nylum 免费 claim，并非项目官方推特。）, @cruelhandeth（该账号是个人号（Ink/Sentry 创始人），主要内容是解读第三方 Kraken Launch $TENEO 的销售规则，并非项目官方推特。）, @blitzkrieg1999（该账号是个人号和收藏者，仅转发第三方 @UnicornGPrix、@originalbrokers 等 whitelist 活动，并非项目官方推特。）, @DogiDrc20（2023 年已发币的 DRC20 社区 meme 币，11k+ 持币者、已完成上线，不属极早期可参与打新。）, @ohalo（农业生物技术公司官号（杏仁/草莓育种），无代币、无 mint 或预售，非加密打新。）, @nairaprop（尼日利亚 CFD/合成品自营交易公司，做挑战赛促销，非链上打新或挖矿项目。）, @SoftSyncAI（AI CRM SaaS 已在 Product Hunt 上线销售，无代币、无 mint/预售，非加密打新。）, @speeddialtv（科技访谈播客/YouTube 节目账号，内容为 AI 与航天访谈，非打新项目。）, @celinehaverstad（SoftSync 联合创始人个人号，仅为 SaaS 宣发，非项目官方打新账号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3181)：ufNext=1131, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
