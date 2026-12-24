# RESULT R3440

- 时间：2026-12-24 21:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.155 -> 115.154 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1613 -> 1663 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=60 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2974355)

## 新收录 (4 张)

- jiggieshq｜Jiggies｜@jiggieshq｜打新｜focus:false｜links.x=https://x.com/jiggieshq｜12-24新建官号仅1条推文，官方发布碎片化NFT交易定位，极早期未发币仍可参与
- ximflow-ai｜XimFlow｜@ximflow_ai｜打新｜focus:false｜links.x=https://x.com/ximflow_ai｜BNB Chain 极早期LP mint平台，$XMF 今日公平首发且LP挖矿已开放，仍可参与
- ponflashapi｜Ponflash｜@PonflashAPI｜打新｜focus:false｜links.x=https://x.com/PonflashAPI｜12-24 新建官号，Robinhood Chain 上闪套利终端仍在开发，$PONFLASH 首日部署，极早期可参与
- odinfamily｜Odin.family｜@OdinFamily｜台子/Meme｜focus:false｜links.x=https://x.com/OdinFamily｜极早期 BNB 发射台官号，仅4条推文，$ODIN 正在 bonding（11%），仍可参与。

## 观察 / 拒绝

- watch (1): @onfuzzyio（极早期（tw=0）但官号无任何推文/预告，无法确认仍可参与，列观察。）
- reject (29): @ethenaintra（个人矿工/KOL号分享BNT、Zcash挖矿与NFT，非项目官号，无首发或参与路径）, @0ctochan（自称Kraken品牌大使的个人号，内容是个人日常与@Payward轶事，非独立项目官号）, @BlotWTF（$BLOT 已发币流通并有 BLP 质押加成，产品已上线运营，非极早期可参与阶段）, @GerardGamba（高关注个人交易KOL（fomo.family），内容为喊单solana meme与游戏叙事，非项目官号）, @Jackisnotinabox（项目团队成员个人号，讨论 Nado/Purp 与测试网游戏，非项目官方推特）, @MGGA_BSC（2014年老号，内容为抖音热梗与中文meme搬运，无项目主体与任何首发/参与机制）, @deepenfi（$DEEPEN 已发币流通并持续销毁、产品与审计报告已上线，属已运行项目）, @amiasmg（QED 投资人个人号，讨论金融科技与 AI，无项目打新或可参与发射信息。）, @zodl_app（Zcash 官方钱包已上线并持续版本更新，属成熟老项目，非极早期打新。）, @Poly_Perps（Polymarket Perps 已上线运营，推文为交易活动与行情，非极早期新项目。）, @QEDInvestors（风险投资机构官方号，发布行业报告与被投企业动态，不是打新项目。）, @DogiDrc20（DOGI 为 2023 年已上线 DRC20 老项目，虽有新市场预告但已发币成熟，不属极早期。）, @Bakxys（LayerZero CBO 个人号，宣传 ATLAS 已上线，非新项目官号或极早期发射。）, @LayerZero_Labs（LayerZero Labs 官方号，仅发布 ZRO 财库增持说明，属成熟基础设施项目。）, @clanker_world（clanker.world 已大规模运营，宣布超150万代币发行，属成熟发射台而不是极早期。）, @QFEX（QFEX 为已上线 24/7 永续合约交易所，推文为交易推广与返佣活动，非极早期。）, @extendedapp（已发币上线（XTEN 空投/回购）的成熟 Perp DEX，非极早期。）, @blakecduncan（个人号，Alchemy 工程师，非项目官号。）, @kaepora（个人号，密码学研究者，非项目官号。）, @popdex_（已上线运营的 Perp DEX，有交易竞赛与大使计划，非极早期。）, @commonwarexyz（基础设施/研究团队，仅发链接无发行预告，非打新。）, @Vexlorebot（已发币（Solana CA 已公布）且钱包/链已上线，非极早期。）, @LoopScale（成熟借贷协议，已上线多市场，非极早期。）, @HalseyHuth（个人号，Moonpay/Paybox 员工，非项目官号。）, @Dialectic_Group（成熟加密基金/机构，非极早期打新项目。）, @PayBox（PayBox 是已上线的 AI Agent 钱包和发卡产品，2024 年即推出，属于基础设施且无 mint/预售窗口，不符合极早期两条门槛。）, @hryhorii77（这是 Base 上 afterbook 的开发者个人号；项目已在运行，没有 mint、空投或预售入口，因此不收录个人号。）, @kleffew94（这是发布个人技术观点和幻灯片的个人账号，虽为 x402 联合作者但没有项目发行、没有 mint，因此不收录。）, @PairSync（这是股票和加密资产的配对统计与行情数据工具（MCP+REST），没有代币发行或参与窗口，属于行情数据类，而非 Tape/电路，不收录。）
- 404/失效 (3): @https, @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3441)：ufNext=1663, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
