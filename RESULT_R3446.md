# RESULT R3446

- 时间：2026-12-25 00:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.045 -> 115.044 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1913 -> 1963 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=420, bytes=2981359)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @TheWaveaArt（账号已有自有系列 RhNarks 并在 OpenSea 发售，目前只是在帖子里口头提到将推出以 GTA 为灵感的新系列，且没有给出 mint 入口；因此暂时列入观察，不建卡。）, @Agent4978（自有 Sapiens 的 1000 个免费 mint 已在 12/24 售罄，并已在 OpenSea 开启交易，当前没有新的可参与阶段，先列入观察，等待后续批次。）
- reject (32): @SnsorXbt（这是个人品牌兼社群管理员（CM）账号，只转发 @bonkiezINK、@AlienatedRH 等他人项目的抽奖和获得保证名额（GTD）机会，并非项目官方账号。）, @dark_jesuss（这是个人数字艺术家账号，推文内容为参与 @BlowFlyHQ、@Hamieverse 等他人项目的创作与庆祝，没有自有发射或参与入口。）, @Degen__BTC（这是个人交易账号，只有一条原创推文在推广用 Maestro 机器人交易 $Arc，没有项目发射或参与入口。）, @Piworldonbase（Pi World 的官方代币和游戏在 12/25 已正式上线并开始交易，因此不属于仍可参与的极早期阶段，而且它是游戏类项目。）, @mythbtc（这是 BTC、BRC-20 领域的个人 KOL 账号，内容涉及行情观点和第三方项目推广，没有自有发射或参与入口。）, @GerardGamba（这是个人 KOL 账号，推文只讨论 Solana 上的第三方 pump 代币和 AI 游戏平台，并不是项目官方账号。）, @Jackisnotinabox（这是 @inkonchain、@nadoHQ 员工的个人账号，内容为个人交易和第三方游戏的测试体验，并不是某个新项目的官方发射账号。）, @stehendie（这是个人交易晒仓账号，内容为持仓收益和 meme 币观点，没有项目发射或参与入口。）, @clanker_world（Clanker 已是成熟发射台老项目（累计发币超150万枚、2024年开号），非极早期且无新发射可参与。）, @amiasmg（QED 合伙人个人号，内容为金融科技/VC 观点，无任何项目发行或打新预告。）, @transparency（0推0粉、无简介无官网的空号，无任何可核验的项目或参与路径。）, @QEDInvestors（老牌 fintech VC 机构号，内容为行业报告与投资观点，不是打新项目。）, @EtchytheAlpaca（Etchy 吉祥物 Meme 币已于10月上线（BTC Runes/Etchy），现为已发币的日常喊单号，非极早期仍可参与。）, @zodl_app（Zcash 官方移动钱包，产品成熟并持续发版本更新，属已上线基础设施而非打新。）, @Bakxys（LayerZero 首席商务官个人号，仅转推与行业观点，无新项目发行或打新预告。）, @LayerZero_Labs（LayerZero Labs 官方财库/公告号，$ZRO 早已上线，属成熟大项目，非极早期打新。）, @blakecduncan（Alchemy 工程师个人号，内容为公链与 AI 技术评论，无项目发行或打新预告。）, @kaepora（密码学者个人号，内容为审计评论与个人博客/小游戏，无任何打新或发射预告。）, @LoopScale（Solana 借贷协议已上线并成熟运营，非极早期，无 mint、预售或白名单入口。）, @HalseyHuth（个人 KOL 与技术账号，属于个人号，只发行业评论，不满足项目官号这一必要条件。）, @commonwarexyz（区块链底层密码学与共识组件团队，属基础设施，无代币发行或预售。）, @PayBox（AI Agent 钱包支付产品已全平台上线，属工具、基础设施，无 mint 或预售入口。）, @kleffew94（x402 作者的个人账号，属于个人号；只发观点和转推，没有项目发行信息。）, @caleb_banister（LayerZero Labs 联合创始人的个人账号，仅有个别短评，没有项目或发行信息。）, @Dialectic_Group（加密投资机构官方账号，DeFi Bench 是已上线活动，不涉及项目发行或预售。）, @arilitan（前 LayerZero Labs COO 的个人账号，推文极少，没有项目发行或参与入口。）, @hryhorii77（开发者的个人账号，用来推广其 Base 产品 afterbook，产品已可交易，无 mint 或预售。）, @PairSync（配对交易统计数据 API 工具，属数据、行情工具，无代币发行，也不进入 Tape、电路分类。）, @omniriskio（仅发布市场风险观点，无官方代币、铸造或预售预告，非极早期打新项目。）, @RGBMap_（RGB 资产开放注册协议，仅技术科普与协议更新，无代币、mint 或预售，属基础设施非打新。）, @kaleidoswap（比特币层兑换钱包，扩展1.0已上线开源，产品已落地且无代币、mint 或预售预告。）, @Etch（英国软件设计公司账号，推文为 web 开发会议与产品，与加密及同名 Etchy 项目无关。）
- 404/失效 (2): @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3447)：ufNext=1963, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
