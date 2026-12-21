# RESULT R3283

- 时间：2026-12-21 12:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 107（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 2、Mentions 1 + 候选复核 60）
- GetXAPI: balance_total 122.536 -> 122.421 | spendUsdEst≈0.1050
- smartFollow: {"calls": 17, "newHits": 18, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3114 -> 47 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=24 nonNft=19 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=377, bytes=2904053)

## 新收录 (1 张)

- kin3tiqai｜Kin3tiq｜@kin3tiqai｜挖矿｜focus:false｜links.x=https://x.com/kin3tiqai｜官号极早期（12-09 新建）且仍可参与：矿工提交真实手部视频按验证条数结算代币，官网+公开 CA+当日付息，符合极早期可参与收录。

## 观察 / 拒绝

- watch (4): @bionic（官号 0 条原创推文、无官网，自己未发布任何预告或参与方式，本轮无法核实，仅列观察，不建卡。）, @tendonlabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自己发布「Announcing Tendon labs. Launching soon」预告视频，项目极早期、仍可围观参与，按新门槛（官号发预告即收、不因无钟点排除）收录。）, @GreyfinAI（极早期但有 0 条官号原创、仅 1 条转推，官号自己未发任何预告，无可核实信息，本轮只能列观察，不建卡。）, @bull_and_bean（邀请制社群/合作背书号，仅发布与 Robinhood Chain 等项目的合作与「邀请即将开放」「稍后揭晓」预告，未见自身 mint 或资产发行；按无钟点不排除的原则重新评估后列观察，不建卡。）
- reject (25): @xbd19z（个人号（bio 为 cofounder @serenitydao），推文为地址取证与图片，无项目官号或任何打新预告，不收。）, @ourbravestboy（CA 为 pump 后缀，代币已发币上线交易，属已上线 meme，新收录只认极早期可参与项目，故不收。）, @RobotAGI_（推文全为机器人科普与资源分享，无官网、无 CA、无 mint/预售预告，属内容号不收。）, @achira_ai（传统 AI 药物发现公司官号，推文为合作与招聘，无代币、无 mint 或白名单入口，不属打新范围。）, @SeanZCai（个人投资人账号（bio: Investing @a16z），内容为研究随笔与线下活动，非项目官号，不收。）, @softlightco（传统 AI 初创官号（融资+招聘），无代币、无 mint/白名单等可参与动作，不属打新范围。）, @tudum（账号创建于2015年，0 推文、无官网也无简介，属于空白老号，无任何极早期项目或官方预告信号。）, @AdamWeitsman（知名 NFT 收藏家与企业家个人号，内容为赠礼抽奖与收藏分享，非项目官方发行号，也无早期可参与入口。）, @OxSimpleFarmer（StonkBrokers 创始人个人号，主谈 $ANT 投资观点与代理叙事，其项目已发币上线并在 Robinhood Chain 运行，不属已注资前的极早期发行。）, @MrBlack4384（艺术家个人号（@theeyesbtc），原创推文仅 3 条且为情绪短句与作品展示，无任何 mint、预售或早期参与预告。）, @CminerB0x（撸毛/Alpha 召集类个人号，推文是替第三方项目（Chippies、Moolies 等）做任务分发，并非项目自身官方号，也无自身发行。）, @369GameStudios（链游工作室官号，BLIGHT 已于 11-17 上线并进入暂停与退款阶段，属已上线游戏项目，按门槛明确不收。）, @tinazhang445（中文 KOL 自媒体号，内容为互粉、日常与新号讨论，附带 #TapeOut #BEM 标签，非项目官方号也未自身发行。）, @CryptoLoser9（RWA 研究《观念经济学》个人号，推文为行业评论与情绪吐槽（含 Tape/电路话题评论），非官方项目号且无任何 mint 或早期参与机制。）, @ccshark64（个人 NFT 玩家/Builder 号（@nworldtech_ai 创始人），推文为 NFT 交易日常、@nullsxyz 等他人项目的 Vibes 与闲聊，无自身极早期发行。）, @hoopaverse（这是个人 NFT 玩家/KOL 号，只转评和安利他人项目，不是项目自己的官号，也没有可参与的极早期打新。）, @AcaiWars（这是个人 Web3 艺术家/收藏号，虽转发过 Meatmarkrh 免费 mint，但那不是它自己的项目，也不是官号。）, @ClutchMarkets（StonkBrokers 已是上线运营项目：$STONKBROKER 已发行并大量销毁，Robinhood Chain 上启动台和 Clock In 已 live，不属于极早期新盘。）, @cryptomedics01（这是 Web3 增长/社区经理类 KOL 号，发的是招聘、行情吐槽和新人建议，没有自己项目的极早期发行。）, @naimulislam（这是 TapeOut 的社区大使/个人 KOL 号，只发 TapeOut 宣传和黑客松拉票，不是项目自己的官号。）, @briandibriz（这是肯尼亚个人号，几乎全为转推，仅一条斯瓦希里语日常视频，没有任何项目官方或打新线索。）, @xing8047（这是个人 Tape 游戏推广/拉人头号，内容是充值返利与招募战队，不是项目官号，也不是合规早期发行。）, @EMPEROR158519（这是 TapeOut 生态个人 KOL/社区成员号，重复发 Builder Camp 宣传与情感内容，不是项目官号。）, @itl_fdn（InterLink Foundation 是已运营公链/代币项目：$ITLG 主网已在运行，还发布后量子路线图与私测数据，不是极早期新盘。）, @xlayer（该账号为 0 推文、0 关系的空号，仅有外部 WatchLink 关联，无任何官号活动或可参与项目证据，无法按极早期官号收录。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3284)：ufNext=47, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
