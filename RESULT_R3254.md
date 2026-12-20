# RESULT R3254

- 时间：2026-12-20 22:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 113（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 5、Mentions 1 + 候选复核 66）
- GetXAPI: balance_total 124.892 -> 124.774 | spendUsdEst≈0.1110
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1664 -> 1714 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=58 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=9 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2939479)

## 新收录 (5 张)

- qtsuperposition｜Superposition｜@QTsuperposition｜打新｜focus:false｜links.x=https://x.com/QTsuperposition｜极早期官号（仅4条推文、SmartFollow 捕获），bio 定位 Robinhood 生态且已发视频预热，仍可参与
- abdulhalimix44｜GobzPunk｜@AbdulHalimix44｜打新｜focus:false｜links.x=https://x.com/AbdulHalimix44｜GobzPunk 创始人官号自宣免费 mint 即将上线（Robinhood 生态）且白名单申请已开放，仍可参与
- arrrink｜Arrr｜@arrrink｜台子/Meme｜focus:false｜links.x=https://x.com/arrrink｜在 Ink 上新开的多资产发射台，官方号于 11-30 刚创建（tw=7、fol=18），平台已开放，任何人都可以发行，符合极早期发射台收录条件。
- caracal-fi｜Caracal｜@caracal_fi｜打新｜focus:false｜links.x=https://x.com/caracal_fi｜项目官方号极早期（仅 3 条推、76 粉、2026-08 建号），官宣 Solana 流动性层并称「More on Caracal very soon」，有独立官网与预告图，尚无钟点但未开盘、仍可参与，符合新门槛两条。
- poolsidehq｜Poolside｜@poolsidehq｜台子/Meme｜focus:false｜links.x=https://x.com/poolsidehq｜项目官方号 2026-12-07 新建、仅 41 粉，代币化美股止盈平台已开放早期邀请码与 TestFlight，极早期且仍可参与。

## 观察 / 拒绝

- watch (1): @0xmryan（创始人个人号推广 @SpoutFi 候补名单和打分小游戏；不是项目官方号，也没有 mint 时间，暂列观察。）
- reject (27): @ZaraBennettNFT（NFT 推广/抽奖类 KOL 号，只替他人项目做 GTD 转发抽奖，非项目官方号）, @Uthymann（个人日常号（GM/晚安图文），自述将迁移新账号，无任何项目信息）, @CPFClondonft（球迷+NFT 收藏者个人号，以转推和闲聊他人项目（$dog、@bignblocky）为主）, @MEKU_SI（AI/游戏项目官号，MEKU PSYCOID 游戏已建成上线，无 mint/白名单等打新参与入口，游戏不收）, @jlcjak（个人开源硬件工程师账号（声学相机、桌面 MRI），属硬件/科研，非打新项目官号）, @Ugbuericsam（个人写作者/评论号，发前沿市场与加密观点文章，无项目、无 mint 或参与入口）, @ultimateoba1（关注量与互动都极低的个人号，原创仅两条他人推文链接，无项目信息）, @0xnirel（perp.city 联合创始人个人号，链上永续产品尚未上线且无白名单/mint 参与入口，属 perp DEX 硬排除类）, @LayerZero_Labs（LayerZero Labs 官方账号，仅公告自购 $10m ZRO，属已上线基础设施和老项目，非早期打新。）, @AdamWeitsman（NFT 收藏家与赠品抽奖个人号，没有自有打新项目，也没有可参与的额度。）, @trendtraderalgo（$TTP 已在 Meteora 动态债券曲线发行上线，属于已发行项目，且为 AI 交易工具。）, @Kvothe_Web3（个人开发者号，Rattlesnake 是 Solana 验证客户端 JIT 研究，属于纯基础设施，没有打新机制。）, @caleb_banister（LayerZero 联合创始人个人号，推文稀疏且无任何早期项目或发行线索。）, @arilitan（前 LayerZero COO 个人号，仅 2 条久远推文，无项目或发行线索。）, @OxSimpleFarmer（创始人个人号，$stonkbroker 已发币，内容以 $ANT 投资观点为主；SOLO Vaults 要两周后才上线。）, @mlunghi2000（创始人个人号推广 Edge 交易产品和邀请码，没有代币、mint 或额度参与机制。）, @MrBlack4384（@theeyesbtc 艺术家个人的账号，谈的是既有项目二级市场，既非极早期可参与的新盘，也不是项目官方发行号。）, @RenaudDUBOIS10（zknoxhq 创始人个人技术号，推文全为共识/执行层与后量子签名争论，无任何打新或仍可早期参与的动作。）, @amiasmg（QED Investors 合伙人的个人号，仅发金融科技观点与播客链接，无项目发行或极早期参与窗口。）, @Marcello_AI（multiscalar_ai 联合创始人个人号，内容是 AI 安全基准与以太坊基金会任职感想，属研究型个人号且无可参与发行。）, @QEDInvestors（老牌 fintech 风投机构官号，发行业报告与 IPO 评论，无任何加密打新或极早期参与事项。）, @CminerB0x（空投猎人/社区 CM 型 KOL 号，转发他人 free mint（Bull Sheet）与交易市场推广，非项目官方号。）, @Transformer_gg（AI 网红营销平台的品牌内容号，全篇发 X 运营干货与博客导流，既无代币发行也无加密早期参与窗口。）, @Bakxys（LayerZero Labs CBO 的个人高管号，宣传 ATLAS 已上线（officially live），属已上线成熟项目，非极早期可参与。）, @LuckyEllyClub（2022 年成立的 Solana NFT 项目，官网自述 Mint is LIVE，本期 OG/free mint 已在运行，属老项目已上线而非极早期。）, @blakecduncan（Alchemy 工程师个人号，仅发以太坊技术评论，无项目官方预告，也没有可参与的早期发行。）, @CambrianNetwork（已有 a16z/Polychain 背书、API 已上线，粉丝约 3.9 万，属成熟数据基础设施，非极早期。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3255)：ufNext=1714, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
