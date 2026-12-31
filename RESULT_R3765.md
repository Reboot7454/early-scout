# RESULT R3765

- 时间：2026-12-31 19:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.499 -> 108.495 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2278 -> 2328 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2995902)

## 新收录 (3 张)

- mythbtc｜SATPAD (Myth BTC)｜@mythbtc｜台子/Meme｜focus:false｜links.x=https://x.com/mythbtc｜官号今日上线 SATPAD 发射台：所有新币同时是 BRC-20、以 BTC 计价、可 1:1 跨链，launches 已开放且 premint 链接在推文中，属极早期仍可参与的发射台。
- aggatedotcash｜AGGATE｜@Aggatedotcash｜打新｜focus:false｜links.x=https://x.com/Aggatedotcash｜AGGATE 自有官号，12-31 刚建立（fol 5、tw 8），推文说明已上线 6 链 swap 聚合器（无托管、路由不可变、协议费 0），属极早期仍可参与的项目。
- prismprotocolhq｜PRISM｜@prismprotocolhq｜台子/Meme｜focus:false｜links.x=https://x.com/prismprotocolhq｜官号极早期（今日主网启动 Launchpad）且任何人可发币并交易，属新开台子仍可参与。

## 观察 / 拒绝

- watch (1): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自办 PRE-TGE 空投 Season 1 仍开放参与，TGE 在 Q1 2027，属极早期可参与。）
- reject (30): @EliasAMurphy（个人占坑号，简介自述仅用于防冒充并已迁移，时间线 0 条推文，无任何项目或可参与活动。）, @PaXiniTech（$PAXINI 已在 X Layer 发币上线（推文给出 CA），且主体为人形机器人/触觉传感硬件公司，属已上线实体项目，不属极早期打新。）, @x098KIT（个人 NFT 玩家号，推文为抽奖送 $10 与「I'M BACK」口号，无项目官号预告或可参与发射。）, @0xNakel（个人 NFT KOL / collab manager，推文是替第三方 @broodznft 发 GTD/FCFS 名单，非项目自有官号预售。）, @cocohearts（个人 AI 研究者账号，推文讨论 AI 工作流与转发链接，无加密项目、无代币或预售预告。）, @0xnag1（个人 KOL（Chibbywrld 创意总监），内容为行情讨论、Claude Pro 抽奖与转发，非项目自有打新官号。）, @spark888（个人中文 KOL/评论号，内容为盘面吐槽与交易所合规科普，无项目官号预告或可参与发射。）, @Franky7（个人交易者/KOL，推文为体育、AI 段子与第三方活动转发，无自有项目或早期参与窗口。）, @greg0046（仅转发 Monad 生态新闻汇总，属资讯媒体号，非项目官号，无打新机会。）, @Treggs6（个人/KOL 号，只是评论 Launch to Seed 机制并转发他人项目，非任一项目官号。）, @StarknetBro（Starknet 社区meme/信念账号，仅发“Important”“Diamond hands”等图片口号，无项目或发行。）, @StarkMoustache（$STACHE 已于 10 月上线交易（82 天老盘），属已发币 meme，非极早期。）, @antseed（AI 推理网络已主网运行、$ANTS 质押与 AIP-8 上线，属已发行老项目。）, @DefinitiveFi（跨链高级订单平台，已接入 14+ 链并被 OpenSea/Matcha 等采用，属成熟项目。）, @noir_wallet（隐私钱包产品已反复发版上线（v2.3.2）并办开发者黑客松，属基础设施无打新机会。）, @repponet（$REPPO 已在流通并与 EVAL 做回购销毁、筹备迁链，属已发币项目。）, @nadoHQ（Kraken团队背景的现货/永续交易所已上线运营，属成熟项目非极早期打新。）, @covetrade（Telegram交易机器人已上线多链交易，属成熟工具非极早期打新。）, @kpk_io（链上资产管理机构已运营多年，仅提期权金库coming soon，非极早期打新。）, @StarknetDegenz（社区meme币$DEGENZ已发行交易，属已上线老项目。）, @mfanyu17（个人KOL行情分析号，非项目官号。）, @Quotrons404（ERC-404 NFT系列已在OpenSea交易，属已上线老项目。）, @bitcoin2themars（个人KOL号，发布感悟与TapeOut社区内容，非项目官号。）, @Fantoumi（个人艺术家号，$SHIBU已发行，非极早期项目官号。）, @caissonone（X Layer发射台已上线运营，$ONE已发行，83个代币已发射，非极早期。）, @EMPEROR158519（TapeOut社区成员个人号，发布社区内容与视频，非项目官号。）, @seocounseling（SEO 顾问个人号，内容都是 WordPress、SEO 圈子争执，没有任何加密项目、代币或打新线索）, @Chinedux8ia（这是个人账号，内容以尼日利亚本地生活、地域和财富话题为主；虽在简介提到 crypto，但没有项目官方账号行为，也没有任何 mint 或预售预告）, @xing8047（这是 TapeOut 生态中的个人 KOL，并非项目官方账号；推文都是个人观点和站台内容，没有具体新项目或开盘线索）, @zakk_okx（OKX 团队员工个人号，宣传 X Layer、OKX Wallet 等成熟产品动向和抗量子进展，不属于极早期、仍可参与的独立项目）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3766)：ufNext=2328, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
