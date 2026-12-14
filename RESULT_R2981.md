# RESULT R2981

- 时间：2026-12-15 05:26 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 5、Mentions 3 + 候选复核 58）
- GetXAPI: balance_total 23.025 -> 22.841 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 482 -> 532 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=55 nonNft=50 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=20 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=376, bytes=2830859)

## 新收录 (1 张)

- griplessai｜GRIPLESS APE｜@Griplessai｜打新｜focus:false｜links.x=https://x.com/Griplessai｜极早期(2推/2粉)BNB Chain NFT项目，官号宣布白名单开放、免费mint，仍可参与

## 观察 / 拒绝

- watch (4): @inferonai（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自行宣布已向 tech.fun 提交 $INFR 代币发行，并称 $INFAI「soon」上线，项目极早期且仍可参与，满足新收录两条。）, @useodall（官号 0 推、无任何自述或预告，仅被聪明号追踪器捕获，属官号未发声，先列观察。）, @inferonai（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期(16推/14粉)且明确预告$INFAI/$INFR将在tech.fun上线，仍可参与）, @useodall（0推文新号，仅bio称智能市场，无官号预告，暂列观察）
- reject (34): @BioComputingCo（生物神经元计算 AI 公司，获 DARPA 资助，属传统科技公司，无任何代币或打新预告。）, @nickbaumann_（OpenAI 员工个人号，内容为 Skydive、Astra 个人演示，非项目官号且无任何代币预告。）, @Gkas23（MoonPay 产品负责人个人号，仅转推与行业评论，无自有项目代币预告。）, @kokos_p0v（个人生活号，内容为日常吐槽，与加密项目无关。）, @tsha444（thetasoftware 联合创始人个人号，几乎仅转推，无项目发行线索。）, @shiv_arcanist（个人号，吐槽模型与行业话题，虽提到在做的信任层但无任何代币/发行预告。）, @richxphan（takeover 创始人个人号，内容为 AI 视频与创业心得，无代币或发行安排。）, @SchoenfeldTeddy（The Sentience Company 幕僚长个人号，发数字分身产品与 Sentience Test，非加密/无代币预告。）, @BioComputingCo（生物计算科研公司，无代币/打新预告，属基础设施非打新）, @nickbaumann_（个人号，讨论AI产品Skydive，非项目官号）, @Gkas23（个人号，MoonPay产品负责人，非项目官号）, @kokos_p0v（个人生活号，无任何项目或打新内容）, @tsha444（个人号，仅一条推文，非项目官号）, @shiv_arcanist（个人号，讨论AI与创业，非项目官号）, @richxphan（个人号，创业/AI视频观点，非项目官号）, @SchoenfeldTeddy（个人号，Sentience Company员工，非项目官号）, @bitflow（已上线成熟DEX(7502推)，非极早期）, @itl_brazil（InterLink巴西社区号，项目已发币且TGE临近，非极早期）, @TryQuantire（$QUANTIRE已在pumpfun上线，属已发币项目）, @crypto_ninjas（加密新闻媒体号，非项目官号）, @neutronium_xyz（链上射击游戏项目，按规则游戏类不收）, @GraniteBTC（已上线BTC借贷协议(1712推)，非极早期）, @CoinIntelOrg（加密分析/媒体号，非项目官号）, @VelarBTC（已上线BTC DeFi项目(2067推)，且曾遭攻击，非极早期）, @one_bns（已上线Stacks身份协议(3309推)，非极早期）, @ArkadikoFinance（2021 年上线的 Stacks 稳定币协议，USDA 已正常运行多年，属已发币老项目而非极早期打新。）, @PQabelian（Abelian 主网与 $ABEL 已流通多年，属已上线量子抗性公链，非极早期项目。）, @BrotherhoodDF（个人研究/KOL 账号，仅点评已上线 PoW 币 $BNT，非项目官方号。）, @stx（STXTools 已改名 Tenero 并迁移，属老项目旧号，非极早期。）, @rober（零推文、无简介、无官网，个人空账号，无任何项目线索。）, @robertjfclarke（个人创始人号，Satflow/Qbit 均为已运营项目，内容为安全警告与日常，非极早期发行。）, @unlostmoney（链上资产找回服务，无代币/mint/预售，非打新标的；且内容为 KAS/ETH 事件跟进。）, @MantleNetwork（Arma 3 Altis Life 游戏社区服务器号，与加密项目撞名，不属打新范围。）, @remember_511（个人 KOL 号推介已上线的 $ZKAS，且自称退出，非项目官方号也无新发行入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2982)：ufNext=532, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
