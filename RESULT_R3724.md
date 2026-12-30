# RESULT R3724

- 时间：2026-12-30 22:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.092 -> 109.086 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 228 -> 278 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=450, bytes=3068065)

## 新收录 (1 张)

- farolonink｜FAROL｜@farolonink｜打新｜focus:false｜links.x=https://x.com/farolonink｜官方账号今日明确确认：333 件全链上木刻灯塔在 Ink 上免费 mint（12-30 17:00 UTC，一地址一枚，只需支付 gas）；项目仍处极早期且可参与，符合两条新收录门槛。

## 观察 / 拒绝

- watch (1): @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期抗量子 L1，官号刚上线官网与测试网水龙头，仍可参与。）
- reject (32): @Spawnixio（AI 智能体沙箱产品已正式开放控制台，属可以使用的工具类基础设施，没有代币、mint 或空投参与入口，按“基础设施不收”处理。）, @Chrwisman（Spawnix 创始人个人账号，内容为项目产品介绍，属个人号，不建卡。）, @Clankrepo（项目自有代币 $REPO 已上线并在 Pons、Stonkfun 交易，产品也已运行；按“已发币上线不收”处理。）, @max_iiiiiiii（个人 NFT、空投猎手账号，转发他人免费 mint 与空投链接，非项目官号。）, @KITdotPRO（$KIT 已通过 Clanker 在 Base 发行，涨约 500%；按“已发币上线不收”处理。）, @0xHyouka（KOL、大使型个人号，内容为推广 RocX、GeneraNetwork 与抽奖，并非项目官方账号。）, @M_Yunus_A（Web3、DeFi 内容创作者个人号，发布观点与项目点评，非项目官方账号。）, @asanso（以太坊基金会密码学研究者的个人学术账号，发布论文与演讲内容，没有代币或 mint 参与入口。）, @HODLonAnubis（Anubis Chain 上的老 meme 代币 $HODL 社区号，代币早已上线，只有日常 meme 运营，没有新 mint 或预售信息。）, @Treggs6（个人KOL号，非项目官号，无自身代币或打新事件）, @alloco_fi（已正式上线BNB Chain并已mint，非极早期）, @caissonone（发射台已上线运营，65个代币已发射，非极早期）, @HumanBehindArt（零推文，无任何官号预告或可参与信息）, @OnChainGm（已上线运营的每日签到/水龙头聚合平台，非极早期）, @mintmeproject（2018年老项目，已上线交易所，非极早期）, @luciaprotocol（已发币并开启空投活动，TGE在Q1 2027，非极早期）, @ocelot_fi（杠杆代币交易平台已上线运营，非打新项目）, @amiasmg（个人VC投资人账号，非项目官号）, @Dicohuli（已发币上线并进入毕业冲刺，非极早期）, @Kivotrade（$KIVO 已发币并在 bonding curve 上交易，属已上线项目而非极早期打新。）, @deloraprotocol（跨链桥/API 基础设施，已上线多链集成，非打新项目。）, @QEDInvestors（传统 fintech 风投机构账号，非加密打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号。）, @auralaunchorg（LitVM 上发射台已公测上线，非极早期未开盘项目。）, @OpportunityDeFi（链上期权协议已上线 Arbitrum，属老项目非极早期。）, @LayerZero_Labs（LayerZero Labs 官方号，已发币 ZRO，非打新。）, @axxel_ai（AI 量化交易台已上线并收费，属基础设施非打新。）, @blakecduncan（Alchemy 员工个人号，非项目官号。）, @LoopScale（Loopscale 为 Solana 上已上线运营的订单簿借贷协议（36k 粉、1423 推、2021 年建号），本轮推文均为 SMB 金库/Hylo 暂停等存量业务，非极早期、无新币或 mint，不收。）, @HalseyHuth（个人账号（MoonPay 员工、前投资人），推文为 x402/MCP 等第三方项目点评与招募，无自有项目官号预告或 mint，个人号不收。）, @PayBox（PayBox 已是 iOS/Android/桌面/网页全平台上线的 AI Agent 钱包产品（45k 粉），属成熟工具/基础设施，无代币首发或 mint 预告，不收。）, @newgodev（个人安全研究员账号，内容为自研开源工具（turbo-3d-render、chrome-allow-fast）与日常吐槽，无项目官号、无 mint/预售预告，个人号不收。）
- 404/失效 (2): @OutLawzrh, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3725)：ufNext=278, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
