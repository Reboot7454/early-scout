# RESULT R3242

- 时间：2026-12-20 16:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.777 -> 125.731 | spendUsdEst≈0.0420
- smartFollow: {"calls": 17, "newHits": 5, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1064 -> 1114 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2934582)

## 新收录 (1 张)

- inkcelss｜Inkcelss｜@Inkcelss｜打新｜focus:false｜links.x=https://x.com/Inkcelss｜Ink 链新 NFT 项目官号（新注册、tw 极少），官号确认 8:00 UTC 开盘并已 LIVE，仍可铸造

## 观察 / 拒绝

- watch (0): 无
- reject (9): @otc_reserve（已上线运行的 Solana 策略/交易看板号，只发成交 tx 日志，且 bio 内含 pump.fun 已发 CA，无新盘预告）, @dannyengHQ（个人创始人账号，仅发表 fintech/agent 观点，无项目发售信息）, @NostraaProo（法语体育博彩推荐/引流号（TeamParieur、教程站引流），与加密打新无关）, @Yizhiyangfund（高推文量中文 KOL 喊单号，仅推荐已上涨代币，非项目官方发售）, @chasers24k（AI 模型评测/新闻搬运媒体号，非加密项目发售账号）, @tomieinlove（个人 KOL/写作者账号，谈 AI 与哲学，无任何项目发售信息）, @ArrakisFinance（2022 年至今的成熟 DeFi 做市协议，代币与产品均在线，非极早期项目）, @sabrinalove__（2015 年注册的个人娱乐账号，只转发 Vine 搞笑内容）, @opsec_ai（$OPSEC 已于 12-19 发币上线并公布 CA、LP 已烧，属「已发币上线」阶段，不再建新卡）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3243)：ufNext=1114, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
