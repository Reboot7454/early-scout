# RESULT R3718

- 时间：2026-12-30 19:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.174 -> 109.171 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3045 -> 3095 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=80 nonNft=77 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3064201)

## 新收录 (2 张)

- inktarded｜InkTarded｜@InkTarded｜打新｜focus:false｜links.x=https://x.com/InkTarded｜官号极早期（2026-12 建号）Ink 链 3,333 枚 NFT，正开放免费 GTD 申请与 Burn to Earn，仍可参与；无具体 mint 钟点不构成不收录理由。
- yuzucorp｜Yuzu Heavy Industries (YUZU-98)｜@yuzucorp｜打新｜focus:false｜links.x=https://x.com/yuzucorp｜官号极早期（粉丝 12、推文 7 条），Ink 上 NFT 金库 YUZU-98 的 pre-audit 测试网已上线并公开招募测试者，仍可参与。

## 观察 / 拒绝

- watch (5): @HumanBehindArt（极早期艺术类官号有独立官网，但 0 推文、无任何开放参与或开盘预告，先列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Pre-TGE 项目，官号宣布 Season 1 空投与封闭测试开放，TGE 定于 2027 Q1，仍可参与。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号为项目官方号且处于极早期（2026-11 建号，测试网已开放可参与），属于 DogeOS 上的代币发射台，按发射台规则收录。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（2026-05 建号，互关仅 9）LitVM 上社区筹款/发射基础设施，公共 beta 开放且官号预告主网临近，仍可参与。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（2026-11 建号，粉丝 366）X Layer 上 Uniswap v4 发射台，平台实际运行且不断发射新币、仍可参与，按发射台规则收录。）
- reject (27): @vickkypure（个人段子号，非项目官号，无任何打新/挖矿线索。）, @justsaksss（个人NFT爱好者/KOL账号，发布第三方白名单抽奖，非项目官号。）, @Qromerolauro（个人创始人账号，做agent超级应用，非加密打新项目官号。）, @Jeetius（个人交易喊单KOL，非项目官号，非打新对象。）, @INKpawnFi（项目官号但 $PAWN 已发币、协议已上线且完成审计，属已发币上线项目，非极早期打新。）, @bloodclientapp（项目官号但为Solana客户端基础设施，非打新/挖矿/台子，基础设施不收。）, @MrCampbell（Ink Foundation CMO个人号，非项目官号，且Ink为成熟生态，非极早期打新。）, @irene_cc06（Flap团队成员个人号，非项目官号，且Flap已上线运行。）, @davidvenegas（个人创始人账号，做义体/机器人解决方案，非加密打新项目。）, @itszach（AI身份验证公司Very创始人个人号，非加密打新项目官号。）, @interlinklabsas（手机挖矿老项目，已完成 KYC 与 $ITLG 分发、节点排名推进主网，属成熟阶段非极早期。）, @nadoHQ（Kraken 团队在 Ink 上已上线运行的现货/永续交易所，产品成熟，无新开盘或 mint 窗口。）, @Treggs6（个人 KOL 账号，发代币设计观点并推广 @Seedplex_io，非项目官方号。）, @amiasmg（QED 风投合伙人个人号，内容为传统金融科技观点，无加密新盘线索。）, @OnChainGm（已运营一年多的任务与水龙头聚合平台，为多链测试网引流，非极早期打新项目。）, @MintFable（NFT 社区型抽奖号，只为他人项目做 GTD/白名单 GA，无自身发射计划。）, @Karlsen_Labs（PoW 主网与 $KLS 已运行多年，持续发版本更新，属已发币成熟项目。）, @tydroHQ（Aave 驱动的 Ink 借贷市场，TVL 已达 10 亿美元并接入 Kraken Pro，属成熟产品。）, @QEDInvestors（全球 fintech 风投机构官号，只发行业研报与观点，无任何极早期可参与的打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，谈论的 ATLAS 已正式上线且属成熟项目，非极早期打新。）, @LayerZero_Labs（LayerZero Labs 官方号，$ZRO 已上线属成熟项目，仅 2 条回购公告，非极早期打新。）, @BOCCHI_GDL（日本偶像团体 BOCCHI。官方号，内容全为演出/门票/周边，与加密打新无关。）, @blakecduncan（Alchemy 工程师个人号，只谈以太坊/智能账户与 AI 代理，无任何项目官号预告或早期参与入口。）, @LoopScale（已成熟的链上借贷协议，多市场Vault与机构合作已运作，非极早期、无新发mint/预售可参与。）, @Quotrons404（ERC-404系列已铸造完毕并在OpenSea二级市场交易，无法再参与首发，属已上线项目。）, @HalseyHuth（个人账号（Moonpay/Paybox从业者）分享AI与行业评论，非项目官号，不属可收录标的。）, @NFTX_（2020年成立的老牌NFT流动性协议，已成熟运营，非极早期、无新发可参与。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3719)：ufNext=3095, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
