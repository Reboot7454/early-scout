# RESULT R2935

- 时间：2026-12-14 06:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 122（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 46）
- GetXAPI: balance_total 32.175 -> 32.04 | spendUsdEst≈0.1200
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1299 -> 1349 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=19 nonNft=15 | keywordSentToDs=13 | nonKwSentToDs=10 (probed=37)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=393, bytes=2853478)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (23): @emhan02（个人号（SF Data 幕僚长），非项目官号，无任何打新预告）, @Temi_eo（个人摄影师号，仅参与他人 mint（@perpsonx），非项目官号）, @edeyow（个人号（ZyperLabs 开发者），非极早期项目官号，所述 mint 多为已发生）, @Lewis_burgess（个人交易者号，无项目官号也无打新预告）, @j_mart（个人号（前 Coinbase），观点评论为主，非项目官号）, @asiangirlintech（个人号（getoffline 线下活动），非代币项目官号）, @tcoratger（以太坊基金会研究员个人号，技术讨论非打新项目）, @mustafa01ali（个人工程师号，晒自建应用，非项目官号与打新）, @HadickM（Dragonfly 合伙人个人号，行业评论非项目官推）, @alteperfect（NFT KOL 个人号，无自有项目官推与极早期预告）, @crypto_ninjas（加密新闻媒体站，只做CAS20等资讯解读，非项目官号也无打新可参与。）, @newonpolsia（平台自动播报新用户站点，50万条推文，非极早期项目发行。）, @NoosProtocol（NOOS已发币上线运行，代币排放/DEX池/销毁数据齐全，非极早期。）, @EkuboProtocol（Starknet上成熟AMM基础设施，产品长期在线，非极早期打新。）, @perptools（DEXTools官方永续DEX，产品已上线交易并带推荐返佣，非早期发行。）, @rgXser（个人创作者账号，讨论Ordinals被盗与链上艺术，非项目官号。）, @Zun2025（个人研究员号，仅第三方转述Legion上$TOWN销售，自己无发行。）, @FantasyWhales（自称机器人，只做行情解读与异动播报，非项目官号。）, @xing8047（中文个人拉人号，推广Tape游戏充值返利与下级分销，非项目官号。）, @DX_VAI_（KOL内容号，为TapeOut/$BEM做宣传视频，自己不发项目。）, @EMPEROR158519（个人分析师号，只做已发币 TapeOut/$BEM 生态的二创视频，非项目官号也无新盘可参与。）, @zh（个人工程师号，只发 CLI 钱包与 LLM 教程，无任何项目官号预告或可参与入口。）, @xlayer（零推文、无简介、0 关注的空壳占位号，无法确认任何项目官号身份。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2936)：ufNext=1349, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
