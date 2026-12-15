# RESULT R3021

- 时间：2026-12-16 01:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 4、Mentions 3 + 候选复核 66）
- GetXAPI: balance_total 13.025 -> 12.864 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2482 -> 2532 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=28 nonNft=25 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=396, bytes=2838851)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (5): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 它是获得 @DogeOS 背书的极早期可编程代币发射台官方账号，简介写明马上上线，已连续发布预热视频，仍处于测试网可参与阶段，符合极早期官方账号预告收录条件。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 它是 Upbit 关联的 OP Stack 链的官方账号，主网明确尚未上线，测试网持续升级且仍可参与，属于极早期链级机会。）, @Longdotsupply（官号预告 Long 将成 BNB Layer1 首个发射台（coming soon），但 $LONG 已发币并已上线 3 个月，属老项目扩链，不满足极早期。）, @useautonomo（Robinhood Chain 上的 x402 发射台/API 目录官号，但已发币 $AUTONOMO 且开发日志已到第 47 天，不满足极早期。）, @xlayer（零推文零简介，仅被第三方关注链接提及，无法确认极早期官号，列观察。）
- reject (28): @OfficialZeroFi（跨链桥基础设施项目，非打新或发射台，且未见代币发售或可参与入口。）, @ohansay（个人账号，内容为设施机器人见闻，非项目官号。）, @wolfxzen（个人AI研究或观点号，非项目官号，无打新信息。）, @attilablenesi（个人账号，讨论arc与X Android，非项目官号。）, @brechio（个人号，转发或推广FomiesNFT，非项目官方。）, @hedoescrypto（个人KOL账号，带交易所返佣，非项目官号。）, @ZUBENzetss（个人Web3分析师或KOL，多为项目解说，非项目官号。）, @0xpips_（个人账号且仅转推，无原创项目预告。）, @0xZerah（个人meme交易KOL，带收费群，非项目官号。）, @TreasureHeroes（Solana像素游戏项目，代币与游戏均已上线，属游戏且非极早期。）, @QuantumCats（QuantumCats 是 2023 年已在比特币 Ordinals 上完成 mint 的老项目，目前只能通过 Wizard Portal 在二级市场买卖，不属于极早期打新机会。）, @Bitcoin_Punks_（Bitcoin Punks 是 2023 年已铭刻完成的比特币 10k PFP 老合集，现在只剩二级市场交易，没有极早期参与窗口。）, @flarememecoins（该账号是 Flare 链上数据监控类自媒体，只播报 FXRP 金库数据，不是可参与的极早期打新项目。）, @bitcoinshroom（Bitcoin Shrooms 是 2023-2024 年已完成铭刻的 Ordinals 艺术合集，现在只在 Magic Eden 等二级市场交易，不属于极早期项目。）, @hoglet_DAOs（Hoglet 是运行在 Supra 上的 DeFi/AMM 实验性协议，无损抽奖等产品已经上线，但没有代币发行、mint 或极早期参与型窗口。）, @TomatooKingdom（TomatooKingdom 是 2022 年起的多链艺术/NFT 品牌，各 Ordinals、CAT721 合集均已发行并在售，另有周边和出版业务，不属于极早期项目。）, @perptools（PERPTools 是 DEXTools 官方永续 DEX，产品和 LayerZero Atlas 均已正式上线，粉丝数约 5.6 万，属于成熟的基础设施，不是极早期打新机会。）, @upshift_fi（Upshift 是稳定币收益和信贷金库基础设施，产品已在 30+ 链和 Uphold 落地运行，没有早期 mint 或参与型发行窗口。）, @xyz_pingan（中文杂谈/理财 KOL 个人号，内容为股票言论与生活段子，仅带 #tapeout 话题，无项目或打新预告。）, @elenalin01（30k+ 粉越南语市场解读 KOL，内容为项目风险/链上数据点评，属媒体解读号，非项目官号。）, @KLXS1319（个人KOL/玄学内容号，仅提及 #TapeOut #BEM 话题，无项目官号或新盘动作。）, @0xWassie（38k 粉个人 degen 号，内容为挖矿/蹭 mint 与接推广，非项目官方推特。）, @xing8047（个人 tapeout 信徒号，内容为拉人充值游戏分销与聊天感悟，非项目官号。）, @forevermoney_ai（Bittensor TAO 跨链桥与 RWA 项目已上线多月，属已运行基础设施，无新盘或可参与早期额度。）, @DX_VAI_（个人 KOL 号，参与 TapeOut 世界观视频共创，非项目官方推特，无开盘或 mint 动作。）, @EMPEROR158519（个人分析师号，发布 TapeAI/TAI 实验解读并明言 no launch date，非项目官号。）, @Frogtoshi_（2023年老NFT项目创建者个人号，无新mint/预售或极早期参与入口。）, @zh（个人软件工程师账号，非项目官号，无打新/发射台预告。）
- 404/失效 (2): @Grid_Compute, @1
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3022)：ufNext=2532, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
