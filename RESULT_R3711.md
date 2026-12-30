# RESULT R3711

- 时间：2026-12-30 15:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.29 -> 109.282 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 12, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2695 -> 2745 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=453, bytes=3069404)

## 新收录 (1 张)

- pepeforeversol｜Pepe Forever｜@PepeForeverSol｜台子/Meme｜focus:false｜links.x=https://x.com/PepeForeverSol｜该项目官号极早期(tw=3、fwing=2)，12-30 发布的🐸♾️预热推文有1154次浏览、37赞、16转，互动量显著；该项目还未上线，仍可参与，因此按新收录门槛予以收录。

## 观察 / 拒绝

- watch (2): @Treggs6（个人KOL，讨论Launch to Seed代币模式，非项目官号，无自身发行预告。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期LitVM融资基础设施，官号预告主网临近并开放公测，仍可参与。）
- reject (31): @Kieranrivett（该账号是 Side Stage Ventures 联合创始人的个人账号，内容只涉及本地政治与创投日常，没有加密项目打新线索。）, @anthonyzaccaria（该账号是 Linktree 联合创始人兼 Side Stage VC 风险投资人的个人账号，只发布 Linktree 公司动态，并非早期打新项目官号。）, @hdwrightt（该账号是 Side Stage Ventures 投资经理的个人账号，发布 VC 招聘和聚会类内容，并非项目官号。）, @hughes_rhys（该账号是 GV 合伙人的个人账号，内容为 NeurIPS 活动与已被投资公司的宣传，属于个人/机构号，不收录。）, @mkahlbetzer（该账号是 Side Stage VC 合伙人兼 BridgeLane CEO 的个人账号，评论体育与宏观话题，并非加密项目官号。）, @AlexZac（该账号是 Linktree CEO 兼 Side Stage VC 投资人的个人账号，内容均为 Linktree 成长叙事，并非打新项目。）, @bengrabiner（该账号是 Side Stage VC 投资人的个人账号，发布澳洲创投报告与会议见闻，并非项目官号。）, @AlexJRank1n（该账号是 January Capital 投资人的个人账号，近期原创推文为 0 条，全是转推，没有项目官号迹象。）, @benjamin_dunphy（该账号是 January Capital 成员的个人账号，几乎全为转推，并且唯一一条原创推文是在宣传公司报告，不收录。）, @leftclickbuynft（成熟NFT艺术家/收藏号，无新项目或打新预告，属老项目个人号。）, @OnChainGm（已上线多链产品与代币，属成熟基础设施/工具号，非极早期。）, @ssheyii（个人营销KOL，非项目官号，无自身发行。）, @luciaprotocol（已发币并开启空投、TGE定于2027Q1，属已上线项目，非极早期。）, @clanker_world（成熟代币发射平台，已上线多链，非极早期。）, @Karlsen_Labs（已发币$KLS的PoW老项目，节点与AI产品已上线，非极早期。）, @ZeroScanNet（LayerZero Zero链区块浏览器/数据号，属基础设施工具，非打新项目。）, @FX100Perp（永续合约平台已公测多周、交易量巨大，属成熟产品，非极早期。）, @mdadnankabir575（个人挖矿/空投推广号，非项目官号，无自建项目）, @LibertySwapFi（已上线运营的PulseChain DEX，非极早期，且$FUN已定12/31开盘）, @Tokenized99（Pi Network个人挖矿KOL号，非项目官号）, @0xOBSlDlAN（个人加密资讯/宏观快讯号，非项目官号）, @etherfuse（已上线RWA稳定债项目，非极早期）, @Eric0001_ETH（个人号，仅反复调用clanker发币，非项目官号）, @blockpinned（链上数据核查媒体号，非项目官号）, @AndreeDietl（PulseChain个人KOL/持仓喊单号，非项目官号）, @jesusdotpls（PulseChain个人KOL号，非项目官号）, @zerdexmarket（已发币上线并完成主网部署的Solana DeFi项目，非极早期）, @ZeroCool_AI（智能合约审计安全服务商，已服务 Uniswap/Yearn 等成熟项目，属基础设施且非早期，无自主 mint/预售可参与。）, @AstraCoreGlobal（多链钱包/AstraCoreDEX 产品号，2023 年即已运营，仅分发他人白名单销售，钱包属基础设施且非极早期。）, @LayerZWallet（比特币自托管钱包（版本已迭代至 1.6.1），属基础设施产品；仅预告接入 Utexo USDT 且明确无上线日期，非打新。）, @RWAFoundation_（RWA 数据资讯与科普媒体号（3.7 万粉、2.2 万推），仅转发链上数据与 2027 教育计划，无项目首发或可参与白名单。）
- 404/失效 (1): @berkemudi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3712)：ufNext=2745, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
