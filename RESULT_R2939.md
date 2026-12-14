# RESULT R2939

- 时间：2026-12-14 08:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 130（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 48）
- GetXAPI: balance_total 31.503 -> 31.353 | spendUsdEst≈0.1280
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1499 -> 1549 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=20 nonNft=17 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2851613)

## 新收录 (1 张)

- apex-inu｜Apex.INU｜@Apex_INU｜台子/Meme｜focus:false｜links.x=https://x.com/Apex_INU｜Solana pump.fun 公平发射的极早期 meme 官号，仍可参与，视频/PFP 工具持续更新

## 观察 / 拒绝

- watch (1): @xlayer（零推文零简介账号，仅被WatchLink提及，官号未发声，无法确认官方项目，列观察。）
- reject (22): @Lewis_burgess（个人交易员KOL号，无项目官号身份，也无任何打新或开盘预告。）, @vibedcards（$VIBED已发币并上线Bitget，产品已正式运营，不属于仍可参与的极早期阶段。）, @asiangirlintech（个人账号，内容为线下活动与生活分享，没有代币或发行预告。）, @tcoratger（以太坊基金会研究员个人技术号，无项目发行或打新内容。）, @mustafa01ali（Shopify工程高管个人号，内容为AI工具与职业观点，无任何发行预告。）, @HadickM（Dragonfly合伙人个人VC号，只谈行业观点，不发项目预告。）, @alteperfect（KOL营销号，内容为互动玩梗与情绪内容，无项目官号预告。）, @Amnaaach_（1/1 NFT艺术家个人号，仅点评他人项目，自身无发行预告。）, @Iam_niekel（项目宣发/KOL号，内容为第三方生态科普与软文，无自身发行预告。）, @Sikes_（Public COO个人号，讨论股票与支付观点，无代币发行或打新内容。）, @crypto_ninjas（加密新闻媒体号，只转载资讯解读，非项目官方发行）, @newonpolsia（机器人自动播报第三方 app 上新，无代币发行或白名单可参与）, @EkuboProtocol（Starknet 成熟 AMM，产品与代币早已上线，非极早期）, @pecunfinance（$PEN 已上线交易并销毁，仅剩迁移公告，非未开盘）, @perptools（DEXTools 旗下成熟永续 DEX，产品早已上线）, @Zun2025（个人研究/安全分析号，只转述他方 Legion 销售信息）, @Fizzy_web3（TapeOut 生态 KOL 个人号，非项目官方且无发行窗口）, @FantasyWhales（AI 机器人行情喊单号，无项目、无发行）, @xing8047（个人号推广链游并附返佣链接，非打新项目官号）, @DX_VAI_（个人KOL内容创作者，仅宣传TapeOut等他项目，无自有项目官号或打新预告。）, @EMPEROR158519（个人创作者号，发布TapeFly/Tape Stream等他项目介绍视频，无自有项目或打新预告。）, @zh（个人软件工程师号，分享技术链接与开源钱包，无项目官号或打新预告。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2940)：ufNext=1549, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
