# RESULT R3389

- 时间：2026-12-23 18:13 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.997 -> 115.994 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2180 -> 2230 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=363, bytes=2887452)

## 新收录 (1 张)

- openinkmap｜inkmap｜@openinkmap｜打新｜focus:false｜links.x=https://x.com/openinkmap｜Ink链极早期官方账号，首条推文宣布12月25日22:00 UTC开mint，仍可参与。

## 观察 / 拒绝

- watch (4): @Qavvixyz（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Solana后量子发射台，官号极早期且刚推出Launchpad，仍可参与。）, @MintCraftSol（已在运营的Solana AI发射台（可刷卡发币、Rug Check已上线），非未开盘的极早期项目。）, @openhagenai（极早期低粉账号（36粉、11推），但内容仅为AI论文解读，无任何发行或参与线索。）, @HI_0001_（新号（2026-12-16创建）但简介已挂Base代币合约，代币已上线，内容以研究长文为主，非打新窗口。）
- reject (29): @Taoniovo（个人账号，仅零散提及Elysium Machine白名单，并非项目官号。）, @0xGramps_eth（个人NFT玩家/社区经理账号，内容为gm与mint日常，不是项目官号。）, @pixonme_（个人KOL/合作经理账号，内容为Web3八卦与NFT合作，不是项目官号。）, @AzzleAI（AI agent结算项目代币已上线并大涨，属已发币项目，不在打新窗口。）, @dupsyofficial（NFT每日mint聚合/CM账号，不是单一项目官号，无自身打新预告。）, @Fxmoontrading（外汇/黄金交易信号账号，与加密打新无关。）, @Machiz（Lightspeed CMO个人账号，讨论品牌网站与投资观点，非加密项目官号。）, @PlayAstrocade（AI游戏创作平台，产品已上线且属游戏类，按规则排除。）, @feesablehq（Solana 发射台虽极新，但 $FEES 已发币上线并有自动回购销毁，已过极早期打新窗口。）, @Auto_Router（AI 模型路由基础设施工具，无代币或打新线索，属基础设施排除项。）, @Uni_Hexa（Bitcoin 资产流动性市场已上线运行多版本，属成熟 DEX 非极早期打新。）, @repponet（Reppo 产品与代币均已上线且有回购销毁，属已发币老项目。）, @ZKGraph（zkGraph 已在 Solana/Starknet 上线并锁定代币供应，属已上线发币台子。）, @halmoslabs（AI 自主科研执行基础设施，非加密打新项目。）, @HypedLaunches（Hyperliquid NFT 行情与数据聚合号，非早期打新项目。）, @heypcbai（AI PCB 设计工具，属硬件设计基础设施，非加密打新。）, @mamo（Mamo 为已上线的个人理财与代币化股票应用，非极早期打新。）, @Testnetly（测试网任务指南聚合号，属媒体/工具号，非项目官方打新。）, @blankbio_（生物科技公司（RNA基础模型，YC S25、720万美元种子轮），非加密项目，无代币或发行预告。）, @OndoPerps（Ondo旗下已上线的股票、ETF永续合约产品，属成熟项目衍生业务，无打新。）, @ProprXYZ（已运营的链上prop firm（宣称收入超750万美元），Polymarket业务仅排队候补，非极早期打新。）, @ethy_agent（AI交易终端已上线V3并有数千用户，属成熟付费产品，非极早期打新。）, @0xhyperbet（已上线的在线老虎机博彩平台，靠赠金抽奖拉新，非加密打新。）, @Peplord（PulseChain/HEX行情与故事型KOL账号，非项目官方打新。）, @xmaquina（2024年创建的成熟机器人投资DAO（5.7万粉），RCM为合规证券化产品，非极早期打新。）, @CrusherHODL（PulseChain 个人链上分析师(KOL)号，非项目官号，无任何 mint/预售或早期参与机会）, @KrwqCash（韩元稳定币 KRWQ 已上线运行并获韩媒报道，属已发币成体量项目，仅 GIWA 测试网集成，非极早期可参与打新）, @QRLedger（The Quantum Resistant Ledger 为 2017 年已上线主网的抗量子老链，无任何新 mint/预售，按老项目排除）, @hydra_ai_base（$HYDRA 已在 Base 发币并在 FOMO 交易、官号已给出合约与行情讨论，属已发币上线项目，无 mint/预售可参与）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3390)：ufNext=2230, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
