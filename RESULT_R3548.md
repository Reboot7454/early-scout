# RESULT R3548

- 时间：2026-12-27 04:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.374 -> 113.37 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 779 -> 829 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=36 nonNft=34 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2985648)

## 新收录 (1 张)

- solanaminertech｜Solana Testnet Miner｜@solanaminertech｜挖矿｜focus:false｜links.x=https://x.com/solanaminertech｜极早期 Solana 测试网挖矿项目官方账号（仅 8 条推、3 个关注），测试版挖矿现已开放且仍可参与，符合极早期且可参与两条收录要求。

## 观察 / 拒绝

- watch (2): @phasmdotfun（该账号是极早期项目官号（12-26 新建、bio 已定位 Phasm），但时间线有 0 条推文，未见任何预告或参与入口；应先列入 watch，待官号发声后再重新判断。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 支持的极早期模块化代币发射台官号，测试网已全面开放，可用 DOGE 发币并交易，仍可参与。）
- reject (31): @Hashbergers（个人交易/叙事类KOL，仅发市场评论，无项目官号属性与任何打新预告。）, @0xLurpis（个人KOL，以泛AI与行业长评为主，并非项目官方账号，且无参与入口。）, @NFTNovaHQ（该账号是 NFT 抽奖与互推、社区管理（CM）类账号，只为他方项目发 GTD 抽奖，不是项目官号。）, @pyopyopyo410（该账号属于 meme 形象 NFT 品牌，当前只有赠送 NFT 的抽奖，没有新 mint 或打新预告；它还不满足极早期账号的硬性条件。）, @DipaWeb3（该账号是 NFT 抽奖与互推类 KOL，主要转发他方 free mint 信息，不是项目官号。）, @KayonNew19（该账号是 NFT 研究/空投（撸毛）类个人号，只转述他人 mint 与邀请链接，不是项目官方账号。）, @Hey_Nahid_（该账号是泛 Web3 内容创作者，推文多为互动内容与任务打卡，既不是项目官号，也没有打新动作。）, @celar_cc（该账号是极早期项目官号，但定位为后量子机密计算基础设施，且没有代币、mint、白名单等参与入口，按规则基础设施不收录。）, @salekper（该账号是个人创始人号，没有原创推文，也没有任何项目预告或参与信息。）, @amiasmg（QED 合伙人个人账号，前财政部官员，无项目或预告发布，不属打新标的。）, @ApexRisingio（$APEX 已发币上线，DEX、借贷、OTC、锁仓和发射台等产品矩阵均已上线，属成熟项目而非极早期。）, @CrawlScan_（代币扫描工具已发行自有代币并开通持有者分级，产品已运营数月，不属极早期，也与 Elysium 无关。）, @QEDInvestors（全球风投机构官方账号，只发布 fintech 行业报告与播客，没有打新或发射项目。）, @Bakxys（LayerZero Labs CBO 个人账号，不是项目官方账号，也没有极早期参与机会。）, @LayerZero_Labs（LayerZero 已经发行 ZRO 并处于成熟运营阶段，官方账号仅发布用财库增持的公告，不是极早期项目。）, @blakecduncan（Alchemy 工程师个人账号，仅分享以太坊基建评论，没有项目官方预告。）, @LoopScale（基于订单簿的借贷协议已经上线多链金库和多个真实资产市场，TVL 与运营成熟，不是极早期打新。）, @HalseyHuth（个人号（MoonPay 员工、PayBox 成员），只发 AI 和 x402 观点，没有项目首发或可参与的早期份额。）, @PayBox（PayBox 是为 AI Agent 提供钱包、卡片的基础设施产品，已在 iOS、Android、Desktop 上线，属于成熟工具，没有可参与的新发行。）, @kleffew94（x402 的共同作者，也是 Coinbase 的前员工，属于个人 KOL 或投资人账号，没有项目官方发行。）, @caleb_banister（LayerZero Labs 联合创始人的个人账号，只发短片和零散内容，没有新项目发行。）, @arilitan（前 LayerZero COO 的个人账号，几乎只转推，没有项目要发行。）, @omniriskio（AI 加密风险情报工具，以内容数据分析为主，属于工具型基础设施，没有可参与的早期发行，且时间线停滞在年中。）, @Debot_Official（成熟的链上交易和跟单工具，有 Web、TG、App 全线产品，已上线运营多年，不属于早期打新。）, @ryanzarick（LayerZero 联合创始人兼 CTO 的个人账号，讨论后量子与 ATLAS、Zero 技术路线，个人号不收。）, @SteakhouseFi（已有的机构级金库和稳定币收益服务已上线多年，而且最新只发产品和提案更新，不属于早期打新。）, @reservoir_xyz（Reservoir 金库产品 Agua Global Carry 已上线四个月，有 10% APY，属于成熟收益协议，没有新发行或份额预售。）, @UltraHardMoney（纯比特币/货币经济学科普内容号，无任何项目、代币或可参与的早期发行，属媒体/KOL号不收。）, @fibonacki（个人Memecoin交易员/KOL吐槽号，无自有项目或发行计划，个人号不收。）, @Avimanyutwt（个人号在stealth mode，推文为AI工具转发与杂谈，无项目名、无官网、无可参与发行。）, @DefinitiveFi（已成熟上线的跨链交易终端（Mobile/heatmap/DCA均上线），属老项目，非极早期可参与打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3549)：ufNext=829, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
