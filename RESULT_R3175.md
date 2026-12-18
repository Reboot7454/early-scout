# RESULT R3175

- 时间：2026-12-19 06:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 130.874 -> 130.824 | spendUsdEst≈0.0420
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 831 -> 881 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=11)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=427, bytes=2945736)

## 新收录 (1 张)

- ashi-fi｜ASHI｜@ashi_fi｜打新｜focus:false｜links.x=https://x.com/ashi_fi｜极早期项目官号（tw=2、fwing=2），官号自己发布 shielded vault 产品预告并明写 Soon，仍可参与，符合门槛

## 观察 / 拒绝

- watch (1): @Elevensonsol（已上线 NFT 系列（Magic Eden 有地板价），仅称迁移 coming soon，未见新 mint 或白名单开放，暂列观察）
- reject (8): @Nnewi_City（尼日利亚地方新闻媒体号，非加密项目官号，无任何代币或发射信息）, @cruelhandeth（个人号（自称 Ink 生态 Sentry 员工），内容为第三方 Kraken Launch 解说与生态基金表态，非项目官号）, @_bankr0bb3r（个人账号，仅推荐第三方项目 scrapcage 测试网，非项目官号）, @just_zazi（个人号，仅转发式自述申请第三方 whalespaint 白名单，非项目官号）, @MisterMilard（个人 Collector 号，晒 NFT mint 与 meme 互动，非项目官号）, @KurtG（Ink 生态个人号（生态负责人个人账号），非独立项目官号，无可参与打新）, @KarmaWallet_Eco（市场信号/研报型媒体号（独立运营，附属于 KarmaWallet），非新项目官号，不收）, @quditlive（$QUDIT 已上主网并公开合约地址，属已发币上线项目，不在新收录范围）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3176)：ufNext=881, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
