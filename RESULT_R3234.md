# RESULT R3234

- 时间：2026-12-20 12:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.17 -> 126.126 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 664 -> 714 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2945259)

## 新收录 (3 张)

- goldenaginu｜Artificial Golden Inu (AGI)｜@GoldenAGInu｜台子/Meme｜focus:false｜links.x=https://x.com/GoldenAGInu｜极早期官号(仅4推、151粉)围绕 Anthropic 叙事发布 $AGI 并已给合约，仍处最早期可参与，按新门槛收录
- smartestcapp｜Smartest Country｜@SmartestCApp｜打新｜focus:false｜links.x=https://x.com/SmartestCApp｜官号明确预告「Soon…」「Biggest update coming soon」并谈及代币分配与地址，项目极早期仍可免费参与
- chikun-ltc｜Chikun (CTO)｜@Chikun_LTC｜台子/Meme｜focus:false｜links.x=https://x.com/Chikun_LTC｜Litecoin 老 meme 的社区接管(CTO)新币，官号仅3推并公开合约，极早期仍可参与

## 观察 / 拒绝

- watch (0): 无
- reject (7): @tomieinlove（个人 AI/科幻 评论号，1.2万推，无项目、代币或打新动作）, @Invent_A_Story（NFT 艺术家个人号，只点评他人早期 mint，不是项目方官号）, @NostraaProo（法语体育博彩下注提示/返佣备用通知号，非加密打新项目）, @0xBANDAL（个人 KOL 号，9.3 万推，Monad/Backpack 日常水帖，无新项目或打新）, @wormandwalnut（AI 绘画个人艺术号，连发图片无代币、mint 或项目预告）, @VerticalxAI（AI 硬件工程师初创公司，已获 Founders Fund 1500 万美元种子，仅招聘，无代币属基础设施）, @peterdolan（Vertical 创始人个人号，仅宣传自家融资与招聘，非项目官号）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3235)：ufNext=714, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
