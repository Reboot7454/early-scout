# RESULT R3137

- 时间：2026-12-18 11:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 134.495 -> 134.329 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2048 -> 2098 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=72 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=427, bytes=2923529)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @nftsupply（极早期零推文零关注账号，仅有号名暗示NFT供应主题，无官网与任何参与入口。）, @variance_xyz（官网与「首个 Gambling 2.0 区块链」定位明确且极早期，但零推文、未见参与入口或开盘预告。）, @boboboro_roboto（极早期新号（2026-12创建）但无简介无官网，时间线拉不到内容，无法判定项目定位与可参与性。）, @orisondev（有官网与 OrisonLabs 归属的开发者号，但零推文，未见任何预告或参与方式。）
- reject (30): @petergostev（个人AI研究者账号，发布AI演示与视频，无任何加密项目或代币预告。）, @RiolaAdri58499（中文个人号，推文为红包和封号抱怨，无项目、官网或代币信息。）, @jareddk（Anthropic 联合创始人个人号，内容为AI生物学研究，非加密打新项目。）, @falcosc（消费级AI硬件（耳后AI贴）预售与候补名单，非链上代币或发射台项目。）, @Taitdoe（Cursor/社区 Ambassador 个人号，转发互动助涨，无项目发射或代币信息。）, @ivanidze404（殡葬创业公司个人号，内容为转租广告与AI吐槽，非加密打新。）, @RamsesExchange（已上线多链DEX老项目，非极早期新盘）, @perptools（DEXTools官方perp DEX已上线，非极早期）, @Tokenized99（Pi挖矿KOL推广号，非项目官号）, @crypto_ninjas（新闻媒体号，非项目官号）, @ApyPulsePro（DeFi收益数据追踪媒体号，非项目官号）, @robtmb1（个人KOL/主播号，非项目官号）, @DogiDrc20（2023年老项目已发币，非极早期）, @Bcrypto00（个人KOL号推广meme币，非项目官号）, @faceofsol（个人KOL号，非项目官号）, @DEFADE_（已上线信号扫描工具，非极早期打新）, @0rxbt（个人开发者账号，仅测试AI工作流，非项目官号且无早期打新参与窗口。）, @dumbnamenumbers（个人号，讨论EIP-8182与隐私基础设施，非极早期打新项目。）, @fiveoutofnine（个人艺术家/开发者账号，内容为个人随感与旧NFT，非早期项目官号。）, @punk4464（个人NFT收藏者/Nouns参与者，无新项目发射或可参与额度。）, @tarrence（Cartridge联合创立的个人号，Cartridge为已上线基础设施，无新打新动作。）, @wighawag（个人游戏开发者，Conquest属游戏，按规则游戏不收且非打新官号。）, @weretuna（个人游戏开发者，内容为自制小游戏，按规则游戏与个人号不收。）, @peripheralist（个人号，涉及Juicebox/PeelDAO等旧项目与合作，无新发项目参与窗口。）, @w1nt3r_eth（BasePaint已上线老项目，个人号讨论旧项目，非极早期打新。）, @ponderware（@codelawless 已于2026年6月上线，属已发币/老项目，非极早期打新。）, @Hashlipsnft（2021 年起的老牌艺术家/教育号，World of Dias 为长期世界观创作，非早期可参与打新。）, @cruelhandeth（个人创始人号（Sentry/Ink），发言为生态基金与观点输出，非项目官号打新。）, @orenyomtov（安全研究者个人号，内容为漏洞披露与密码学研究，不是可参与打新。）, @raphjaph（个人号，发 Bitcoin/bip322 漏洞与铭文理论，非项目官号亦无发射动作。）
- 404/失效 (1): @0xacme
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3138)：ufNext=2098, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
