# RESULT R3781

- 时间：2027-01-01 03:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.198 -> 108.189 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3078 -> 11 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=27 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=398, bytes=3006174)

## 新收录 (2 张)

- fluxurfun｜Fluxur｜@FluxurFun｜台子/Meme｜focus:false｜links.x=https://x.com/FluxurFun｜Solana/Meteora极早期发射台官号，仍可参与，属台子/Meme。
- swapenta｜Swapenta｜@Swapenta｜台子/Meme｜focus:false｜links.x=https://x.com/Swapenta｜官号极早期（tw=25/fwing=13）且自述产品已在 QMS 测试网 V13 上线，demo 已跑通，社区仍可参与测试，符合「官号+极早期+可参与」两条门槛。

## 观察 / 拒绝

- watch (1): @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium生态极早期官号，已部署测试网/黑客松demo，仍可参与。）
- reject (31): @isbaniaz（个人 NFT 抽奖/白名单 KOL 号，非任何项目官号，只转发他人 mint 活动，不构成极早期项目本体。）, @CGX0122（中文个人交易/撸毛记录号，内容为 Variational、PopDEX 等第三方活动心得，非项目官号。）, @Shaq82080（Robinhood 链 NFT 社区玩家个人号，主要做抽奖与 Space 招募，非项目官方账号。）, @yalamega（社区主/Kollab 经理个人号，代发 @g00z_NFT、@AlienatedRH 等他人白名单抽奖，非项目官号。）, @chaddu（实体夜间高尔夫球场 Moontower Golf Club 创始人个人号，非加密/链上打新项目，也无代币或 mint。）, @L0STE_（Superteam Italy/Blueshift 成员个人号，讨论 Solana 后量子进展，非新项目官号且相关能力已上主网。）, @VivekOnChain（Web3 研报内容 KOL 个人号，AVAX 生态观察为主，非项目官方账号，无打新计划。）, @Leanboysol（项目已发币上线（$LEANBOY 有合约、已锁仓、DEX 页面已挂），属已上线代币而非极早期可参与标的。）, @getmoonstone（宝可梦集换卡扫描工具已开公测（open beta），属消费级应用，非加密项目，无代币/mint 或链上参与入口。）, @ashleywolf（GitHub 开源维护者/前大厂工程师个人号，内容为开源生态与 AI 客服体验，与加密打新完全无关。）, @leftclickbuynft（老牌NFT艺术家/项目方，已发币运营多年，非极早期打新。）, @Treggs6（个人KOL/研究员号，非项目官方号。）, @StarknetBro（社区/兄弟会类账号，无具体项目与打新动作。）, @luciaprotocol（已发币$LCI并开启空投、TGE定于2027Q1，非极早期。）, @bestinslotxyz（BRC20/BRC2.0老牌基础设施项目，已上线运营，非极早期。）, @StarkMoustache（已发币$STACHE并上线交易，属已发币老项目。）, @Kivotrade（$KIVO已毕业上线交易，属已发币项目。）, @Ducatstable（主网已上线运营的BTC借贷协议，非极早期。）, @moonmininghe3（2021 年即上线的 WAX 链 NFT 游戏，处于常规季度运营阶段（Phase 3 为游戏内容更新），属老项目+游戏，不在打新范围。）, @mallowdotart（已上线多年的 Solana 艺术市场与钱包产品，明确定位为成熟平台，非极早期项目。）, @SaimunSiam03（个人 KOL/社区成员号，内容是围绕 TapeOut 的社群发言与内容创作，不是项目官号。）, @sonsofsatoshi0（Bitcoin Ordinals 系列，2024 年即已发行上线，且今年 6 月后无更新，属老项目且不再可参与。）, @EudemoniaCC（OKX Web3 增长负责人的个人号，内容为交易所/自家产品推广，属个人号不收。）, @Astraluna66（占卜师/内容创作者个人号，发帖为行情感想与抽奖，非项目方，无任何打新线索。）, @liuxiaolin（仅 1 条 2009 年推文、2 个关注者的空账号，无任何项目信息。）, @WAX_Tommy_io（WAX 官方大使个人号且时间线全是转推，非新项目官号。）, @AtomicHub（2020 年即上线的成熟 WAX/NFT 交易市场，属老项目基础设施平台，不新增收录。）, @StarknetDegenz（$DEGENZ 社区币已经发币上线，价格也在讨论中，属于老项目而不是新打新，所以不收录。）, @RGBAssociation（RGB 协议协会是比特币生态中负责官方公告和机构沟通的主体，只做标准、赏金和会议，没有可参与的打新或 mint。）, @TehFund（QOM 生态的已上线投资 DAO 和发射台，$QOMX、$QSWAP 都已发币运行，不属于极早期、还能参与一手打新的项目。）, @EMPEROR158519（个人 KOL 或分析师号，只是转发和宣传 TapeOut 生态内容，不是项目官方账号，也没有打新入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3782)：ufNext=11, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
