# RESULT R2814

- 时间：2026-12-11 16:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 13.355 -> 13.207 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1483 -> 1533 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=423, bytes=3203650)

## 新收录 (4 张)

- undergroundapes｜UnderGround Apes｜@UnderGroundApes｜打新｜focus:false｜links.x=https://x.com/UnderGroundApes｜Robinhood Chain 上 2222 只免费 mint 的极早期官方 NFT 项目，GTD 与 public 阶段均已公布且仍可参与。
- usedotspad｜Dotspad｜@UseDotspad｜台子/Meme｜focus:false｜links.x=https://x.com/UseDotspad｜Solana 上让 AI Dots 代理发币的极早期发射台，已上线且可签名参与。
- moodlingsnftsz｜MOODLINGS｜@MOODLINGSNFTsz｜打新｜focus:false｜links.x=https://x.com/MOODLINGSNFTsz｜Robinhood Chain 上 10K 免费 mint 的极早期官方 NFT，12-11 mint，GTD/白名单仍在发放。
- spacegoonznft｜Space Goonz｜@SpaceGoonzNFT｜打新｜focus:false｜links.x=https://x.com/SpaceGoonzNFT｜Solana 上 2222 只免费 mint 的极早期官方 NFT，12-11 开铸、白名单仍可参与。

## 观察 / 拒绝

- watch (1): @DeVinci__Bot（已上线的规则化喊单机器人，launchpad 仍在未审计测试网，暂非可参与打新。）
- reject (29): @MuseByMonday（个人艺术家兼制作人账号，并非项目官方账号，且没有打新预告）, @wolovim（以太坊基金会开发者个人账号，讨论 PQ，不是打新项目）, @yeetdavidsonn（个人 meme 账号，对币发表吐槽，并非项目官方账号）, @OffaBean_Sol（已发行 $BEANCAT，合约地址已在 bio，不再属于极早期可参与阶段）, @0xUmbreon（个人交易者账号，推广 pump.fun，没有自有打新项目）, @27_bishal（AI 资讯 KOL 个人账号，分享模型工具，不是打新项目）, @EverGrow_BSC（$EGC 已上线 12 小时，合约地址已公开，不再属于极早期）, @usdboi（个人账号，只有 5 条推文，发布 pump 链接，并非项目官方账号）, @jordan（个人天使投资人账号，谈论 AI 和出售域名，并非打新项目）, @RiserFastBot（RISE Chain 交易机器人工具，已经上线，属于基础设施，不是打新）, @SaimunSiam03（个人 Web3 KOL 号，持续为 TapeOut/BEM 站台，非项目官方号。）, @LayerZero_Labs（LayerZero Labs 已是上线老项目（ZRO 已发行），非极早期。）, @DiscoveryAlert（ASX 矿业/能源股票资讯订阅号，属传统金融，非加密打新。）, @unseendotmoney（Hyperliquid 生态隐私基础设施，产品已上线运行，非可参与打新铸造。）, @caleb_banister（LayerZero Labs 联创个人号，非项目官方，且项目已成熟。）, @arilitan（个人账号，前 LayerZero COO，非项目官号，无任何打新/mint 预告）, @DuneFennec（空账号，0 推文、0 简介、1 关注，无法判断为项目官号）, @amiasmg（QED Investors 合伙人个人号，风投人士非项目官号）, @BitcoinPuppets（2022 年老牌 NFT 社区，已发行上线，非极早期打新）, @QEDInvestors（风投机构官号，非打新项目、无 mint/预售预告）, @Bakxys（LayerZero 高管个人号，非项目官号，无打新预告）, @blakecduncan（Alchemy 员工个人号，内容为行业观察，非项目官号）, @LoopScale（已上线成熟借贷协议，36k 粉、产品运行中，非极早期）, @HalseyHuth（个人号，Moonpay/PayBox 建设者，非项目官号，无打新预告）, @PayBox（已上线多平台 AI 钱包产品，45k 粉，非极早期新项目）, @flarememecoins（Flare meme 币核查/分析工具号，非项目官号，无自建打新可参与）, @newonpolsia（Polsia 平台播报新用户内容的官号，tweets 49 万+，早已成熟运营）, @omniriskio（AI 加密风险情报分析号，属数据工具非项目打新）, @ryanzarick（LayerZero 联创 CTO 个人号，项目已上线(ATLAS/Zero live)非极早期）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2815)：ufNext=1533, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
