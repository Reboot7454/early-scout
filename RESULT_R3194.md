# RESULT R3194

- 时间：2026-12-19 16:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 101（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 5、Mentions 2 + 候选复核 44）
- GetXAPI: balance_total 129.146 -> 129.041 | spendUsdEst≈0.0990
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1781 -> 1831 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=18 nonNft=17 | keywordSentToDs=12 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2950984)

## 新收录 (3 张)

- hostmasonsol｜Hostmas｜@hostmasonsol｜台子/Meme｜focus:false｜links.x=https://x.com/hostmasonsol｜极早期圣诞机器人Meme官号，官网倒计时预告惊喜，仍可参与。
- acepyr｜Acepyr｜@acepyr｜台子/Meme｜focus:false｜links.x=https://x.com/acepyr｜官号宣布代币化预测市场BETA即将发布，仍可参与测试网。
- hoproyalepad｜HopRoyale｜@HopRoyalePad｜台子/Meme｜focus:false｜links.x=https://x.com/HopRoyalePad｜极早期发射台官号，已在Robinhood Chain上线并预告BNB Chain即将到来。

## 观察 / 拒绝

- watch (0): 无
- reject (19): @blitzkrieg1999（个人KOL号，仅转发他人mint活动，非项目官号）, @MazeOfGains（游戏项目（Maze of Gains），规则明确游戏不收）, @saprmarks（Anthropic研究员个人号，AI安全议题，非加密项目）, @EminAhmadov14（个人KOL号，转发他人项目与referral链接，非项目官号）, @alecwilcock（ElevenLabs员工个人号，AI语音产品推广，非加密项目）, @srijitiyer（斯坦福AI研究学生个人号，非加密项目）, @harborframework（AI agent评测框架基础设施，非加密打新项目）, @mysterymeat（个人号，推广0x4Mica x402 RPC服务，非项目官号）, @skynetinusol（已发币meme（$SKYNETINU），非极早期未开盘项目）, @p0kadevil86（个人号，推广他人Solana meme币，非项目官号）, @Amoh_AI（AI医疗研究公司，非加密打新项目，无代币或发行线索。）, @FristResearch（AI强化学习环境研究公司，无加密代币或发行线索。）, @ohalo（农业生物科技公司，非加密项目，无代币发行线索。）, @nairaprop（尼日利亚CFD自营交易公司，非加密打新项目。）, @SoftSyncAI（AI CRM SaaS产品，非加密项目，无代币发行线索。）, @speeddialtv（科技新闻播客节目，非加密打新项目。）, @hypecasinocc（$HYPEC已发币上线，属已上线项目，非极早期打新。）, @celinehaverstad（这是创始人个人账号，推广的是一家已经上线的 AI CRM SaaS（SoftSync），没有代币、mint 或预售，不属于加密打新标的。）, @spinor_（这是个人 KOL 评论号，只是泛泛谈到 @Enter_Elysium 与 @MontraXYZ，没有具体部署或测试网公告，也没有仍可参与的入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3195)：ufNext=1831, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
