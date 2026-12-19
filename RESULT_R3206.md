# RESULT R3206

- 时间：2026-12-19 22:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 38（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 16）
- GetXAPI: balance_total 128.323 -> 128.281 | spendUsdEst≈0.0360
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2381 -> 2431 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=8 (probed=11)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2955037)

## 新收录 (1 张)

- zenoprotocolapp｜Zeno Protocol｜@zenoprotocolapp｜挖矿｜focus:false｜links.x=https://x.com/zenoprotocolapp｜极早期官方账号：仅 1 条推文、34 粉、fwing 4，有独立官网和明确项目定位，并发布带视频的创始人式预告“coming to @Stockereum”，按极早期官号预热必收规则收录，因无具体钟点，不设为 ≤2h 开盘。

## 观察 / 拒绝

- watch (2): @dmlsyndicate（Elvyn DAO 属 alpha 合作型 DAO 号，推文仅是与其他合集的联动预告，无自身铸造/代币发行或参与入口，暂列 watch。）, @Kyotoplacet0p（聪明号追踪捕获的极早期号（25 粉、126 推），但正文多为隐晦碎片与图片，无官网、无项目定位与参与方式，暂列 watch 待明确。）
- reject (5): @Prius633372（个人 NFT 合作经理、影响力账号，仅点评他人项目（Whalespaint 免费 mint），并非项目官方账号，无自身可参与发行。）, @0xKnownxd（内容写手、NFT 交易者类 KOL 账号，只讨论 @0xstraysnft、@AI_SlopRH 等他人白名单与 mint，并非官方账号。）, @goblinverse（0 推文、1 关注、0 关注者、无简介与官网，账号完全空白，无法认定为极早期项目官号。）, @just_zazi（个人 KOL 号（6.2 万推），仅表示自己已申请 @whalespaint 白名单，属第三方提及，非项目官方。）, @saprmarks（Anthropic 安全研究负责人个人号，内容为 AI 安全政策文章，与加密打新无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3207)：ufNext=2431, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
