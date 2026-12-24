# RESULT R3452

- 时间：2026-12-25 04:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 158（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.92 -> 114.92 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2213 -> 2263 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=424, bytes=2989361)

## 新收录 (4 张)

- inkgentic｜INK Agentic｜@inkgentic｜打新｜focus:false｜links.x=https://x.com/inkgentic｜该账号 12-24 新建，只有 55 个粉丝，被 Discord alpha-1 捕获，有独立官网，Ink 主网产品已上线且代码开源；它仍处于极早期，尚未发币，可参与，因此按新收录门槛收录。
- thebasement-fun｜TheBasement｜@thebasement_fun｜台子/Meme｜focus:false｜links.x=https://x.com/thebasement_fun｜项目官方账号 12-24 新建，只有 12 个粉丝；有独立官网和清晰定位，已被 Discord alpha-1 捕获；尚未发币、尚未启动，仍可参与，按新收录门槛收录。
- cheddapad｜$Chedda | Cheddapad｜@Cheddapad｜台子/Meme｜focus:false｜links.x=https://x.com/Cheddapad｜BNB Chain 上社区优先的混合预售发射台（CheddaPad）官号处于早期，正进行 $CHEDDA 多期空投/抽奖引流并公开征集 BSC 钱包，仍可参与，应当收录为台子/Meme。
- arcliquidity｜Arc｜@arcliquidity_｜打新｜focus:false｜links.x=https://x.com/arcliquidity_｜账号首日上线 Ink 流动性区间管理 Arc 并公布代币CA，官号自营、极早期仍在参与窗口。

## 观察 / 拒绝

- watch (1): @SUPERQURVE（账号 12-24 新建但信息几乎为空（4 个粉丝、0 推文、无官网无简介），被 Discord alpha-1 捕获但不足以判断项目性质，暂列观察，等待官网或首批预告。）
- reject (29): @deepenfi（已正式发币上线：$DEEPEN 已交易 46 小时、成交 $100 万、758 个持币地址，已经错过极早期参与窗口，按规则可以拒收。）, @glu_sol（这是个人 LP 日志或 KOL 账号（Meteora DLMM 盈亏记录、自创歌曲），并非项目官方账号，也不涉及打新。）, @Kurtaku21（这是老牌个人艺术家账号（2017 年创建，有 5084 条推文），自述 OpenSea 的 mint 结构已结束且混乱，不涉及新打新。）, @Everything_Alt（这是 YouTube KOL/内容创作者账号（20k 订阅，经营 altcoinchasershq），推文均为叙事分享，并非项目官方账号。）, @a_barman_（这是个人创始人账号（AskSurplus 联合创始人），产品是 AI 推理算力市场，属于 Web2/AI 基础设施，没有加密打新要素。）, @tomsheffie（这是 Looply 联合创始人兼 CTO 的个人账号，内容为 Web2 AI 冷邮件 SaaS，不涉及加密打新。）, @favejohn_（这是个人生活账号，推文为日常感悟和节日玩笑，仅带 Telegram 链接，没有任何项目或打新信息。）, @amiasmg（QED 风投合伙人个人号，属于个人/KOL 号，无任何打新或代币发行行为，因此不收。）, @MynerBtcMine（代币已在 Solana/Raydium 上线流通，属于已发币项目；文案为重复的募资式营销，且自述“private+流动性极低”，风险极高，不收。）, @QEDInvestors（老牌 fintech 风投机构官号，与加密打新无关，不属于发射台或可参与发行，因此不收。）, @zodl_app（成熟 Zcash 移动钱包产品号，仅发版本更新与协议迁移说明，属于已上线老项目/基础设施，不收。）, @Bakxys（LayerZero Labs 高管个人号，属于个人账号，只有转推和观点，不收。）, @LayerZero_Labs（LayerZero Labs 机构官号，ZRO 早已上线，属于老项目/已发币主体；只有 2 条推文提及增持，无新发行，不收。）, @NexaMoney（Nexa 是 2021 年起的 PoW L1 矿币，推文为月度开发进度与社区信，属于老项目/挖矿链，不收。）, @blakecduncan（Alchemy 工程师个人号，内容为智能账户/以太坊升级与 AI 讨论，属于个人账号和基础设施内容，不收。）, @kaepora（应用密码学研究者/审计师个人号，内容为学术与安全评论，属于个人账号而非发行主体，不收。）, @LoopScale（已上线成熟的 Solana/Base 借贷协议，有稳定产品和 TVL，不属于极早期、仍可参与的新项目。）, @HalseyHuth（个人 KOL/开发者账号，并非项目官方账号，没有发行或可参与的信号。）, @commonwarexyz（开源密码学/共识工程库，属于基础设施，没有代币发行或参与入口。）, @PayBox（已上线 iOS/Android/Desktop/Web 的 AI Agent 钱包产品，4.5万粉丝，非极早期，属于基础设施而非打新。）, @kleffew94（个人账号（x402 合著者），分享观点与资料，并非项目官方账号，也没有发行信号。）, @caleb_banister（LayerZero 联创个人号，不属于可参与发行的项目官方账号。）, @Dialectic_Group（加密投资机构账号，做 DeFi Bench 活动，属于投资机构内容，不属于项目官方发行账号。）, @arilitan（个人账号，为前 LayerZero COO，近期没有发布任何项目发行信号。）, @hryhorii77（个人开发者账号，afterbook 是 Base 上代币化股票 LP/借贷产品，并非极早期打新发行。）, @PairSync（配对交易统计数据的 MCP+REST 工具，属于数据、基础设施类，没有代币发行或参与入口。）, @omniriskio（官号只发行情心理类和风险科普帖，无代币、无mint或预售预告，属分析工具非打新。）, @TahTen（个人粉丝/KOL 号，只聊他人代币与喊单吐槽，非项目官方推特。）, @ryanzarick（LayerZero Labs CTO 个人号，谈 Zero/ATLAS 路线图，个人号非项目官号且ATLAS已上线。）
- 404/失效 (2): @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3453)：ufNext=2263, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
