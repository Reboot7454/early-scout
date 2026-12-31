# RESULT R3753

- 时间：2026-12-31 13:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.66 -> 108.651 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1678 -> 1728 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=content_filter) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=3012538)

## 新收录 (2 张)

- soreyarun｜Soreya｜@soreyarun｜打新｜focus:false｜links.x=https://x.com/soreyarun｜极早期官号(18推/59粉)，X Layer上GPU租赁+AI链上读取产品，官网与产品已上线可参与。
- xlayerdelta｜DELTA｜@XLayerDELTA｜打新｜focus:false｜links.x=https://x.com/XLayerDELTA｜12-31 新建的 X Layer 极早期官号（仅 92 关注），$DELTA 发射台已开放、800M 在联合曲线上可直接参与，属极早期可参与打新。

## 观察 / 拒绝

- watch (4): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上的极早期代币发射台官号（关注 572、外部关注仅 6、创建于 2026-11），发射与交易功能已开放、仍可参与建池发行。）, @luciaprotocol（营销协议已进入 Airdrop Season 1、TGE 排在 2027Q1，但项目自 2022 年运行且已有融资谈判，非极早期，暂列观察。）, @syntral_（极早期官号（48 关注）已上线 AI 代理目录并有产品更新，但暂无代币、空投或 mint 线索，先列观察待验证参与方式。）, @EMPEROR158519（TapeOut 生态社区成员/内容创作者，非项目官号，无自身 mint 或预售预告。）
- reject (28): @mimboai（AI 幽默机器人内容号，无代币/发射/参与入口，非打新项目。）, @RAIZ_75（纯转推号，无官号原创内容，无项目预告。）, @seenaNFT（像素艺术家个人号，推广他人NFT项目，非项目官号。）, @thenrthfox（纯转推号，无原创内容，个人艺术家号。）, @hiiinternet（个人账号，AI招聘相关，非加密打新项目。）, @BitImmortal（加密KOL/YouTube内容号，非项目官号。）, @olamhi006（个人Web3学习者账号，无项目官号与参与入口。）, @MatthewSchrager（个人金融/交易从业者账号，非加密打新项目。）, @0xKNL__（个人KOL账号，无推文内容，非项目官号。）, @Kascade_Network（极早期 L1 基础设施号，13 条推文仅 1 条原创路线图介绍，无 mint、空投或测试网参与入口，按基础设施暂不收录。）, @Treggs6（个人 KOL 号（自述 Making Tokens Make Sense @Seedplex_io），内容为观点与 Launch to Seed 推广，非项目官方号。）, @newgodev（个人 Web3 安全研究员号，内容为开源工具与审计日常，无项目发行或参与入口。）, @zksecurityXYZ（加密安全审计与研究会司账号，发布 zkao、VLean 等研究成果，无代币、mint 或打新入口。）, @noir_wallet（隐私钱包产品已上线并推送 v2.3.2 版本，属已上线产品更新，无 mint、代币发行或空投入口。）, @0xTugg（个人工程师账号，仅零星提及 @pairdotfund，无该项目的官方 mint、空投或时间点信息。）, @AnubisLayer1（Anubis Chain 主网 2026 年 4 月已上线，累计 2.89 亿笔交易并列出 $360M DEX 量，属成熟 L1 老项目，非极早期可参与。）, @ZeroScanNet（ZeroScan 是 LayerZero Zero 链的社区区块浏览器/质押数据工具，属基础设施而非可参与打新项目。）, @mfanyu17（个人行情分析 KOL，只发 BTC/SOL/ZEC 观点，无项目官方号、无可参与的早期发行。）, @boring616888（个人交易者账号，晒 OKX 交易赛与生活，无项目官号与早期发行信息。）, @maru_49940（个人交易者 KOL，只发生活与 OKX 活动内容，非项目官方号。）, @0xweiqigaoshou（个人交易/alpha KOL，纯观点与交易记录，无项目官号与可参与发行。）, @V5000dw（个人交易者账号，晒 OKX 交易赛与喊单，无项目官号与早期发行。）, @LibertySwapFi（Liberty Swap 已是 PulseChain 上成熟 DEX 并发行 $PCOCK，属老项目非极早期，$FUN 只是既有代币预告。）, @yanzhimin1987（个人思想/AI 观察写作号，非项目官号，无可参与的早期项目。）, @Fantoumi（Shibu Doge Puppets 艺术家个人号，$SHIBU 已发行且非可参与打新，Shibu World 只是已有项目 dapp 进展。）, @And116633（政治时评类个人号，无任何加密项目或打新预告，非项目官号。）, @redemptionarcc（个人交易/KOL 号，仅讨论已上线 Solana meme 币，非项目官号。）, @Bijon_BB（内容创作者/KOL 个人号，仅行情与活动复盘，无项目官号或打新预告。）
- 404/失效 (3): @https, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3754)：ufNext=1728, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
