# RESULT R3322

- 时间：2026-12-22 08:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 64（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 3、Mentions 1 + 候选复核 28）
- GetXAPI: balance_total 119.738 -> 119.676 | spendUsdEst≈0.0620
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1947 -> 1997 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=6 nonNft=4 | keywordSentToDs=4 | nonKwSentToDs=10 (probed=17)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=355, bytes=2878985)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @xlayer（该账号零发推、零关注，bio 为空；仅被第三方 TapeLaunch 链接提及，官号自己未发任何公告，因此只能列入 watch。）
- reject (13): @solac3（该账号是个人号，目前已转向 @orbiodotso 的 AI 推理基础设施，没有代币、mint 或预售等打新线索。）, @girlnamednisa（关注者仅 17 人的个人生活号，内容都是演唱会日常，没有项目或预告信息。）, @CaptainChiotte（该账号 2019 年注册，时间线 0 条原创、全是转推，没有项目主体，也没有发行预告。）, @r_a_b_z（这是生成艺术作者的个人号，NFT 系列已经铸造并在二级市场流通，不属于仍可参与的极早期发行。）, @eliasmufa（Collide Capital 投资人是个人号，发布的是 AI 行业的个人评论和招聘，没有代币发行预告。）, @Vechki（Web3 和 AI 内容类 KOL 号，转述 Telegram、X、GPT 等消息，没有自有项目的发行预告。）, @BlackRockBase_（该账号借 BlackRock 名义推广 Base 代币，且 0xcb76... 已可交易，属于已发币的 meme 盘，不算极早期未开盘项目。）, @orbie_robot（开源家用机器人硬件项目官号，内容聚焦硬件、传感器与 peaq 数据网络，不属于加密打新或发射台类。）, @poweruserlg（这是 AI 安全研究者的个人账号，推文多为 Claude 截图的个人观点，没有项目与发行预告。）, @hyperagentapp（旧金山 AI Agent 公司官号，发布的是客户案例营销视频，没有代币、空投或预售预告。）, @firstholder_eth（该账号是免费 mint 打卡并募捐 gas 的自动化账号，不是项目方，既没有自建 mint，也没有预售，所以不符合极早期官号收录条件。）, @perptools（该项目已于 2024 年上线，是 DEXTools 的官方永续合约 DEX；$TOOLS 已发行，并正在申请上线 CMC，属于已发币上线的老项目。）, @greene_j（该账号是个人账号，所属项目 Otis 属于 AI Agent 评测基础设施，与加密打新或代币发行无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3323)：ufNext=1997, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
