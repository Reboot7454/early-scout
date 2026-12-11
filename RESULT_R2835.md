# RESULT R2835

- 时间：2026-12-12 04:12 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 109（SmartFollow 18、UF 批量 0 次覆盖 50 号、Must 0、ThinWatch 批量 0、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 68）
- GetXAPI: balance_total 9.1 -> 8.986 | spendUsdEst≈0.1070
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2533 -> 2583 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=427, bytes=3121013)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @fdnlabs（品牌极新(fol=21,0推文)，定位Frontier Prediction但尚无任何预告内容，暂列观察）, @ZeroKnownHQ（该账号创建于 2026-11-16、只有 47 个粉丝，确实极早期，官号也提到正在『准备 $ZKN v2』；但主产品是链上安全基础设施（面向开发者的 API、周报），尚未公布可参与入口，所以先列入观察。）, @KlieoAgent（该账号 2026-12-10 才创建、只有 4 条推文，确实是全新的，但它只发布了多链 token 安全扫描工具（评分、貔貅检测），未见代币、mint 或 WL 任何参与入口，所以先列入观察。）
- reject (31): @foryoustd（个人NFT艺术家号，转发宣传他人项目(Amadeus @ama_protocol)的免费mint，非自身项目官号）, @Rzndao（WL/抽奖聚合号，替多个第三方Robinhood Chain NFT项目发WL名额，非自身项目官号）, @honchodotdev（AI智能体记忆开源开发工具，已成熟(v3.8)，非加密代币打新项目）, @Qraftchaindcom（Solana后量子子层基础设施，$QRAFT代币已上线交易(销毁/锁仓)，非极早期）, @TheMarshmalon（plasticlabs/Honcho联创个人号，讨论AI对齐，非项目发行官号）, @woodiesfnf（Meme喊单群，pump.fun代币已上线并已10x，非极早期可参与打新）, @HateVcee（个人杂谈/情绪号，无项目、无打新线索）, @mimoanon（个人交易员号，德语喊单Litecoin，无项目发行）, @TAIKY0KU（个人NFT收藏/社区玩家号，无项目发行）, @BreathOfEstova（Pixel MMORPG 公测（Public Alpha）已上线、持续发布补丁、用户量很大，属于已上线游戏，并非极早期可参与的代币打新。）, @QMSNetwork（抗量子 Layer-1 基础设施，Testnet 2 已上线、有 2.4 万粉丝，twitter 上发文 449 条；这是开发者激励计划开放申请，并非代币打新。）, @trnchfun（已上线的交易终端与安全扫描工具（Robinhood Chain、Elysium 均可使用），属于基础设施，不符合『Elysium 仍在测试网或尚未部署』这一收录规则。）, @Dogepay_DRC20（$DPAY 是 Doge 上的 DRC-20 代币，2023 年就已发币，DPAYMARKET 也已运营，属于已经发币上线的老项目。）, @firstholder_eth（这是用自己的 gas 替创作者领取免费 NFT 的自动化机器人在运营的账号，它本身并不是待打新的项目，而且已经长期运行（mint 日志超过 980 万条）。）, @flarememecoins（Flare 生态 meme 数据解读与科普分析号，内容以外部分析、链上数据解读为主，属于媒体或 KOL 型账号，不是项目方发币。）, @Qsantabald（$QSANTA 已在 Starknet 部署并公开合约地址、持续发流通贴，属于已发币上线的 meme，不是仍可参与的极早期打新。）, @NoosProtocol（NOOS 主网已在运行、代币在持续排放和销毁、ACN 网络已上线数月，属于已经发币的老项目。）, @miningchamp（2017 年即存在的 PoW 矿池聚合与数据工具站，属成熟基础设施，不是早期打新项目。）, @Anchorage（2018 年成立的合规数字资产托管巨头，属老牌机构项目，无早期参与窗口。）, @AlpendHQ（Canton 上的机构信贷协议产品已上线，Ascent II 奖励也已开跑，不属仍可早期参与的未开盘项目。）, @HandlPay（社交支付产品已上线，$HANDL 与 $CBTC 早已发行流通，不属早期项目。）, @OndoPerps（Ondo 生态成熟永续合约产品，主打美股与 ETF 杠杆交易，已上线运营。）, @SocketAi（CrypticPump 与 $ASK 已发币并公开合约地址，属已上线项目而非极早期。）, @TrinaVerse（个人建设者与 Space 主持号，不是项目官方账号。）, @Firelightfi（DeFi 保险层产品已上线并披露约 5000 万美元承保规模，属成熟运营项目。）, @ConnorSullie（Firelight 首席安全官个人账号，属个人号，不作项目收录。）, @edeldotfinance（Canton 上的保证金与股票代币交易层已上线，且已收购 supanova，属成熟项目。）, @Cantex_io（Canton 上已上线专业交易平台，持续集成与资产上线，非极早期打新，无 mint/预售窗口。）, @Oneswapcc（Canton 全栈 DEX，SDK 已接入多钱包并持续运营，无新代币铸造或早期参与窗口。）, @fairmint（2018 年老项目，主推股权上链与 CIP-0133 标准，非极早期打新，无参与窗口。）, @OnRailsFinance（Canton 机构级 wrapped 资产通道，cETH/cSOL 已多平台上线，非极早期项目，无打新窗口。）
- 404/失效 (1): @Oneswapc
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2836)：ufNext=2583, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
