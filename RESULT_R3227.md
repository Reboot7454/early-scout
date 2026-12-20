# RESULT R3227

- 时间：2026-12-20 08:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.711 -> 126.667 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 314 -> 364 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2947134)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @ar15ink（Ink Chain 上疑似 dev 个人号，带 work.boi.market 外链；官号只有「basically free」等模糊短句，没有明确 mint 或预售公告。）
- reject (9): @adammcdan（IBM 产品市场人员个人号，只谈 IBM Bob，没有项目代币或打新预告。）, @mecalor0x（土耳其 NFT KOL 或交易员个人号，只点评和转发别人的 mint，自己不是项目方。）, @Invent_A_Story（NFT 收藏家或艺术家个人号，内容是观察并点评早期项目，不是项目官号。）, @0x_socratic（noir_wallet 隐私钱包基础设施项目号，属于钱包或 SDK 基础设施，没有代币发行或打新预告。）, @csp88g（noir_wallet 增长负责人个人号，内容为项目科普或推广，属于个人号。）, @0xBANDAL（Monad 生态 KOL 个人号，9 万多条推文基本都是喊单或玩梗，没有项目发行。）, @wormandwalnut（发布 AI 生成艺术图片的个人艺术号，没有项目、代币或 mint 预告。）, @VerticalxAI（AI 初创公司官方招聘号，做硬件自主工程师，不是加密打新项目。）, @peterdolan（VerticalxAI 联合创始人个人号，内容为融资和招聘宣发，不是项目打新官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3228)：ufNext=364, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
