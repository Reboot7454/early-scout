# RESULT R3397

- 时间：2026-12-23 22:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.878 -> 115.877 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2580 -> 2630 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=68 nonNft=65 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=377, bytes=2910482)

## 新收录 (2 张)

- ink20protocol｜INK-20 (INKS)｜@ink20protocol｜挖矿｜focus:false｜links.x=https://x.com/ink20protocol｜Ink 链上极早期 proof-of-compression 挖矿官号，Epoch II 免费挖矿进行中仍可参与
- octaviaonink｜Octavia｜@OctaviaOnInk｜打新｜focus:false｜links.x=https://x.com/OctaviaOnInk｜Ink 生态极早期官号，明言 Coming soon 且「No token yet」，仍可参与，属典型早期预告照收。

## 观察 / 拒绝

- watch (4): @thesis_markets（官网 thesis.win 已上线但官号 0 推文、无官号预告，按规则先列观察。）, @UseEachXyz（无 bio、无官网、0 推文，无任何信息可判断，暂列观察。）, @layer2ethio（极早期跨链/L2 项目官号且已有主网实跑演示，但无代币、mint 或任何参与入口，暂列观察。）, @Primamarkets（官号 0 推文、仅 bio 写 Solana 信息市场，官方未发任何预告，只列观察不建卡。）
- reject (28): @Jo2000wow（个人 KOL 号，仅聊 Nado/Ink 生态感受，非项目官号且无可参与打新/挖矿入口）, @VickyQi17（Kraken/Ink 亚太 BD 个人号，内容为 KOL 招募与生态活动，非独立项目官号）, @0xMartinGbz（Ink 生态个人开发者/KOL，仅发观点与转推，无新项目或可参与入口）, @MrCampbell（Ink 基金会 CMO 个人号，内容为公司职务发声，非独立项目官号）, @0xsubugatai（Payward/Kraken 个人高管号，推文为产品进展与观点，无独立打新机会）, @MisturWolf（Payward 链上负责人个人号，以长文观点为主，无独立项目与参与入口）, @WhaleFinance（24/7 财经快讯聚合媒体号，无自有项目、无参与入口，属资讯类）, @smallxzx（个人 meme 交易员号，晒单与观点，无自有项目或可参与入口）, @clazoplug（个人 meme 交易员账号，晒 PNL 与市场观点，无自身项目）, @jiafeimao20238（个人号，仅转发/参与他人 BIBI-20 铭文 mint 验证，非项目官号）, @Auto_Router（AI 模型路由工具，属基础设施，非打新/发射台项目）, @boidsemerge（AI 多智能体研究/论文账号，非加密打新项目）, @Testnetly（测试网聚合导航/教程媒体号，非项目官号）, @ZKGraph（已上线发币（STRK/SOL 跨链、代币锁仓），属已发币老项目）, @coinage_media（Web3 媒体号，已发 $COINAGE，非打新项目）, @Alpaca_Swap（BNB Chain 上已上线 DEX 并已发 ALPACA 代币，非极早期）, @Peplord（PulseChain 行情/数据分析 KOL 号，非项目官号）, @CrusherHODL（PulseChain 个人分析/KOL 号，非项目官号）, @heypcbai（AI 硬件/PCB 设计工具，属基础设施，非加密打新项目）, @dr_pegger（PulseChain 生态个人分析师号，6114 条推文，非项目官号也无任何 mint/预售预告。）, @OndoPerps（Ondo 官方永续合约平台，产品已完整上线并持续上新标的，非极早期打新。）, @VexicanHexican（PulseChain/HEX 社区个人 KOL，内容为社区情绪与 #FreeRH，无项目官方预告。）, @ProprXYZ（已运营多轮的 perps/预测市场 prop firm，披露 750 万美元收入、500 万美元已发放，非极早期。）, @DeFiTriggs（PulseChain 社区个人炒币号，21 条中 18 条为转推，无项目预告。）, @Pizzaovens（$PIZZA 已于 12-23 在 Base 经 clanker/fomo 上线并公开交易，属已发币项目。）, @yourfriendSOMMI（12.8 万推文的大号个人 KOL，内容为宏观与行情情绪，非项目官号。）, @starkfiapp（Starknet DeFi 终端/AI Agent 工具，已上线运行多版并自述无审计，属已上线工具类，无代币或打新预告。）, @SlotePQ（bio 已挂 pump.fun 代币地址，属已发币上线；账号仅 1 天、匿名高吹，按已发币不收。）
- 404/失效 (2): @TryMandates, @DarwinLabsX
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3398)：ufNext=2630, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
