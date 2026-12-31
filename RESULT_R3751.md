# RESULT R3751

- 时间：2026-12-31 12:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.676 -> 108.674 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1578 -> 1628 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=36 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=408, bytes=3014708)

## 新收录 (1 张)

- wremperor｜ONRUSH｜@Wremperor｜台子/Meme｜focus:false｜links.x=https://x.com/Wremperor｜该账号是 @Onrushfun 在建项目的官号，发了 ONRUSH「启航」长文，宣布一个面向后量子、仅限抗量子钱包交易的 PvE 发射台，从内盘起步；账号极早期（11 粉、5 推、9 fwing），且仍可参与，符合两条收录门槛，归入「台子/Meme」。

## 观察 / 拒绝

- watch (4): @degenscenes（这是一个第三方的 NFT 早期挖掘和汇总号，它自己发布 ALAN（ink，mint 细节 TBA）、LowCostPunks 免费 mint 等线索；但这些项目本身尚未有官号时间点，因此只列为观察名单，不建新卡，后续回看对应项目官号。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上基于 Uniswap v4 的极早期发币/交易台子，官号仍在扩张且创作者可参与，符合台子收录。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Pre-TGE 阶段，官号开放 Season 1 空投且仍可参与，TGE 定于 2027 Q1，符合极早期可参与。）, @syntral_（AI agent目录已上线，非加密打新/发射台，无代币或mint预告）
- reject (29): @arminbuilds（OpenAI/Grove 员工的个人账号，日常分享与该员工的个人经历，非加密项目官号，也无任何发行或参与的预告。）, @ryanfoutty（Perplexity VP 个人账号，内容为产品演示与个人生活，非项目官号。）, @CoachingTies（这是美国大学橄榄球教练人脉数据库的 SaaS 服务，与加密无关，也没有代币或 mint。）, @farmingdotfun（Farming.fun 是链上农场 MMO 游戏，官号自己说明没有代币、没有空投；游戏类本来就不收录。）, @airdropfamer_（空投研究类 KOL 账号，只做内容解读与推广，本身没有发行或参与入口。）, @TheBlackZedef（NFT 收藏和晒图账号，参与 meme 比赛和展示其他项目，没有自己项目官方的发行预告。）, @Theendin_（个人分析号和 KOL 号，主要做推广帖（@prophubpro 抽奖）和 Heddle 风险长文解读，并非项目自身官号。）, @prophubpro（预测市场 Prop Firm 需要支付挑战报名费并使用平台资金，不是代币或 NFT 的极早期发行，也没有 mint 或预售入口，因此不符合打新门槛。）, @leftclickbuynft（资深 NFT 艺术家个人号，发帖为作品与 GM 日常，无打新/发射预告，非极早期项目。）, @232（个人生活/闲聊号，无项目定位与发射线索，属个人号。）, @Treggs6（个人号（Seedplex 员工/布道者），内容是观点与 Launch to Seed 讨论，非项目官号、无明确参与入口。）, @Kascade_Network（区块链基础设施（后量子 L1）项目，官号仅 1 条原创介绍，不属打新/仍可参与机会，基础设施不收。）, @newgodev（个人 Web3 安全研究员/开源开发者账号，内容为工具开源与安全研究，无项目打新或参与机会。）, @0xjerrrry（交易员/KOL 个人号，内容为 X Layer 链上土狗点评，属个人号，不建项目卡。）, @zksecurityXYZ（密码学安全审计公司账号，内容为审计/AI 安全/研究工具，属服务/基础设施，无打新机会。）, @hashdex（老牌加密资产管理/ETF 发行机构，账号成熟且有正式产品，非极早期打新项目。）, @0xTugg（个人开发者号，仅零散提及pair.fund，无官号预告或可参与打新动作）, @noir_wallet（隐私钱包已上线v2.3.2并有Ledger集成，属已发币/成熟产品，非极早期打新）, @AnubisLayer1（主网已于4月上线并运营九个月，属已上线老项目，非极早期）, @ZeroScanNet（LayerZero Zero链区块浏览器，属基础设施工具，非打新项目）, @longbowlend（Robinhood Chain借贷协议已上线运营，属成熟DeFi，非极早期打新）, @S_L_V_R_FUN（SLVR已挖矿发币并有回购销毁与质押，属已发币老项目）, @mfanyu17（个人KOL行情分析号，非项目官号）, @boring616888（个人交易员号，内容为OKX比赛与日常，非项目官号）, @maru_49940（个人交易员号，内容为OKX活动与感悟，非项目官号）, @0xweiqigaoshou（个人交易KOL号，只发复盘和情绪感悟，没有项目官号，也没有任何可参与的发射或预售。）, @V5000dw（个人交易者，推文是OKX交易赛感想和口语短句，不是项目官号，没有可参与的一级机会。）, @EMPEROR158519（属于 TapeOut 的社区成员或大使，并非官号，仅为 TapeTape 应用做推广，没有 mint 或预售信息。）, @Fantoumi（这是 Shibu 的艺术家和老项目号：$SHIBU 已发行，并有手续费分成；最新内容只是 DogeOS dapp 的常规开发更新，不属于极早期打新。）
- 404/失效 (4): @https, @TokyoAfterglow_, @DivoraAgent, @DELTAXLayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3752)：ufNext=1628, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
