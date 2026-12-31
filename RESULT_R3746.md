# RESULT R3746

- 时间：2026-12-31 09:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.711 -> 108.705 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1328 -> 1378 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=3018666)

## 新收录 (1 张)

- oryn-io｜ORYN｜@oryn_io｜打新｜focus:false｜links.x=https://x.com/oryn_io｜Base 上极早期代币化资产情报项目官号，产品刚上线且活跃更新，仍处早期可参与。

## 观察 / 拒绝

- watch (2): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号仍处于极早期（关注 535，近期才创建），在 X Layer 上提供发射台和交易终端，任何人都可一键发币且已上线、可参与）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号仍在提前期：Pre-TGE 空投 Season 1 仍在进行、封闭测试开放报名、TGE 尚未发生，可以参与）
- reject (31): @Bullishboyx（个人 NFT 抽奖/营销号，非项目官方账号，仅转述他人项目，无自有发射线索。）, @farmingdotfun（Farming.fun 为 MMO 游戏，自称无代币无空投，属游戏类不收。）, @airdropfamer_（加密内容创作者/KOL 个人号，研究发帖为主，无自有项目或发射。）, @TheBlackZedef（个人 NFT 收藏/晒图号，内容为他人项目持仓与参赛，非项目官号。）, @Theendin_（个人分析/KOL 号，替 @prophubpro 做抽奖并写新币评测，无自有项目。）, @prophubpro（已上线的 Polymarket 预测市场 prop firm，收费挑战模式，无代币/空投/铸造，非极早期打新。）, @degenscenes（第三方 NFT alpha 聚合/KOL 号，只播报他人项目 mint 信息，非项目官号。）, @zacodil（个人技术研究号（前 NEAR 核心），推文为 Bittensor 被黑事件分析，非项目官号。）, @arminbuilds（个人号（OpenAI 员工），推文与加密打新无关。）, @Treggs6（个人号，主要发布个人观点和其他项目的转发推广，并非项目官方账号，也没有可参与的早期机会）, @amiasmg（QED 合伙人个人帐号，主要发布行业观点，没有项目官方信息或早期参与机会）, @prismprotocolhq（官号自述主网已上线、原生代币 PRISM 已用于支付，早已进入运行状态，并非尚未开盘的极早期打新）, @QEDInvestors（风投机构的官网内容账号，主要发布行业研报，没有可参与的项目或代币机会）, @AtlasPool_io（正在运营的 BTC 单独挖矿矿池服务，没有代币、空投或尚未开盘的早期参与机会，属于基础设施服务）, @Bakxys（LayerZero 高管的个人帐号，主要发布观点，并转发 ATLAS 相关动态；旧项目也早已上线）, @LayerZero_Labs（成熟项目 LayerZero 官方帐号，ZRO 已上线流通；近期仅在披露自有代币的增持情况，没有打新机会）, @blakecduncan（Alchemy 工程师个人帐号，主要发布技术观点和以太坊生态评论，并非项目官方发布渠道）, @LoopScale（已上线的链上借贷信用市场，多市场稳定运行，属成熟DeFi非极早期打新，无mint/预售参与点。）, @HalseyHuth（个人号（Moonpay/PayBox成员、x402生态KOL），非项目官方推特，无自身发行活动。）, @PayBox（产品已全平台上线（iOS/Android/Desktop/Web）的AI agent钱包与卡服务，非极早期打新，无token/mint活动。）, @newgodev（个人号，Web3安全研究者/开源工具作者，非项目官方推特，无打新参与点。）, @kleffew94（个人号（x402合著者、前Coinbase AI GTM），非项目官方推特，无自身发行。）, @caleb_banister（个人号，LayerZero Labs联合创始人，非项目官方推特，无早期参与机会。）, @arilitan（个人号（前LayerZero COO），推文极少，无项目发行或参与信息。）, @zksecurityXYZ（加密安全审计与研发公司（ZKP/MPC/FHE），属服务/基础设施，非极早期打新，无mint或代币活动。）, @0xTugg（个人号（pair.fund工程师），非项目官方推特，内容为日常与社区互动，无发行活动。）, @syntral_（AI agent目录工具，产品已上线live，属工具/基础设施类，无代币、mint或预售活动，不符合打新收录。）, @AnubisLayer1（Anubis Chain 主网已于 4 月上线并运行近 9 个月（289M+ 交易、100+ 链），属已上线成熟项目，无 mint/预售或白名单可参与，不符合极早期新收录窗口。）, @omniriskio（AI 链上风险情报/数据看板类工具号，推文停在 6 月且只有认知型长文案，无 mint、预售、白名单或可参与环节，属基础设施/数据产品不收。）, @ZeroScanNet（为 LayerZero 的 Zero 链做社区浏览器/质押与批量转账工具，产品已上线运行，无 mint、预售或白名单，仅数据工具类账号。）, @mboilyETH（个人艺术家账号（Bitcoin 生成艺术 DMT-CENT），非项目官方号；相关 NFT 拍卖已于 11 月结束，无新 mint/预售钟点或开放参与入口。）
- 404/失效 (3): @marygooneratne, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3747)：ufNext=1378, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
