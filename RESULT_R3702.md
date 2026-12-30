# RESULT R3702

- 时间：2026-12-30 11:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.399 -> 109.399 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2245 -> 2295 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=451, bytes=3065525)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (5): @Primamarkets（极早期 Solana 信息市场官号但零推文、无任何预告或参与入口，暂列观察）, @InkBoundsNft（官号 0 推文、无官网也无 mint/whitelist 预告，仅 NFT 简介，先列观察待官号发声。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Pre-TGE 空投 Season 1 与 closed beta 均开放参与，TGE 定于 2027 Q1，属仍可参与的早期发行阶段。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的可编程发射台，testnet 已全面开放且仍可参与，属极早期仍可参与的发行基础设施。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上的极早期发射台，官号自发布主网临近预告，且 public beta 仍可参与，符合新收录两条要求。）
- reject (29): @ryanp_co（个人号，仅讨论机器人与教育，无任何项目/代币预告）, @RoozbehMottaghi（AI 学者个人号，讨论机器人研究，无加密项目）, @ParkEarth67（浏览器 3D 社交游戏项目，游戏类按规则不收）, @yardworktown（已发币上线（pump 合约已公布、DEX 已付费），非极早期未开盘）, @TakesideDotFun（$TAKESIDE 已开盘交易并已派奖，非极早期未开盘）, @PlayMintXYZ（游戏平台且已发币上线（Solana 合约已公布），游戏类不收）, @PippinwareLLC（游戏开发工具/游戏公司，游戏与基础设施类不收）, @caissonone（官号已宣布代币在一小时内正式上线，已过开盘窗口且非未开盘极早期）, @iLLAdvRoruko（KOL/个人号，仅转发讨论 normiesART，无自有项目）, @Scar_Network（2021 年即开始运营的老 Layer1，$SCAR 代币、四条链、Scar Swap 与钱包均已上线，不属极早期项目。）, @Treggs6（个人 KOL 号（@Seedplex_io 布道者），非项目官方推特。）, @amiasmg（QED Investors 合伙人个人号，属投资机构个人发言，非可参与项目。）, @OnChainGm（已上线的多链 faucet/桥接聚合工具（约 2.9 万粉、58 链），非极早期新项目。）, @RealFinOfficial（$ASSET 已于 4 月发币、主网定于 2027，属已发币的老项目，仅测试网积分活动。）, @QEDInvestors（fintech 风险投资机构官号，非项目方发行或打新标的。）, @Bakxys（LayerZero Labs 首席商务官个人账号，非项目官号。）, @Elyon_Chain（已有经审计的 $ELN 合约与 31.8 万钱包参与的空投，且官方把 $ELN 上市推迟到 2027，已不属于极早期或可参与状态。）, @LayerZero_Labs（LayerZero 官方机构号，发文仅为 ZRO 财库增持公告，并非打新项目；成熟且不可参与。）, @FX100Perp（AladdinDAO 旗下永续合约平台，测试网已运行 20 周、交易量与钱包数巨大，非极早期项目。）, @blakecduncan（Alchemy 员工的个人技术号，内容为他方项目评论，非项目官方号。）, @LoopScale（Solana 上已上线的链上借贷协议，有 3.6 万粉丝与成熟产品，属老项目非打新。）, @0xOBSlDlAN（个人加密资讯和宏观播报账号，不涉及自有项目发行，属 KOL 类内容号。）, @HalseyHuth（PayBox 创始成员与 MoonPay 员工的个人号，属个人账号而非项目官方号。）, @PayBox（AI 代理钱包产品，已在 iOS、Android 和桌面端上线并成熟运营，并非极早期或打新项目。）, @kleffew94（x402 合著者的个人账号，内容为代理界面与行业评论，不是项目官方或可参与发行。）, @caleb_banister（LayerZero Labs 联合创始人个人号；只发个人调侃和签名梗，无新项目或可参与机会，而且个人号不收。）, @arilitan（前 LayerZero COO 的个人生活号，bio 自述保姆遛狗，推特多为转推，无任何项目或打新线索。）, @omniriskio（AI 加密风险分析/数据看板产品，不是打新项目；最新推文停在 6 月，没有 mint、测试网或预售价机会。）, @ZeroScanNet（第三方社区区块浏览器/数据面板，持续播报 ZRO 质押与 DEX 数据，属工具类基础设施，没有 meme 或测试网首发可参与。）
- 404/失效 (2): @giwa, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3703)：ufNext=2295, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
