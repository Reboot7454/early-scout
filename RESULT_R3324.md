# RESULT R3324

- 时间：2026-12-22 09:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 58（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 1、Mentions 1 + 候选复核 28）
- GetXAPI: balance_total 119.601 -> 119.541 | spendUsdEst≈0.0560
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2047 -> 2097 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=5 nonNft=5 | keywordSentToDs=4 | nonKwSentToDs=10 (probed=19)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=355, bytes=2879550)

## 新收录 (1 张)

- vibecoinonanon｜Vibing Cat Coin (Vibecoin)｜@VibeCoinOnAnon｜台子/Meme｜focus:false｜links.x=https://x.com/VibeCoinOnAnon｜DogeOS、DogeEVM 生态的早期 Meme 项目，有独立官网和社群；官号持续预热，并称项目已在 launchpad 待发，符合「官号 + 极早期仍可参与」两条标准。

## 观察 / 拒绝

- watch (1): @orbie_robot（开源家用机器人硬件项目官号，虽极早期且有官网/视频，但目前没有代币发行、mint 或可参与的预售线索，先在观察名单重判。）
- reject (12): @sudheenair（Tiny_Fish 联合创始人的个人号，发的是 AI/商业观点和公司新闻，无任何新项目发行或可参与的早期机会。）, @girlnamednisa（17 粉的个人生活号，推文全是派对演出活动，与加密项目无关。）, @CaptainChiotte（自 2019 年存在的 degen 个人号，近期 0 条原创只有转推，无项目官号特征。）, @r_a_b_z（像素/生成艺术家个人号，Pixelateids 已售完 1/1，属于老项目二级交易而非可参与的极早期打新。）, @poweruserlg（多伦多 AI 安全/e-acc 个人号，内容为 Claude 宪法与机制可解释性讨论，非项目官号。）, @hyperagentapp（Hyperagent 是 AI 员工 SaaS 公司官号，内容为客户案例视频，无任何代币、mint 或加密打新入口。）, @solac3（个人号，前 nftperp 成员、现加入 orbio 做 AI 基础设施，属个人动态而非新项目官号。）, @donovanchoy（加密评论员个人号（@sanctumso、前 Blockworks），内容是行业观点与产品体验，非项目官号。）, @hesxbett（新建的在线赌场号（1 粉、2 推），内容为免费转盘优惠码，属博彩推广而非加密打新项目。）, @influencebyYe（这是个人账号，并非项目官号；它以个人身份用推荐链接推广 GIWA 上多个项目的免费 mint 和测试网任务，属于 KOL 推广号，不建立新卡。）, @superstakefun（该平台已经正式上线运营：Doge Mode 是真实资金游戏，每周结算 40% 分成；它并非极早期、仍可参与的未开盘项目，而且博彩属性风险高。）, @xlayer（账号关注数极低，没有简介，时间线 0 条推文，没有任何项目预告或可核实信息，因此无法确认它属于早期打新项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3325)：ufNext=2097, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
