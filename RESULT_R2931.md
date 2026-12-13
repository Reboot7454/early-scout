# RESULT R2931

- 时间：2026-12-14 04:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 132（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 52）
- GetXAPI: balance_total 32.882 -> 32.744 | spendUsdEst≈0.1300
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1099 -> 1149 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=20 nonNft=14 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2851004)

## 新收录 (2 张)

- despellapp｜De-Spell｜@DeSpellApp｜GIWA｜focus:false｜links.x=https://x.com/DeSpellApp｜GIWA 测试网 GASOK Phase3 的极早期官号，应用仍可参与且官号自述进展，符合收录
- qqlife｜QQ Life｜@QQLife_｜挖矿｜focus:false｜links.x=https://x.com/QQLife_｜官号自宣 12-14 15:15 CST 在 Flap/TapeX 发射并给出 CA，属极早期可参与首发

## 观察 / 拒绝

- watch (1): @makinafun（官方号确实极早期（tw56/fw9）且有官网，但通篇机器人行业分析，无 mint/白名单/上线等参与动作，列观察。）
- reject (23): @entropymarkets（科技/加密快讯聚合媒体号，非项目本体官号，无任何打新或参与入口。）, @lanceyyan（个人号，AI 对齐研究者日常观点输出，无项目发行。）, @Temi_eo（摄影师/NFT 玩家个人号，只转发他人 mint 与抽奖，非项目官号。）, @edeyow（个人号，为 @ZyperLabs 等代打/宣传，非项目官方发行账号。）, @zorkary（Dragonfly 招聘负责人个人号，非项目发行。）, @matto__matto（艺术家个人号，发布作品与日常，非极早期项目官号。）, @j_mart（个人号，前 Coinbase 员工发表观点，无项目发行。）, @asiangirlintech（个人 KOL 号，线下活动与日常分享，非项目官号。）, @tcoratger（以太坊基金会研究员个人号，抗量子技术讨论，非项目发行官号。）, @crypto_ninjas（加密新闻媒体号，日更资讯与行情解读，无自有项目与打新事件）, @newonpolsia（AI 应用聚合播报机器人，单日数百条他人应用上线，无自有代币与打新事件）, @NoosProtocol（NOOS 代币已上线并持续排放、销毁与 DEX 流动性调整，属已发币项目）, @GIWA_by_Upbit（Upbit 自有链官方号，属链基础设施且主网未上线，无自身打新事件）, @EkuboProtocol（2023 年起已上线的 Starknet 主流 AMM，属成熟老项目）, @perptools（DEXTools 官方永续 DEX，产品已上线运营，非极早期项目）, @rgXser（个人数字艺术家账号，讨论 Ordinals 被盗事件，无自有项目发行）, @Zun2025（个人 DeFi 研究员/安全 KOL 号，仅转述他人销售与新项目，无自有发行）, @xing8047（个人 KOL 号，仅转发并推销 Tape 游戏充值返佣，属游戏推广，非项目官号。）, @Hammadbtc（个人艺术家号，Pressmarks 免费 mint 已 10000/10000 售罄，已不可参与。）, @DX_VAI_（个人 KOL 内容号，发 TapeOut $BEM 宣传视频，非项目官号且已发币。）, @EMPEROR158519（个人分析师号，发布 TapeOut/Tape Stream 讲解视频，属内容号非项目官号。）, @zh（2007 年老个人技术号，仅分享 CLI 钱包与 LLM 教程，非打新项目。）, @xlayer（0 推文、0 关注、无简介无官网的空壳号，无法确认任何项目，且 XLayer 为主流链非打新。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2932)：ufNext=1149, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
