# RESULT R3233

- 时间：2026-12-20 11:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 54（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 1 + 候选复核 22）
- GetXAPI: balance_total 126.241 -> 126.18 | spendUsdEst≈0.0520
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 614 -> 664 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=11 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2944307)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @xlayer（官号 0 推文、无简介无官网，仅被第三方 @coinop_tape(WatchLink) 提及，官号自己未发声，暂列观察）
- reject (20): @syntonate（个人艺术/数学科普号，发布自制声音视频，无任何加密项目、代币或打新线索。）, @mecalor0x（土耳其 NFT 玩家/KOL 个人号，内容为转发和点评他人项目，不是项目官号。）, @Invent_A_Story（NFT 藏家/艺术家个人号，内容是模糊预告他人的免费 mint，非项目官号。）, @csp88g（Zcash 钱包团队增长岗个人号，科普 NU8 升级，非项目官号也无打新。）, @0xBANDAL（Monad 社区 KOL 个人吹水号，仅转推加闲聊，无项目或打新线索。）, @wormandwalnut（个人 AI 艺术图片号，只发图片无项目、无代币、无任何加密线索。）, @VerticalxAI（AI 自主工程师初创公司官号，已融 1500 万种子轮，非加密/无代币。）, @peterdolan（VerticalxAI 创始人个人号，宣传 AI 创业与招聘，与加密打新无关。）, @authenticexit（AI 产品创始人个人号，发产品推广与闲聊，无代币或打新线索。）, @worglprotocol（WORGL 代币已在 Solana 上线运行（有余额、金库、持有人），属已发币项目。）, @worglprotocol（Solana 上 WORGL 代币与金库程序已在运行、x402 支付可用，属已发币上线，不收）, @VerticalxAI（AI 自主工程师公司（完成 $15m 种子轮，仅发布招聘），非加密打新项目）, @peterdolan（个人创始人号，内容为 @VerticalxAI 招聘与融资宣传，非项目官号发行）, @syntonate（数学/音乐科普与视频创作者个人号（bitECS 作者），与加密打新无关）, @mecalor0x（土耳其语个人 NFT 打新/撸毛 KOL，内容为自身 mint 记录与其他项目推荐）, @Invent_A_Story（NFT 艺术玩家个人号，发布「be early」式他人项目提示，非项目官号）, @csp88g（个人增长负责人号，内容为 @noir_wallet 与 Zcash NU8 资讯科普，非项目官号发行）, @0xBANDAL（Monad/Backpack 生态个人 KOL 号，仅社区闲聊与转发，非项目官号）, @wormandwalnut（AI 艺术图像个人号（MJ 生成），与加密项目发行无关）, @authenticexit（创始人个人号（uncensored.com / AI 相关），无代币发行或打新参与入口）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3234)：ufNext=664, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
