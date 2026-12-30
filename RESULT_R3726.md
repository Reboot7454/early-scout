# RESULT R3726

- 时间：2026-12-30 23:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.023 -> 109.023 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 328 -> 378 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=61 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3064597)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (6): @Poorboyai（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Base 上的 AI 工作室 + 1 美元币/NFT 发射台，官号仍在小体量建设期并持续开放体验入口，可参与。）, @Treggs6（个人号在推广 Seedplex 的 Launch to Seed 机制，但非项目官号，无自有 mint 预告，列观察待核 @Seedplex_io。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上的极早期代币发射台（18 推、建号不足两月），Uniswap v4 建池与创作者激励仍在开放参与。）, @HumanBehindArt（12-23 新建官号且 0 推文，有独立官网但无任何预告或可参与入口，暂列观察下轮复查。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: TGE 前的营销基础设施协议，官号自办空投（至 1 月中）与封闭测试招募，仍可参与且未发币上线。）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期抗量子L1官号，测试网已上线、水龙头可领、节点可跑，仍可参与。）
- reject (28): @max_iiiiiiii（个人测试/3D艺术号，推文只是参与别人的免费mint和空投，非自身项目官号也无自身开盘预告）, @KITdotPRO（$KIT 已在 Base 经 Clanker 发币上线并有合约和涨幅，属已发币上线项目不算极早期）, @asanso（以太坊基金会密码学研究员个人号，发布学术/研究话题，非加密项目官号）, @HODLonAnubis（$HODL 已发币流通并有持仓与25M里程碑数据，属已上线meme，无新开盘可参与）, @bando100x（个人交易员吐槽号，内容为晒单与讨论Elysium二级币，非项目官号且无开盘预告）, @Onepeterrr（KOL个人号，推文为宣传Pumpfun返佣与模糊的save the date，无自身项目与参与入口）, @EnjoyOmakase（新开个人交易号，推文是给fomo交易平台的感想与创作者分成，无自有项目定位）, @CryptoHood55（官号原创推文为0，全为转推，无任何自身信息与预告）, @atomictessellat（实体先进材料/关键矿产科技公司号，非加密项目，无代币或mint安排）, @johnhenderson（Airtree VC合伙人个人号，内容为对AI产品与行业评论，非项目官号）, @leftclickbuynft（老牌 NFT 艺术家/项目（2009 年建号、2 万推），近期仅为 GM 与艺术闲聊，无新发行或极早期预告。）, @alloco_fi（已官宣正式上线 BNB Chain 并开始铸造，非极早期阶段；主体为已上线 ETFT 产品台，无新开盘预告。）, @OnChainGm（2025 年起运营的水龙头/任务聚合平台，多链已上线且 2.8 万粉，属成熟工具基础设施，非极早期机会。）, @ocelot_fi（杠杆代币产品已上线 14 个市场（ZEC/LIT 等），属已运作杠杆/类永续产品，命中杠杆类硬排除且非极早期。）, @amiasmg（QED Investors 投资人的个人号，仅推特投资评论，无任何项目官号或发行/参与信息。）, @deloraprotocol（跨链桥接API已上线运营，属成熟基础设施，非极早期打新。）, @QEDInvestors（传统风投机构账号，非项目官号，无打新参与入口。）, @mintmeproject（2018年成立的老牌代币发行平台，已成熟运营，非极早期。）, @Bakxys（LayerZero CBO个人号，非项目官号。）, @OpportunityDeFi（链上期权协议已上线运营，属成熟DeFi，非极早期打新。）, @LayerZero_Labs（LayerZero Labs官方号，已发币成熟项目，非极早期。）, @axxel_ai（AI量化交易平台已上线运营，非极早期打新项目。）, @blakecduncan（Alchemy工程师个人号，非项目官号。）, @LoopScale（链上信贷市场已上线运营，属成熟DeFi，非极早期打新。）, @HalseyHuth（这是 PayBox 团队成员的个人账号，不是项目官方推特；内容只是分享 x402、MCP 等观点，没有代币或铸造信息。）, @PayBox（虽是官方账号，但也是已经上线的 AI Agent 钱包和支付基础设施，iOS、Android、桌面和网页端均已上线，没有代币、铸造或空投预告，不属于极早期可参与项目。）, @newgodev（这是 Web3 安全研究员的个人账号，只分享开源工具和技术内容，没有项目代币或铸造计划。）, @kleffew94（这是个人投资者或顾问账号（x402 共同作者），内容是观点分享，不是项目官方推特，也没有代币或铸造信息。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3727)：ufNext=378, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
