# RESULT R3236

- 时间：2026-12-20 13:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 42（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.06 -> 126.015 | spendUsdEst≈0.0400
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 764 -> 814 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2937099)

## 新收录 (1 张)

- etherminiai｜ETHER AI｜@EtherMiniAI｜打新｜focus:false｜links.x=https://x.com/EtherMiniAI｜极早期官号（tw=4、fwing=2）有独立官网并发布预告视频与更新公告，符合纯视频预热必收条件

## 观察 / 拒绝

- watch (0): 无
- reject (9): @sabrina_love___（项目方代币 $SABRINA 已在 Solana 发币并上 Dexscreener 有行情，已过极早期可参与窗口）, @opsec_ai（$OPSEC 代币已发币且 LP 已销毁、合约已验证，属已上线项目）, @Invent_A_Story（个人 NFT 收藏/艺术家账号，仅转述他人项目 alpha，非项目官方推特）, @NostraaProo（法语体育博彩推荐/返利账号，与加密打新无关）, @wormandwalnut（Midjourney 艺术创作个人号，无项目发行或打新信息）, @VerticalxAI（AI 创业公司（已获 $15m 种子）招聘官号，无代币或发行）, @peterdolan（Vertical 创始人个人号，非项目官方独立频道的发行类账号）, @authenticexit（创始人个人号，近期无新项目发行，内容为旧项目闲聊）, @adammcdan（IBM 员工个人号，讨论 IBM Bob 产品，非加密或打新项目）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3237)：ufNext=814, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
