# RESULT R3129

- 时间：2026-12-18 07:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 131（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 135.919 -> 135.782 | spendUsdEst≈0.1290
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1648 -> 1698 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=23 nonNft=23 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=432, bytes=2927950)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @proteustrade（已有官网与「The quiet side of Solana」定位，但官号 0 推文未发任何预告，官号未说话故暂列观察。）, @Yucagg（Solana 黑客松 MEV 数据分析工具，极早期但无代币、无 mint/白名单，暂列观察。）, @xlayer（账号2014年注册、仅58粉、0推文，仅被第三方 @tapeupio 观察链接提及，官号无任何自述或预告，仅列观察不建卡。）
- reject (24): @PleasePlatforms（AI 待办 App，App Store 已上架多年的消费级产品，无任何代币或链上动作，非加密打新项目。）, @SnsorXbt（个人品牌/CM 账号，仅转述 @AlienatedRH 的 OG/GTD 免费 mint 信息，自身非项目官号。）, @RealCashpig（个人像素艺术创作者/KOL 号，内容为 NFT 赠品抽奖，非极早期项目官方账号。）, @nftsupply（空壳账号：0 推文、9 关注、无官网无定位，无任何可参与信息。）, @wizgamepass（Wiz Khalifa 的 Game Pass 消费级会员产品，已正式上线卖创始会员，无代币/打新动作，按游戏类不收。）, @WithPNL（空壳账号：无简介、0 推文，仅有域名 withpnl.com，无法判断是否为打新项目。）, @Logan_Onchain（个人产品测评/评论 KOL 号，内容为对第三方预 launch 项目的 desk read，非项目官方账号。）, @clipsbyaditi（个人播客剪辑号，发布访谈短视频片段，非项目官方账号，与打新无关。）, @perptools（项目已上线运营一年余，并在 LayerZero Atlas 上线，属成熟永续合约 DEX，非极早期、无可参与打新窗口。）, @MynerBtcMining（MBTC 已在 Solana/Raydium 发币交易，属已上线代币，非极早期；宣传口径（月挖 1-6 BTC、2027 上所）高度可疑。）, @crypto_ninjas（加密新闻媒体号（7.7 万推文），仅做行业新闻与标准解读，非项目方，也无打新事件。）, @DEFADE_（Solana 扫描/信号工具，Signals 与卡片产品已上线两周，属第三方分析台而非可参与打新的极早期项目。）, @ApyPulsePro（DeFi 收益/TVL 数据内容号，定时发布指标解读，无任何发行或可参与打新事件。）, @DogiDrc20（2023 年发行的 Dogecoin DRC-20 代币 DOGI，早已交易并逾 1.1 万持币，属老项目。）, @MigrateFun（migrate.fun 跨链流动性迁移平台已正式运营，PNUT 迁移完成进入领取阶段，非极早期可参与发行。）, @Icebergdotcash（基于 Hyperliquid 的去中心化 prop firm，产品与 $ICE 均已上线并有真实赔付与回购，非极早期打新。）, @yima2026（个人 KOL 号，内容是 TapeOut/BEM 个人观点与推广，不属项目官方，也无打新事件。）, @DocumentingPRL（跟踪 Pearl（¶ PEARL）挖矿数据的第三方粉号，非项目官方，且网络已运行 33 周，非极早期。）, @MaestroBots（2021年成立、5.6万粉的成熟交易机器人，Maestro One 已上线运营，仅在 Elysium 开放交易属接入而非极早期新项目首发。）, @inscribenow_io（2023年起的OG Ordinals发射台，已成规模且长期免平台费，属老项目而非极早期仍可参与的新发射。）, @mempoolsurfer（个人开发者账号（boop.it 联合创始人），虽发布 starknet 编译器 hyperdrive，但属个人号且为工具非打新发行。）, @leoneda2009（个人KOL账号，主要转发 TapeOut 生态视频内容，无自有项目发行或可参与的铸造安排。）, @xing8047（个人推广号，推游戏拉新返佣（tapegame 充值返40u），属个人与游戏推广，不在收录范围。）, @EMPEROR158519（个人「Crypto Analysts」号转述 TapeOut/BEM 社区动态，非项目官号，也无官号确认的可参与铸造或开盘。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3130)：ufNext=1698, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
