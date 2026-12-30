# RESULT R3736

- 时间：2026-12-31 04:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.887 -> 108.882 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 828 -> 878 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=433, bytes=3045671)

## 新收录 (2 张)

- retiumchain｜Retium｜@RetiumChain｜挖矿｜focus:false｜links.x=https://x.com/RetiumChain｜L1 官方号，测试网在线、外部验证节点可用个人 PC 运行，仍处极早期可参与。
- pixelfeathersrh｜Pixel Feathers RH｜@PixelFeathersRH｜打新｜focus:false｜links.x=https://x.com/PixelFeathersRH｜Robinhood Chain 极早期免费 NFT，官号确认 1 月 5 日 13:30 UTC 开 mint，仍可参与 allowlist/GTD。

## 观察 / 拒绝

- watch (4): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期发射台（约 1 个月、483 粉），Uniswap v4 锁流动性，仍可参与创建与交易。）, @HumanBehindArt（账号极新但零推文，无任何预告或参与信息，先列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: TGE 未发生（2027 Q1），Pre-TGE 空投与封闭测试仍可加入，官号处于早期。）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期后量子 L1 测试网，官号开放节点运行与水龙头，仍可参与。）
- reject (28): @jtevesobs（个人创作者账号，发布个人作品与日常，非项目官方号，无任何打新或 mint 线索。）, @enfoldgg（极早期游戏/共享世界创作平台官号，仅 coming soon，无代币或 mint 参与机制，游戏类按规则不收。）, @gpixelsfam（NFT 玩家/社区 Mod 个人账号，内容为抽奖与转推，非项目官方号。）, @albertbogoraz（个人账号，发布 NFT 抽奖与个人感悟，非项目官方号，无打新信息。）, @123_capital（做市商/量化机构研究账号，发布订单簿数据，非打新项目官方号。）, @Bullishboyx（NFT 营销/KOL 个人账号，内容为项目抽奖转发，非项目官方号。）, @BaseChain（成熟 NFT 项目 1337 Skulls（2022 年起）官号，非极早期新项目，按老项目不收。）, @ehsan_3（ZIGFinance 生态增长人员个人账号，发个人动态，非项目官号，无打新线索。）, @vikdevs（物理世界数据 API（West Kite）创始人个人号，属基础设施/个人号，按规则不收。）, @ncsgy（以太坊基金会研究员个人账号，内容为后量子密码研究，非打新项目。）, @leftclickbuynft（艺术家个人号，日常发艺术/NFT 观点，非新项目官号且无参与阶段。）, @Treggs6（孵化团队成员个人号，内容为行业评论与项目点评，非项目官号。）, @alloco_fi（ETFT 平台已正式上线 BNB Chain 并开放铸造，非极早期未开盘项目。）, @ocelot_fi（无清算杠杆代币产品已上线运行（14 个市场），非极早期打新阶段。）, @amiasmg（QED 投资人个人号，内容为 fintech 观点，非项目官号。）, @deloraprotocol（跨链支付/路由 API 基础设施已上线并多家集成，属基础设施非极早期打新。）, @QEDInvestors（传统 fintech 风投机构，非加密打新项目，无 mint/预售。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号，个人号不收。）, @XScope_Space（X Layer 3D 浏览器工具，$SKOPE 已发币上线，非极早期打新。）, @axxel_ai（AI 量化交易平台，产品已上线，无 mint/预售，非极早期打新。）, @LayerZero_Labs（LayerZero 已发币上线(ZRO)，老项目，非极早期。）, @blakecduncan（Alchemy 工程师个人号，非项目官号，个人号不收。）, @LoopScale（已上线的 DeFi 借贷协议，非极早期打新项目。）, @HalseyHuth（PayBox/MoonPay 个人号，非项目官号，个人号不收。）, @PayBox（AI Agent 钱包/支付产品已正式上线（iOS/Android/桌面/Web），属成熟基础设施，无 mint/预售可参与，官号也无新发售预告。）, @newgodev（个人 Web3 安全研究员账号，只发开源工具与审计内容，非项目官号、无代币或发射活动。）, @kleffew94（个人号（x402 合著者、前 Coinbase/Replit），推文为观点与转推，无项目官号发售或白名单。）, @caleb_banister（LayerZero 联合创始人个人号，推文为零散回复，非项目官号且无新发售/白名单。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3737)：ufNext=878, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
