# RESULT R2971

- 时间：2026-12-15 00:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 42）
- GetXAPI: balance_total 25.355 -> 25.209 | spendUsdEst≈0.1330
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3099 -> 32 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=72 nonNft=70 | keywordSentToDs=11 | nonKwSentToDs=10 (probed=62)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2841528)

## 新收录 (4 张)

- vernamfi｜Vernam｜@VernamFi｜打新｜focus:false｜links.x=https://x.com/VernamFi｜这是刚建立的极早期项目官方账号，虽然是新号、零推文，但项目定位清晰：基于以太坊的量子抗性借贷市场，零管理员私钥，还没有发行代币，也没有开盘，仍在最早可参与阶段。
- kinidentity｜Kin Identity｜@KinIdentity｜打新｜focus:false｜links.x=https://x.com/KinIdentity｜官号自宣 waitlist 已上线，送 2 $KYN 早鸟，白皮书与官网齐全，项目极早期且仍可参与
- stratpadtech｜Stratpad｜@StratPadTech｜台子/Meme｜focus:false｜links.x=https://x.com/StratPadTech｜Solana 发射台官号极早期，策略编辑器已可用，官方明确「coin launches not open yet」仍可参与
- vibe-code7a｜Vibecode｜@Vibe_code7a｜台子/Meme｜focus:false｜links.x=https://x.com/Vibe_code7a｜极早期官方号（tw=2、fwing=1）发布预告视频并公布 CA，自定义费率发射台仍可参与

## 观察 / 拒绝

- watch (0): 无
- reject (17): @daku01_（个人交易KOL的内容以行情和生态评论为主，不是项目官方账号。）, @dahaozi130（这是中文AI、安全类资讯与搬运账号，分享GitHub开源项目，并非加密打新项目官网。）, @memobinali（零原创内容，全部为转推的个人账号，没有项目官方属性。）, @adamjlemmon（此人为Proof的商务员工，属于个人行业账号，不是新项目的官方账号。）, @AntaresNuclear（该账号属于核微型反应堆实体公司，与加密打新和挖矿都没有关系。）, @bcamhi（此人为Cognition市场人员，属于个人职业账号，不是项目的发行官方账号。）, @cryptobrutal（这是2020年就已停更的旧个人账号，仅发布2条玩笑推文，没有项目属性。）, @BioStone_chad（这是交易KOL的个人第3个账号，自称不接推广，没有官方项目发行信息。）, @christiant5r（此人是Bitpanda联合CEO的个人账号，属于已成熟交易所高管的身份，不是打新项目官方账号。）, @crypto_ninjas（加密新闻媒体号，仅报道 BNB CAS20 等新闻，非首发项目方，按规则不收）, @Spawn（游戏创作平台，属游戏类，按规则不予收录）, @raselbdali（个人号，主要发推荐码与转发吹捧，非项目官号）, @orca_build（AI 编程 Agent 工具（开源桌面/CLI），属基础设施，非打新）, @DarkPinoCoin（2025 年初已发币上线的 meme 老项目，每日日常推文，非早期打新）, @NoosProtocol（代币已上线并运行主网排放、DEX 流动性调整，属已发币成熟项目）, @CelestiaOrg（账号已迁移停用，无任何推文与项目信息）, @KaspaCurrency（非 Kaspa 官方号，仅自述为无关联评论号，且 Kaspa 为已上线老项目、无任何 mint/预售或可参与动作。）
- 404/失效 (2): @nap, @cronos_chain
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2972)：ufNext=32, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
