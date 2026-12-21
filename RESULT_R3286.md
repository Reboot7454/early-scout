# RESULT R3286

- 时间：2026-12-21 14:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 48（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 122.196 -> 122.145 | spendUsdEst≈0.0460
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 147 -> 197 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=4 nonNft=4 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=12 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2905894)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @LatentPhysics（极早期官号(tw=6,fwing=1)有独立官网但仅一条「Hello World」，无代币/预售/参与入口证据，列观察待重判。）, @PeKeLabs（机器人触觉硬件公司，12-15 出 stealth 并发产品 waitlist(非代币)，无发币迹象，列观察。）
- reject (12): @afterpartyworld（AI 共建游戏且 $PARTY 已发币上线，属游戏+已上线代币，不符新收录门槛。）, @ProprXYZ（已运营的 Perp/预测市场自营交易平台(营收 $7.5M+)，老项目无新发行。）, @Moss_Eco（Bloomberg 专栏作者个人媒体号，非项目方，无加密发行。）, @sbs0x（个人 KOL 号，只讨论 $wld/$ant 等已上线代币，非项目官号。）, @ogbonHQ（Agentic 安全基础设施公司，发布产品对比与 demo 视频，无代币/预售，属基础设施不收。）, @kiranparekh_（Hof Capital 投资人个人号，以转推为主，无项目发行内容。）, @incalmo_ai（自主网络安全研究团队，发布 ARTEX/PathoGen 研究，无代币或预售，属基础设施/研究号。）, @achira_ai（药物发现分子模拟 AI 公司，仅 NVIDIA 合作与招聘，无代币/预售。）, @cryptomedics01（Web3 增长/社区 KOL 个人号，TierC GO盘线索，无自有项目发行。）, @briandibriz（肯尼亚个人生活号(TierC GO盘线索)，与加密打新无关。）, @cryptomedics01（个人KOL/接单号，只发Web3求职心得与$BLACK行情吐槽，非项目官方号，无任何自营mint或预售预告。）, @briandibriz（肯尼亚个人生活号，原创仅1条斯瓦希里语视频，转推20条，无项目官网、代币或任何打新预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3287)：ufNext=197, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
