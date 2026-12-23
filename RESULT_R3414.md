# RESULT R3414

- 时间：2026-12-24 06:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.588 -> 115.585 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 313 -> 363 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=105 nonNft=102 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=385, bytes=2925890)

## 新收录 (1 张)

- qsealnft｜Qseal｜@qsealnft｜打新｜focus:false｜links.x=https://x.com/qsealnft｜官号极新（tw=9、fwing=2、建号今日），bio 挂 Solana pump CA，后量子 NFT 防钓鱼工具今日上线，属极早期仍可参与的项目。

## 观察 / 拒绝

- watch (2): @3f_xyz（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布 RWA 杠杆协议上线 Base 并开放 whitelist 申请，仍可参与，属极早期项目。）, @cournotprotocol（AI 原生预言机项目、YZi Labs 背书且官号活跃（BNB Chain/Base 生态），但官号未见任何代币/白名单/mint 或参与入口公告，目前无可执行动作，列观察。）
- reject (31): @ValloAmerica（该账号是个人开发者号，仅发布自建 NFT 行情工具的公测进度与教学，没有代币发行或打新预告。）, @cryptonft00（该账号是个人 NFT 玩家、KOL 号，主要转评他人收藏（@Sector_444），没有自营项目，也没有打新预告。）, @AbyssOfGains（这是链上像素 MMO 游戏，且 $AOG 已在 pump.fun 上线流通，属于规则排除的游戏和已发币项目。）, @spacejellycoin（$JELLY 已发币并已加池、开启 30x boost，属于已上线项目，不符合极早期未开盘要求。）, @BertOnInk（$BERT 与 Inkscriptions 已于 2025 年起运行，属既有 Meme 项目，不是极早期可参与的打新。）, @Madcrypto28（该账号是个人 NFT 艺术家、KOL 号，内容为个人生活与旧收藏作品，没有新项目发行。）, @MetaSamii（该账号是个人博主，持续发 RollerCoin 返佣链接与玩法攻略，不是项目官号。）, @ApuSabiha（该账号是个人 Web3 内容创作者，推文多为带 #ad 的合作推广，没有项目发行。）, @Rich_Salt（该账号是个人交易者，以转发为主，仅贴他人 Meme 合约，不是项目官方号。）, @RyuStudioHQ（该账号是 Web3 游戏工作室账号，近期内容为 X 算法、解封教程等运营帖，没有代币发行或打新安排。）, @obscuravpn（成熟隐私 VPN 产品官号，非极早期打新或发射项目，无 mint/预售参与窗口。）, @DAMM_Capital（量化 DeFi 资管机构，已接入 Morpho 前端，非极早期新盘，无 mint/预售。）, @amiasmg（QED 投资人个人号，非项目官号，无打新或发射信息。）, @Testnetly（测试网导航聚合平台，内容为 testnet 指南，非极早期发射项目。）, @ZKGraph（zkGraph 已上线 Solana/Starknet 且已发币，非极早期可参与打新。）, @DongBnb（Meme 交易员/KOL 个人号，非项目官号，无新盘发射。）, @nadoHQ（Nado 永续/借贷交易所已正式运营并办交易赛，非极早期打新窗口。）, @retoswap（Monero P2P DEX 已运营多年，非极早期项目，无 mint/预售。）, @SteakhouseFi（机构级 DeFi 金库/顾问，已运营多年，非极早期打新项目。）, @QEDInvestors（老牌 fintech 风投机构，非加密打新项目，官号非极早期。）, @tydroHQ（Tydro 为已上线借贷协议，$1B TVL 并接入 Kraken Pro，属成熟 DeFi 基础设施非极早期打新。）, @mailcow_email（开源邮件服务器项目，与加密打新无关。）, @DenariaFinance（Denaria 永续交易 App 已上线运营多轮活动，非极早期打新项目，无新代币首发。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官方打新号。）, @revertfinance（Revert 为 2021 年老牌 LP 分析与借贷平台，属成熟基础设施非极早期打新。）, @LayerZero_Labs（LayerZero Labs 官方号但属成熟大项目（ZRO 已上线），不属极早期打新。）, @blakecduncan（Alchemy 工程师个人号，非项目官方打新号。）, @antseed（Antseed 已有 ANTS 代币与 AIP-7 治理提案、1.4 万粉，属已在运行成熟协议非极早期打新。）, @LoopScale（Loopscale 已是成熟运营中的 Solana 信贷/借贷协议（多链扩张、与 Figure/HastraFi 的 SMB 金库均已上线），不是极早期仍可参与的打新项目。）, @HalseyHuth（0xHalsey.eth 为个人账号（Moonpay/Paybox 员工、生态游说 KOL），非项目官方推特，无打新发售行为。）, @meatmetac（内容为转述 Meta Muse / $META（上市公司产品与相关代币）的新闻、数字与 meme 解读，是资讯/KOL 号而非极早期项目官号，也无自身 mint 或白名单。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3415)：ufNext=363, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
