# RESULT R3783

- 时间：2027-01-01 04:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.151 -> 108.144 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 61 -> 111 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=396, bytes=3003614)

## 新收录 (1 张)

- toonzylabs｜Toonzy｜@ToonzyLabs｜打新｜focus:false｜links.x=https://x.com/ToonzyLabs｜官号仅 bio 预告「Coming soon on INK」，粉丝 27、零推文，极早期未开盘仍可参与。

## 观察 / 拒绝

- watch (1): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期代币发射基础设施，官号活跃发布新交易对与 meme 配对，仍可参与。）
- reject (32): @Shaq82080（个人 KOL/抽奖主持号，为他人生态办 giveaway 与 Space，无自有项目与 mint 预告。）, @yalamega（社区 CM/合作经理个人号，只为 @g00z_NFT、@AlienatedRH 等第三方项目发 GTD/FCFS 名额。）, @xiaosu998（中文一级信息 KOL 个人号，分享他人 free mint 链接与碎碎念，非项目官号。）, @chaddu（创始人个人号，做的是奥斯汀实体高尔夫球场 Moontower Golf Club 的 waitlist，非加密打新。）, @L0STE_（Solana 后量子钱包/签名基础设施，PQ 钱包与终局已 mainnet live，非极早期打新。）, @VivekOnChain（Web3 研究与内容 KOL，AVAX 节点运营者，无自有项目预告或 mint。）, @Leanboysol（代币已发上线：$LEANBOY 已有 pump 合约与 DexScreener 页面并锁定筹码，非极早期。）, @getmoonstone（宝可梦卡牌扫描管理工具，已 open beta，非加密资产也无 mint/空投。）, @ashleywolf（个人开源开发者/GitHub 员工号，内容为 FOSDEM、AI agent 与公共领域日，非加密打新。）, @rioniumx（早期创始人孵化/VC 内容号，非加密打新项目，无代币或发射计划。）, @Treggs6（个人号，讨论 Launch to Seed 与代币经济观点，非项目官号。）, @StarknetBro（Starknet 社区 meme/兄弟会账号，无项目预告或可参与机制。）, @luciaprotocol（已发币并开启 Season 1 空投与 TGE 计划，属已上线项目，非极早期。）, @bestinslotxyz（BRC20/BRC2.0 老牌基础设施与 DEX 维护方，非极早期新项目。）, @StarkMoustache（$STACHE 已发币上线 82 天，属已上线 meme 项目，非极早期。）, @moonmininghe3（WAX 链上老牌 NFT 游戏，已进入 Phase 1/3，属游戏类不收。）, @Ducatstable（主网已上线并发行 UNIT/DUCAT，属已上线 DeFi 协议，非极早期。）, @KaiavRNihalani（个人号，Rionium 联合创始人，非项目官号，无代币或发射信息。）, @HackMIT（MIT 校内黑客松主办方，非加密项目，无代币/铸造预告，不属打新范围。）, @Hack_Harvard（哈佛学生黑客松账号，教育活动类，无加密打新或铸造信息。）, @sonsofsatoshi0（比特币 Ordinals 项目，官号自 2026-06 起停更、无 mint/预售预告，已非可参与早期。）, @CalHacks（UC Berkeley 学生黑客松，赞助商活动信息，非加密打新项目。）, @realvincenttodd（个人号，农业公司创始人的日常言论，无加密项目或铸造预告。）, @toddagriscience（农业土壤科技公司账号，与加密一级市场无关。）, @allykeightley（个人号（Todd Agriscience 员工），无项目官号或打新信息。）, @EudemoniaCC（OKX 员工个人 KOL 号，宣传 OKX/XLayer，非项目官号、无新币铸造。）, @Astraluna66（占卜/行情类个人 KOL 号，无项目官号与参与入口。）, @liuxiaolin（仅 2 关注、1 条空推文，无任何项目信息。）, @WAX_Tommy_io（WAX 生态大使个人账号，全部 20 条均为转推、无任何官号原创与打新预告，不属于项目官方号或可参与的新发行。）, @AtomicHub（2019 年起的成熟 NFT 交易市场(5 万关注)，属已上线运营多年的基础设施/老项目，无任何新代币或早期参与机会。）, @pesito_la（官方号属 Solana 上拉美钱包/支付类消费应用(beta 已上线、无代币与任何 mint/白名单)，属于已上线产品的基础设施类，非打新。）, @thequancat（X Layer 上的 meme 币「量子猫」已在 CAISSON 上线交易并接入 fomo/CAISSON meme 交易对，属已发币上线的 meme，非极早期可打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3784)：ufNext=111, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
