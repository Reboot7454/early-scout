# RESULT R3471

- 时间：2026-12-25 14:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.73 -> 114.73 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 46 -> 96 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=32 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=424, bytes=2993705)

## 新收录 (2 张)

- bunniesonink｜INK Bunnies｜@BunniesonINK｜打新｜focus:false｜links.x=https://x.com/BunniesonINK｜该官号极早期（12-8 建号、6 条推文、6 关注），宣布 5555 只 INK Bunnies 在 Ink 链通过 OpenSea 免费铸造，今日开铸，仍可参与。
- neuronballfun｜neuronball｜@neuronballfun｜台子/Meme｜focus:false｜links.x=https://x.com/neuronballfun｜官号当日新建即公布 $neuronball 上线，由神经元读图驱动回购燃烧，极早期且仍可参与

## 观察 / 拒绝

- watch (1): @YokaiCapital（Solana Classic 链方创始人号，仅发开发进度与服务器维护，无 mint/预售/白名单等参与入口，尚不属极早期可参与标的）
- reject (31): @disastradotfun（该账号是 AI 真伪与测谎工具的产品号，已运营 4 个月、发布 103 条推文，无代币、mint 或预售参与点，属于工具/基础设施，不属于打新。）, @samspike_（该账号是个人号（termiteworks 联合创始人），讨论 AI、人文、艺术，没有项目发行或 mint 信息。）, @AnikiCrypto（该账号是日语区加密 KOL 个人号，发布每日 LP、定投打卡内容，不是项目方，没有新发行。）, @0xbiswasweb3（该账号是链上研究员型 KOL，发布 Ink 生态分析与研报内容，属于媒体或 KOL 号，不是项目官号。）, @iqramband（该账号是个人号（Venmo、JellyJelly 联合创始人），推文围绕捐款与观点，不是新项目官号，也没有 mint 或预售。）, @BertOnInk（$BERT 已发币并上线交易（推文多提到 pump、拍卖、二级行情），属于已上线老项目，不属于极早期打新。）, @Moddtcclure（该账号是 Sixth Sense Labs 创始人号，$SENSE 已存在且已销毁代币，属于 DePIN 老项目，不是极早期打新。）, @HoneySlop（该账号是艺术家个人号，其 RektInk 已是 Ink 链首个 NFT，并已上线交易；还提到了代币化的空投，属于已上线项目，不属于极早期。）, @PlayInkfront（该账号极早期（12-24 建号、7 条推文、19 关注），但它是 Ink 链上的链上策略游戏，并且已上线 Preseason，属于游戏类排除，也没有代币或 mint。）, @launch（2010 年的老牌创业孵化器，仅招募 Angel University 学员，无代币、无 mint，非极早期打新）, @clanker_world（已成熟的 Base 发射台（累计发币 150 万+），属老项目，非极早期且无新开盘窗口）, @zodl_app（Zcash 系成熟移动钱包官号（3.24 已发布），属基础设施类，非打新项目）, @ASTX_World（交易平台的行情快讯搬运号，全部为鲸鱼/ETF 简报，无 mint、预售或代币首发线索）, @kaepora（密码学者个人账号，内容为论文解读、审计与科普评论，不是项目官方账号）, @commonwarexyz（Rust 区块链基础库官号，推文均为纯链接，属基础设施，非极早期打新）, @Dialectic_Group（老牌加密风投机构，推文为 DeFi Bench 模型的研报内容，无代币发行或早期参与窗口）, @hryhorii77（个人账号；并且 afterbook 已在 Base 运营上线，属个人号加已上线产品，并非极早期发行）, @PairSync（股票与加密配对交易数据 API 服务，属数据基础设施，无代币发行或参与窗口）, @Eric17_ETH（散户用 clanker 批量命令发 Elysium 代币的碎号，非项目官方号，垃圾刷屏）, @TransientLabs（2021 年老牌 NFT 创作平台，推文为 Splits/For You 等功能更新，非极早期未开盘项目）, @Rocket_Swap_（2023 年已上线的 DEX，推文为 Range Limit、Activity 等功能营销，无早期参与机会）, @Cokobar（伦敦演出/活动票务推广号，2009 年建号，与加密打新完全无关）, @ai2humannetwork（Base 上代币已上线四五个月，属已发币的基础设施/验证层项目，非极早期）, @ibrahimopl（个人 KOL 号，日常推广 TapeOut/alphaX 等第三方项目，非项目官方推特）, @natgmi（DMT-NAT 已在以太坊合约部署并在矿池流通，属已上线项目而非极早期）, @Avimanyutwt（个人号，bio 仅称 stealth mode，无项目实体、官网与任何参与方式）, @HODLonAnubis（Anubis 上已流通的 memecoin 社区号（2024 年起已上线），非打新标的）, @EMPEROR158519（TapeOut 社区成员/行情类 KOL，发帖以互评、抽奖、社群留言为主，非项目官号，无打新可参与线索。）, @Courtyard_io（2021 年上线的成熟 NFT 卡牌应用（已大规模运营并绑定支付/寄送），非极早期项新盘项目。）, @justin_debates（纯政治/经济观点个人号，与加密打新、链上发射完全无关。）, @xing8047（中文社区 KOL/游戏拉人头号（烈日王城），属游戏且被硬排除，非打新项目官号。）
- 404/失效 (1): @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3472)：ufNext=96, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
