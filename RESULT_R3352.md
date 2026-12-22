# RESULT R3352

- 时间：2026-12-22 23:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.694 -> 116.685 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 330 -> 380 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=60 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2881915)

## 新收录 (4 张)

- lowcostpunks｜Low Cost Punks｜@LowCostPunks｜台子/Meme｜focus:false｜links.x=https://x.com/LowCostPunks｜12-22 新建的极早期 NFT 官号，首帖互动高，项目定位明确（1000 punks from temu），仍可参与。
- santa-x｜Santa X ($SANTAX)｜@_Santa_X｜打新｜focus:false｜links.x=https://x.com/_Santa_X｜官号确认 Santax NFT 已上 OpenSea、WL 检查器已开、Mint opens soon（免费 mint），属于极早期且仍可参与。
- facionft｜Facio｜@FacioNFT｜打新｜focus:false｜links.x=https://x.com/FacioNFT｜官号仅 1 条推文即宣布由 @inkonchain 支持的 Facio 在 OpenSea 免费铸造（FREE MINT），属极早期官号自证的仍可参与发行，予以收录。
- idartfun-launch｜IDART FUN｜@IDARTFun_Launch｜台子/Meme｜focus:false｜links.x=https://x.com/IDARTFun_Launch｜这是 Solana 发射台，处于公测中，官方代币尚未发行，仍可参与。

## 观察 / 拒绝

- watch (3): @MeowMrkat（Krocco 角色 IP 尚未发行，但官推只说“未上线、防伪”，没有 mint 或白名单动作，先做观察。）, @TycoonsGo（官号已开白名单且处于 pre-launch，具备早期特征，但本体是 Web3 社交游戏平台，按规则「游戏不收」暂列为观察，等代币化或发行细节明确。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 极早期无许可 NFT 发射台，已上线可部署或铸造。）
- reject (27): @nataliebytes（个人 NFT 活跃玩家号，内容是 @TGRC_RH 的赠品与互动，并非项目官号。）, @Jiaming1104（娱乐搞笑模仿账号，明确声明不发币、不融资、不涉及金融。）, @ZhangFeijicz（与 @Jiaming1104 同源娱乐助理号，明确拒绝一切金融相关活动。）, @its_phobia（个人 KOL，内容为推广 @fomo 交易与返佣计划，非项目官号。）, @xfilesboy（个人 yapper/交易者账号，无项目官号信息或 mint 预告。）, @VickyQi17（Kraken/Ink 生态 KOL 个人号，内容为 KOL 招募与活动推广，非项目官号。）, @Washedupke3d（个人交易日志账号，内容为自我复盘，无项目发行信息。）, @CanaryFunds（Canary Capital 是已发行多只 ETF 的机构资管方，社媒只做研究及 ETF 宣传，属于已上线老项目，并非极早期打新。）, @packedcc（Packed 是已上线的创作者终端与币发行工具，属于成熟基础设施，并非极早期可参与的发行事件。）, @amiasmg（Amias 是 QED 合伙人的个人账号，主要转发和评论，属于个人账号，并非项目官号。）, @voutwallet（VOUT 是已在主网上线、含 RGB、Ordinals、Runes 功能的比特币钱包，属于成熟基础设施，并非早期打新。）, @CubaneSpace（Cubane 是面向企业的加密执行基础设施，长期发技术长文，并非极早期打新或发行台。）, @QEDInvestors（QED Investors 是成立多年的 fintech 风投机构，账号只做行业报告与品牌活动，并非项目官号。）, @RollAMate（EVVM 是部署所谓「虚拟区块链」的开发者基础设施，已运行多年，并非极早期打新或发行台。）, @hashdex（Hashdex 是 2018 年起运营的加密 ETF 管理机构，葡语内容主要发布产品与合规公告，属于老项目机构。）, @Bakxys（这是 LayerZero CBO 的个人号，并非新项目。）, @Testnetly（它是测试网指南聚合工具兼媒体号，不是打新项目。）, @LayerZero_Labs（LayerZero 财库官方号，ZRO 是已上线老项目。）, @blakecduncan（个人号，Alchemy 工程师，非打新项目。）, @hackhackai（Solana AI 审计服务，属基础设施/服务，非打新项目。）, @usebido（这是企业采购 SaaS 产品，并非打新项目。）, @LoopScale（这是成熟 Solana 借贷协议，并非极早期项目。）, @HalseyHuth（个人号（在 MoonPay 和 PayBox 任职的建设者），并非新项目官号。）, @PayBox（AI Agent 钱包产品已在 iOS/Android/桌面全端上线，属已交付的成熟产品，无任何新 mint/预售/白名单动作。）, @QRLedger（2017 年成立的抗量子老链，主网早已运行，当前推文为圣诞抽奖活动，非新项目开盘。）, @kleffew94（个人账号（x402 联合作者、前 Coinbase 员工），非项目官方号，且无任何发行预告。）, @bittensor（Bittensor 为已上线且发币（$TAO）的老牌 AI 网络，官方号本轮 20 条全为转推、0 条原创，无任何新发行。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3353)：ufNext=380, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
