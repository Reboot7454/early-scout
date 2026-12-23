# RESULT R3369

- 时间：2026-12-23 08:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.304 -> 116.3 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1180 -> 1230 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=360, bytes=2883216)

## 新收录 (1 张)

- cadacasoxlayer｜Cada Caso｜@CadaCasoxLayer｜Tape/电路｜focus:false｜links.x=https://x.com/CadaCasoxLayer｜项目官号极早期（2026-11-18 创建、fol=4、tw=34），自述 21 条尼日利亚法律规则已编成 TapeOut 逻辑电路部署到 X Layer 主网，可免费提问、逐情形自行核验，用户仍可参与。

## 观察 / 拒绝

- watch (3): @zkgraph（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号仅4条推文、745粉，属于极早期；自称Starknet/Solana抗量子发射协议，12-23首发公告并放出代币地址，仍处早期，可参与。）, @TruePrintSeal（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 账号为2026-12-01新建、48粉/fwing 4的极早期官号；自述为链上情报平台，官号明确称2027年1月开放、founders名额可DM报名，仍可参与。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官方号（tw=39、fwing=5，2026-12-08 创建），自述 Starknet 免许可 NFT 发射台已上主网且 Genesis 3333 张仍可 mint，符合极早期官号+仍可参与。）
- reject (30): @moonxfi（$MNX 已于 12-23 在 bankrbot 上线并已交易，属已发币项目，非极早期可参与。）, @rushb_game（浏览器游戏项目，按规则游戏类不收。）, @DRPC777（个人 KOL/医生号，非项目官号，且无打新预告。）, @neham_jain（个人工程师号，讨论 AI 工具，非项目官号。）, @quackle_io（AI 助手互联基础设施产品，按规则基础设施不收。）, @antonzoi（个人创始人号，主要推广 quackle，非项目官号。）, @null403protocol（Solana 上 AI agent 后量子授权基础设施，已发 pump 代币，属基础设施且已发币。）, @0xAlee_9（个人艺术家号，推广自建 memecoin $LEO，非项目官号且已发币。）, @SoliXBT（个人 KOL 号，推广第三方项目，非项目官号。）, @briancheong（个人号，讨论 AI agent 协议 AEP，非项目官号且无发行预告。）, @perptools（已上线成熟的永续合约DEX（DEXTools官方产品），Season2交易挖矿已运行，现货市场也在运营，不属于极早期新开盘。）, @100（内容以营销/可读性哲学、AI观点为主，无代币、mint或预售预告，也没有可参与的早期名额。）, @marrnueldev（个人开发者账号（SuperteamNG成员，偶尔演示自己在X Layer上的TapeOut电路），并非项目官号。）, @rugshield_app（这是代币安全检测机器人，发布反诈科普内容、定时播报代币风险；站点和bot长期运营，没有新币或开盘参与窗口。）, @Testnetly（这是测试网指南聚合与媒体账号，每天介绍他人的测试网任务；它自身没有代币、挖矿或打新，也没有早期参与窗口。）, @WAPO_Dogekiller（$WAPO已于2026-07-26在PancakeSwap上线，LP全烧、合约弃权，属已发币上线盘，并非极早期项目。）, @SoloFuryPool（这是一个多币种solo矿池，自2026-03稳定运营，处于第4名，并支持8币合并挖矿；属于已运行的服务，没有新币或活动的参与窗口。）, @Peplord（这是PulseChain/HEX社区KOL的个人分析账号，发布行情与生态八卦，并非项目官方，也没有打新或发行动作。）, @SaimunSiam03（这是个人建设者/KOL 号（TapeOut 生态），并非项目官方账号，且内容以道歉帖、社区互动为主，因此不收录。）, @CrusherHODL（这是 PulseChain 社区个人分析师号，内容为喊单和转推，并非项目官方账号。）, @QRLedger（这是 2017 年创立的量子抗性公链，主网已运行多年，属于老项目，因此不收录。）, @bittensor（这是成熟 AI 公链项目账号，且时间线全为转推，没有官号发布的预告，因此不收录。）, @PQabelian（这是 2022 年成立的量子抗性隐私公链，已上线运行，属于老项目，因此不收录。）, @QANplatform（这是 2019 年的量子抗性 Layer1，主网代码已进入安全审计阶段，属于老项目，因此不收录。）, @cellframenet（这是 2018 年的老项目，当前内容仅为节点 5.8 稳定版更新，不属于早期打新。）, @quranium_org（这是 2024 年成立、已发币并上线运行的量子安全 L1，并非仍可参与的极早期项目，因此不收录。）, @dr_pegger（这是 PulseChain 宏观分析师个人号，内容以观点和转推为主，并非项目官方账号。）, @VexicanHexican（这是 HEX/PulseChain 社区个人号，内容为喊单和持币观点，并非项目官方账号。）, @DeFiTriggs（个人 PulseChain 行情喊单/KOL 号，没有新项目或发行线索，不属于官方项目号。）, @yourfriendSOMMI（4.2 万关注的加密新闻/行情播报 KOL，非项目官方号，无早期发行机会。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3370)：ufNext=1230, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
