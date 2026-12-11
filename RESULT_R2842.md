# RESULT R2842

- 时间：2026-12-12 07:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 4、Mentions 4 + 候选复核 34）
- GetXAPI: balance_total 7.841 -> 7.696 | spendUsdEst≈0.1320
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2883 -> 2933 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=52 | keywordSentToDs=14 | nonKwSentToDs=3 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=426, bytes=3099443)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @QMSNetwork（后量子 L1 属基础设施，测试网二期运行中，仅开放建设者计划，无代币首发或 mint 动作。）, @OrdDropz（Ordinals发射台官号仅在10月发过一条「Launch Today」自述，近两月无新原创与可参与入口，暂列观察。）
- reject (15): @stagedhappen（Dot 隐私 AI 平台已上线运行并发 $DOT 质押，属已发币成熟项目，非极早期打新。）, @bladethechamp（纯转推的 degen 互关个人号，无原创内容亦无任何项目预告。）, @AeoriDewa（个人号，原创仅为抽奖互动，未发布自有项目预告。）, @playcambria（$RSGP 已于 10-29 上线并上所交易，现为正式季前运营，非极早期打新。）, @BreathOfEstova（Monad 上的像素 MMORPG，公测已开放，属游戏项目按规则不收。）, @crypto_ninjas（新闻资讯媒体号，仅科普解读 CAS20 等标准，非项目方发行方。）, @caleb_banister（LayerZero 联创个人号，仅日常闲聊，无任何打新或 mint 信息。）, @arilitan（LayerZero 前 COO 个人号，简介为保姆遛狗，无项目预告。）, @amiasmg（QED 投资人个人号，内容为金融科技观点，无项目发行或 mint。）, @QEDInvestors（全球金融科技风投机构官方号，非可参与的打新项目，仅发行业研究与直播。）, @nippin_by_grok（$NIPPIN 代币已在 Solana 上线并有价格与社区金库，属已发币项目，不符极早期未开盘要求。）, @OndoPerps（产品已正式上线并开放交易（含OpenAI私有市场永续），属已上线运营项目，非极早期打新。）, @SocketAi（CrypticPump 及 $ASK 代币均已上线并带合约地址，属已发币运营项目。）, @TrinaVerse（个人主理人号（Space主持/CrypticPump共建者），非项目官号发行方。）, @ryanzarick（LayerZero Labs 联创CTO个人号，讨论Zero与ATLAS技术路线，非项目官方发行号。）
- 404/失效 (23): @Kaleb, @kaleb0147, @Hector001X, @SarahSenobari, @X0nderi, @BarmanPalak, @0xcastle_chain, @kingprodi, @phew_pro, @PadTao_, @rwaperp, @Dogepay_DRC20, @Bakxys, @LayerZero_Labs, @blakecduncan, @marygooneratne, @LoopScale, @HalseyHuth, @PayBox, @ZeroKnownHQ, @flarememecoins, @newonpolsia, @omniriskio
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2843)：ufNext=2933, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
