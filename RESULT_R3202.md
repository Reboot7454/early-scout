# RESULT R3202

- 时间：2026-12-19 20:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 128.533 -> 128.487 | spendUsdEst≈0.0420
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2181 -> 2231 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=423, bytes=2949368)

## 新收录 (1 张)

- scrapcage｜ScrapCage｜@ScrapCage｜打新｜focus:false｜links.x=https://x.com/ScrapCage｜在 #alpha-1 频道捕获的极早期官号：有独立官网 scrapcage.com，定位为 @inkonchain 生态新应用，fwing=0 且仅 1 条原创图文，属于典型极早期预热官号，按新收录门槛予以收录。

## 观察 / 拒绝

- watch (0): 无
- reject (9): @saprmarks（Anthropic 安全研究员的个人号，内容为 AI 安全政策与论文讨论，与加密打新无关。）, @EminAhmadov14（土耳其语 NFT 教程型 KOL，内容是转述他人 mint（Wildrift、Colony、Ammora 等），不是项目官号。）, @Prius633372（NFT 合作经理型 KOL（简介为 Collab manager 和 creator），发帖多为蹭热度并推荐他人项目。）, @0xKnownxd（NFT 交易者兼内容写手的个人号，发的是对其他项目（strays、batzdu、PrePunks）的评论，并非项目官方账号。）, @mysterymeat（这是 0x4Mica 团队成员的个人号，项目本身是 x402 按次付费 RPC 基础设施，且仅 closed beta 注册，属于基础设施且非项目官号。）, @skynetinusol（Solana meme 币 $SKYNETINU 已发币上线，简介直接贴出合约地址并喊单，属于已上线 meme，不收。）, @p0kadevil86（个人喊单号，反复贴 pump.fun 已上线 Solana 代币 gmgn 链接，属于已上线代币推广，无新发行线索。）, @0xsipu（自称「early meme and tek play」的个人 KOL 分享号，内容是点评 OrreryNode、Consensus Machine、$deFLOP 等他人项目，非项目官号。）, @Memestonk_SF（2024 年 4 月创建的老账号，只发 meme 图文和视频，官网为 netlify 页面，无任何 mint、代币或预售预告信号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3203)：ufNext=2231, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
