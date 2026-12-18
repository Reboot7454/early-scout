# RESULT R3154

- 时间：2026-12-18 20:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 132.157 -> 132.114 | spendUsdEst≈0.0410
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2898 -> 2948 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=435, bytes=2940740)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @ethcforg（这是以太坊社区基金会与基础设施科普官号，没有代币发行或打新预告，属基础设施类，不收录。）, @LYSIOS（这是 AI 开源模型与红队研究博客号，不是加密打新项目，也没有任何 mint 线索，不收录。）, @mhizzy_bby（这是个人 Web3 博主，内容为 Gm、生活类视频，没有项目定位与发行预告，不是项目官号。）, @Crypto_Nerrd2（这是个人 KOL 小号（自称主号被封），内容为 Solana meme 喊单与转推，不是项目官号。）, @fiatovershadow（这是个人号，唯一原创是 5 月 pump.fun 代币喊单，代币早已发行，也没有官号预告。）, @LeeJacobs（这是 Long Journey VC 投资人的个人号，内容为感言与 VC 品牌宣传，不是打新项目。）, @H1G3GMGN（这是个人开发者号，发布自制的 GMGN 钱包提醒插件，属工具或个人内容，不是项目官号。）, @btcbigshort（这是个人交易员，「4000+ coming soon」指 BTC 价格预期而非 mint，不是项目官号。）, @0xStorm（这是个人号，已发行 pump.fun 代币并持续喊单持有，属于已上线 meme 非早期可参与项目。）, @ThalexGlobal（这是 2020 年成立且已上线的期权与期货交易所，属于成熟老项目，不是极早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3155)：ufNext=2948, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
