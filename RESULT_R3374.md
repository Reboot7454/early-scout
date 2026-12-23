# RESULT R3374

- 时间：2026-12-23 10:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.244 -> 116.239 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1430 -> 1480 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=56 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=366, bytes=2892646)

## 新收录 (3 张)

- sealcove｜SeaLCove｜@SealCove_｜打新｜focus:false｜links.x=https://x.com/SealCove_｜官方账号极早期（12-15 创建、112 粉/9 关注、自建官网），面向 AI agent 的私密任务托管市场已可参与；官号预告本周发布审计与提高单任务上限。
- phoneuse｜phoneuse｜@phoneuse_｜打新｜focus:false｜links.x=https://x.com/phoneuse_｜极早期官方账号（2026-10 创建、439 粉/3 关注、有官网 phoneuse.com），定位 AI 代理手机并公开「come build」开放参与，符合极早期官方推特「仍可参与」两条门槛。
- abdullababakre｜Jarvis｜@abdullababakre｜打新｜focus:false｜links.x=https://x.com/abdullababakre｜官号宣布 Jarvis 首发，首批 $99 预购已开放（极早期且仍可参与），另有官方账号 @jarvisshop_；虽为创始人号，本轮按极早期项目首发收录。

## 观察 / 拒绝

- watch (2): @ZKGraph（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号仅 6 条推文、自建官网，定位量子抗性发射台并已放出永续合约计划，属极早期发射台官号。）, @TruePrintSeal（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 12 月新建官方号（tw=110、48 粉），自建官网并开放 DM 申请 2027 年 1 月创始席位，极早期且仍可参与。）
- reject (29): @hdevalence（密码学研究者个人号，只发观点随笔，无项目官号预告、无参与入口，也无新打新动作。）, @DRPC777（医疗/预测分析 KOL 号，内容为 AI 工具与活动推广转发，无自身项目与打新预告。）, @PayneLarkin3（英国政治议题个人号，仅发政党相关内容，与加密及打新完全无关。）, @KrakenWalletHQ（Kraken 官方钱包产品号，产品已上线并只做版本迭代更新，属老项目非极早期新打新。）, @antonzoi（创始人个人号，内容为闲聊并推介已上线的 @quackle_io 与 @corca_math，无新的极早期发行预告。）, @0xAlee_9（个人号在 hookitfun 发行 $LEO meme 且已开盘交易（交易对和 CA 已上线），属已发币上线，不符合极早期预告门槛。）, @SoliXBT（个人 KOL/推广号，内容为 $ZEC 行情、teneo_protocol 节点积分贴与 Velvet 返佣链接，无自身项目或官号预告。）, @amiasmg（QED 投资合伙人个人号，非项目官号，无任何打新或发射线索。）, @QEDInvestors（老牌 fintech 风投机构官号，发行业报告，非加密打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，且所谈 ATLAS 已正式上线，非极早期可参与项目。）, @Testnetly（测试网教程聚合/媒体型账号，每日「Testnet of the day」导流，非极早期项目本体。）, @LayerZero_Labs（LayerZero Labs 公司公告号，ZRO 已发币上线，内容为自有代币增持公告。）, @blakecduncan（Alchemy 开发者个人号，讨论智能账户与以太坊升级，非项目官号。）, @Peplord（PulseChain/HEX 行情 KOL 号，8975 条推文，属老生态资讯非极早期项目。）, @CrusherHODL（YouTube 区块链分析 KOL/个人号，PulseChain 布道内容，非极早期项目。）, @LoopScale（Solana 上已上线运营的订单簿借贷协议，多个金库持续运行，属成熟项目，无早期打新入口。）, @QRLedger（2017 年成立于主网已运行多年的抗量子老链，$QRL 已流通，属老项目。）, @HalseyHuth（个人账号（Moonpay、PayBox 相关），不是项目官方账号，也没有发布任何早期参与信息。）, @PayBox（面向 AI Agent 的钱包产品，应用已在 iOS、Android、Desktop、Web 上线，属成熟产品，没有预售或 mint 等早期参与入口。）, @bittensor（去中心化 AI 老牌网络，TAO 早已上线多年，官方账号只有转推，没有原创内容，也没有新发布或早期参与入口。）, @kleffew94（个人 KOL 账号（x402 合著者、曾任 Coinbase），并非项目官方账号，也没有早期打新信息。）, @PQabelian（2022 年起的抗量子隐私 L1，主网与 $ABEL 已上线运行，属已发币老项目。）, @caleb_banister（LayerZero 联合创始人的个人账号，只有零星互动帖，不是新项目的官方账号。）, @QANplatform（2019 年起的抗量子 L1，主网/TestNet 与代币早已运行，当前只是升级与审计进展，属老项目。）, @arilitan（前 LayerZero 运营负责人，属个人账号，仅有少量旧帖，没有项目发布信息。）, @cellframenet（2018 年成立的成熟量子抗性 L1，节点 5.8 维护更新，早已发币上线，非极早期打新。）, @quranium_org（2024 年成立的瑞士量子安全 L1，已上线并持续品牌宣传，非早期可参与新盘。）, @dr_pegger（PulseChain 个人分析师 KOL，宏观与生态评论，非项目官方号。）, @VexicanHexican（HEX/PulseChain 社区个人号，纯喊单与社区口号，非官方项目号。）
- 404/失效 (2): @giwa, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3375)：ufNext=1480, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
