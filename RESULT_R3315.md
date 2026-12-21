# RESULT R3315

- 时间：2026-12-22 05:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 50（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 120.222 -> 120.168 | spendUsdEst≈0.0480
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1597 -> 1647 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=3 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=12 ; deepseek-flash(thinking=True) ok n=12 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2886870)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (5): @twilightlabs（极早期跨链隐私现金/抵押项目，官号仅1条观点推文，无mint或预售预告，列观察。）, @milo_labs（零推文、无简介，仅有官网，信息不足无法判定，列入观察待后续公告。）, @xlayer（零推文零bio，仅经 TapeLaunch WatchLink 发现，无项目与发射信息，暂列观察。）, @VibeCoinOnAnon（已运行一年多的 Vibing Cat meme 社群号（TierD），仅持续预热 DogeOS 主网上线，无本项目新 mint/新发行信号，暂列观察。）, @milo_labs（官号 0 推文无简介，仅有 milolabs.com 域名，无任何预告或参与入口，暂列观察待其发出首个信号。）
- reject (19): @hesxbett（线上赌场促销号（免费旋转优惠码），无代币/发射/参与线索，非加密打新项目。）, @0xundess（个人KOL/代打mint服务号，讨论他人项目成交，非项目官方账号。）, @OntorWeb（个人账号寻回旧号重建，无项目/发射信息。）, @pushcreator（创作者分发网络已正式上线（Push is live），属已上线基础设施，非极早期打新。）, @SuperAppInc（AI多人协作聊天产品，零推文，与加密打新无关。）, @BlockScholes（2020年成立的加密衍生品数据研究机构，做研报与机构数据订阅，非打新项目。）, @natal1e_c（个人VC/硬件DIY博主（3D打印迷你电脑），非项目官方账号。）, @LevelsCommunity（Discord交易社群导流号，零推文，无项目、代币或发射信息。）, @VibeCoinOnAnon（DogeEVM 上已发币上线的成熟meme（2850推、2025年创建），非极早期可参与项目。）, @xlayer（0 推文、无简介、无官网的疑似抢注空号，仅出现在 @TapeLaunch 关注链接，无任何项目信号。）, @hesxbett（在线博彩赌场推广号，已上线派发 FS50 优惠码，非加密打新项目。）, @0xundess（个人 KOL/代打新服务号（ACO），非项目官方账号。）, @OntorWeb（个人账号重建叙事，无项目、无产品、无发行信号。）, @pushcreator（Web3/AI 创作者分发基础设施，产品已上线（Push is live），非代币发行或打新。）, @SuperAppInc（AI 多人协作聊天产品，非加密项目，且官号零推文。）, @BlockScholes（2020 年成立的机构级加密衍生品数据研究媒体，非打新项目。）, @twilightlabs（已成型的隐私跨链资产项目，单条观点引用推文，无任何新发行或参与信号。）, @natal1e_c（个人号，内容为开源迷你电脑 DIY 与日常，非加密打新项目。）, @LevelsCommunity（交易 Discord 社群引流号，非项目官方打新账号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3316)：ufNext=1647, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
