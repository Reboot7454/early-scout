# RESULT R3683

- 时间：2026-12-30 01:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.73 -> 109.728 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1295 -> 1345 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=442, bytes=3049542)

## 新收录 (1 张)

- okto-lol｜OKTO｜@okto_lol｜台子/Meme｜focus:false｜links.x=https://x.com/okto_lol｜极早期官方号（3 推文、0 关注者），官号自己公布 OKTO 发射台上线且仍处最早期可参与，符合两条新收录门槛。

## 观察 / 拒绝

- watch (2): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号处于 Pre-TGE 极早期，封闭测试与 Season 1 空投均开放参与，TGE 计划 2027Q1。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期代币发射台（65 粉、tw 92），测试网已全面开放可创建并交易代币，仍可参与。）
- reject (31): @krombet_ig（iGaming 行业 KOL，只点评各加密赌场平台，自己没有代币、没有发行、没有预售，非打新标的。）, @ryanxaler（《网上南宁》元宇宙游戏项目，明确声明不发币、只谈天使轮股权融资，游戏类不收。）, @0xCorvusCorax（个人艺术/撸毛 KOL 号，只转述 Ink $INK TGE 计划，并非项目官方账号，也无自身极早期发售。）, @clonkapp（AI Agent SaaS 产品官号，商业软件已上线，无代币、无预售或空投，属基础设施类不收。）, @OnzoreAI（具身智能 R&D 账号，0 条推文，无任何打新、代币或预售预告，无从判断为极早期可参与项目。）, @everygen（AI 创意/剪辑工具官号，纯 Web2 产品宣传与教程，无代币、无预售或空投，属工具类不收。）, @Cramer___（个人开发者账号（fal/Coinbase/Base 背景），内容为闲聊与个人游戏项目，无任何打新或代币预告。）, @nummanali（个人技术/行业观点号，讨论 Agent Harness 与 OpenSkills，无项目代币、无预售或极早期参与机会。）, @omniuo（个人梗图/生活类账号，bio 仅 @summoners，无任何项目、代币或发售预告。）, @Treggs6（个人号，主要发代币经济观点与 Launch to Seed 推广内容，非项目官号，也无可参与的早期打新入口。）, @UmbraPrivacy（隐私协议产品已上线运行（已支持链上股票等），属已上线基础设施而非极早期打新入口。）, @OnChainGm（已上线的多链任务/水龙头与跨链聚合产品，非极早期打新项目，也无新币参与入口。）, @ORE（Solana 上已发币并成熟运行的挖矿/储备项目，社区与收入规模大，非极早期。）, @ZeroScanNet（第三方社区浏览器工具，并非发项目方本身，也没有代币、mint 等可参与的一级入口。）, @bittensor（老牌已上线网络，该号原创为 0 仅转推，非极早期且无参与入口。）, @lemi1916（个人 KOL/设计师账号，发布 TapeOut/TAPELIQUID 相关动画宣传，非项目官号。）, @flipwf（发射台 $FLP 已发币并在行情/投票站上线流通，属已上线平台，非极早期可参与 mint。）, @spinor_（个人KOL号，讨论Hyperliquid/Elysium生态，非项目官号且无新发项目预告）, @mynt_josh（MCG创始人个人号，内容为访谈与持仓观点，非新项目官号）, @dogdamassa（$DOG社区KOL号，已发币老项目，非极早期新项目）, @ianai_lab（$DOG内容创作者/数据号，已发币老项目，非新项目官号）, @TangoTango（$DOG社区KOL，纯转推，已发币老项目）, @Jova_Beta（$DOG社区KOL，已发币老项目，非新项目官号）, @BMCryptoSwe（$DOG/Runes数据追踪KOL号，已发币老项目，非新项目官号）, @etherfuse（RWA稳定债券项目，已上线运营多年，非极早期打新）, @alixondrawings（个人插画师号，非项目官号，无打新预告）, @enfoldgg（游戏项目官号，按规则游戏类不收）, @ALGO_BRO（该账号是 Algorand 生态资讯评论类 KOL 号，拥有 7.3 万条推文，但没有自有项目，也没有官号发布的 mint/预售预告，因此不属于早期打新标的。）, @USOCC（该账号是美国财政部 OCC 的官方监管账号，负责发布稳定币牌照等监管公告，不是加密项目，也没有可参与的发行。）, @Pacioli_ai（该账号是 Agentic 监管披露基础设施项目，官号 712 条推文中只有 2 条原创（👀/😢），没有任何 mint、白名单或上线预告，且属于合规披露类 AI 基础设施，不是打新标的。）, @MCGlive（MCG 是加密 alpha 访谈类媒体节目，由 fomo、Meteora、MetaDAO 赞助，内容是对 MONTRA、$BUN 等项目的访谈点评，自身不是发行方，也没有 mint/预售，因此不收录。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3684)：ufNext=1345, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
