# RESULT R3345

- 时间：2026-12-22 20:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 118（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 3、Mentions 3 + 候选复核 64）
- GetXAPI: balance_total 117.39 -> 117.26 | spendUsdEst≈0.1160
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3097 -> 30 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=13 nonNft=12 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=358, bytes=2878852)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @OpenAlmondHQ（极早期官号但 0 条原创、仅 1 条转推，无官网与任何项目/发售信息，先观察不建卡）, @naviali386（个人空投 KOL 号，最新提及 GIWA Sepolia 上的 Numen 发射台测试网，仅第三方提及、非项目官号，列观察不建卡。）
- reject (30): @its_phobia（个人 KOL 号，推文仅推广 @fomo 社交交易返佣，非项目官方号）, @xfilesboy（个人 yapper 号，内容为日常吐槽与 @tryfomo 发帖，非项目官号）, @BritsAndProudUK（英国政治议题账号，与加密打新无关）, @twxapi（Twitter/X 数据 API 服务商，属基础设施且无代币/发售线索）, @fabletrun（AI 自托管模型 API 产品，属基础设施，无任何代币或预售线索）, @BhushitAgarwal（Circle 员工个人号，仅技术观点发言，非项目官方账号）, @SpaceSRM（太空遮阳伞研究机构的非营利账号，与加密打新无关）, @hotdogbebrave（个人生活叙事账号，内容为日常故事，非加密项目）, @fouadmatin（OpenAI 安全负责人个人号，发言为 AI 安全政策内容）, @perptools（DEXTools 官方永续 DEX，已有 $TOOLS 代币并已申请 CMC 收录，运营成熟，不是极早期项目。）, @Testnetly（这是测试网教程聚合平台，每日更新 DogeOS/Zama/0G 等已上线项目的交互指南，本身非极早期新项目。）, @coinlotto_xyz（已上线运营的抽奖发射台，已发行 $CLT 代币并接入多链，参与门槛是购买抽奖券，非极早期。）, @energy_0x（这是尼日利亚 AI 与创作类个人内容号，分享视频制作与流量互推，与加密打新无关。）, @xing8047（这是个人 KOL 号，推广烈日王城游戏返佣拉人头，不是项目官号。）, @stonksbots（TON 系老牌发射/交易台，已发行 $GRAM 并处理安全事件，属于成熟项目。）, @cryptomedics01（这是个人 KOL 或社区经理号，日常闲聊并接项目推广，不是项目官号。）, @EMPEROR158519（这是 TapeOut 社区个人成员号，非项目官号，没有新项目或开盘预告。）, @OluwaseyeAzeez（这是个人号，只发信仰问候与 gangdotfun 测试任务笔记，不是项目官号。）, @officer0706（个人号，仅发宗教问候与日常，无项目官网、无 mint 预告，不是项目官方推特。）, @domin42088（个人 KOL 评测号，内容是对 CoinAnk/Gang Agent 的功能体验分享，不是项目官号也无自身发行。）, @Oluwaseun_1222（个人 Web3 学习号，发 Gang Agent/CoinAnk 体验与鸡汤，无官方项目身份和参与入口。）, @Tobzy_xyz（个人号，只做 CoinAnk/Gang Agent 工具评测与生活推文，非项目官方、无打新动作。）, @jvstheman（个人号，两条原创均为日常寒暄，无项目定位和官网，不是官方推特。）, @rafat_xyz（个人号，仅转发推广他人口中的 $gIANT 与工具评测，非该代币官方账号。）, @hardexjoe_06（个人参与号，只是领取 @trychaosapp、@BinanceTeddies、@unhireable_ 白名单的参与者，非项目官方推特。）, @Thedhammy（个人号，内容为信仰问候与 CoinAnk/Gang Agent 体验，无官方项目身份。）, @dekicrypt（个人 KOL 号，做 giANT 社区推广与工具评测，非项目官方账号。）, @Jamy3319（个人新手号，发 Gang Agent/CoinAnk 教程向体验与日常，无项目方身份。）, @akinolabode44（个人号，仅发 CoinAnk 产品周任务与 Gang Agent 使用心得，无项目官号身份，也无任何 mint/预售/白名单预告。）, @codesteph707（个人号（学生护士/设计师），内容为 Gang Agent、binapay 推广任务与日常感想，非项目官号，无 mint/预售预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3346)：ufNext=30, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
