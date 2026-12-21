# RESULT R3277

- 时间：2026-12-21 09:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 53（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 123.042 -> 122.987 | spendUsdEst≈0.0510
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2814 -> 2864 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=4 nonNft=4 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=18)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=384, bytes=2911222)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (12): @0xDamah（发推的是内容 KOL，转发 @SovereignCats27、@octopiafun 等项目的 allowlist，并喊出合约地址（CA），账号并非项目官方推特。）, @charge_（这是个人创始人账号（@prestdotfi 银行卡与支付基础设施），没有代币发行或仍可参与的极早期打新动作。）, @L0GURT（账号只发个人化碎片内容和视频、图片，没有任何自有项目、官网或发行预告。）, @migo5468（这是个人 NFT 玩家账号，推文全部在吹 @Pixelateids（他人的项目），也没有自有发行。）, @DamianoNotes（这是 AI 内容创作者或 KOL，售卖 Higgsfield、GPT 的 UGC 教程与 playbook，与加密打新无关。）, @sightxyz（项目 $SIGHT 已发币上线（官方自述 Dex Paid at 15k、Token live），按规则已发币上线不收录。）, @austinellismohr（这是学术研究者个人账号，是生物神经元 NOR 门论文作者，不是加密项目官号。）, @GuillaumeAIinSF（这是个人创始人账号，宣传 AI 证明校验基础设施 Left to Solve 并申请 YC，没有代币发行或可参与的早期打新。）, @gmi_fun（账号定位是 Solana 卡牌抽卡游戏（gacha game），属于游戏类；官号没有任何推文，也没有发行或参与信号。）, @SolRanch（这是 Solana 上的 P2E 农场游戏，RANCH 代币与赛事、Gold Pass 均已上线运行，属游戏类且已发币上线。）, @cryptomedics01（个人 KOL/增长代理号，推文为互动玩笑与经验帖，无自有项目、无官方预告、无 mint 或发射台信息。）, @briandibriz（个人生活号，仅 1 条原创推文（斯瓦希里语玩笑视频），其余全为转推，无项目与任何 mint 预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3278)：ufNext=2864, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
