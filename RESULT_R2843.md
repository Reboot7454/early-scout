# RESULT R2843

- 时间：2026-12-12 08:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 5、Mentions 3 + 候选复核 52）
- GetXAPI: balance_total 7.686 -> 7.542 | spendUsdEst≈0.1320
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2933 -> 2983 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=26 | keywordSentToDs=17 | nonKwSentToDs=9 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=427, bytes=3095365)

## 新收录 (2 张)

- usetimechainfun｜TIMECHAIN｜@usetimechainfun｜台子/Meme｜focus:false｜links.x=https://x.com/usetimechainfun｜Solana 上极早期 meme 发射台（今日建号、仅 3 推），官号发预告视频且平台可用，仍可参与。
- padtao｜PadTao｜@PadTao_｜台子/Meme｜focus:false｜links.x=https://x.com/PadTao_｜Bittensor 生态发射台，官号 Coming soon 预告且极早期（tw=7、有独立官网），可收录。

## 观察 / 拒绝

- watch (0): 无
- reject (24): @kaleb0147（NFT 教育者个人号，内容仅转推并点评他人项目，无自有项目或打新预告）, @Hector001X（个人艺术/NFT 号，仅参与他人 Tosheez 白名单，无自有项目）, @SarahSenobari（Black Forest Labs 员工个人号，发布 AI 公司动态，非加密打新项目）, @X0nderi（超低粉新号，内容为链上研究与他项目点评(Orrery 等)，无自有项目预告）, @BarmanPalak（个人科技/加密评论号，点评 AI 代币等，无自有项目或打新预告）, @0xcastle_chain（Solana/Rust 安全审计师个人号，内容为审计与安全科普，非打新项目）, @stagedhappen（推广 Dot(usedotai)的团队个人号，$DOT 已发币上线并开放质押，非极早期打新）, @bladethechamp（纯转发的 reply guy/degen 号，无原创内容与自有项目）, @AeoriDewa（多项目 shill/KOL 个人号，参与抽奖与他人项目，无自有打新）, @BreathOfEstova（Pixel MMORPG 游戏官号，Public Alpha 已上线，游戏类不收录）, @playcambria（2022 年老牌 MMO 游戏，$RSGP 代币已上线并上了 MEXC/OpenSea，非早期打新。）, @crypto_ninjas（新闻/研究媒体号，非项目官号，不属打新。）, @QMSNetwork（后量子 L1 区块链基础设施，测试网阶段，非打新机会。）, @Dogepay_DRC20（DRC-20 老代币项目（2023 建号），$DPAY 已上线运营，非早期打新。）, @rwaperp（RWA 永续合约交易产品，已运营并进入减仓模式，非早期打新。）, @Qsantabald（Starknet meme 代币已发币上线（公开 CA 交易），非预售阶段。）, @USDDecentralize（成熟稳定币 USDD（TVL 逾 14 亿），非早期打新。）, @nippin_by_grok（$NIPPIN 已发币上线且项目已运营约 10 个月，非极早期。）, @OndoPerps（Ondo 背书的永续合约交易平台已上线运营，属成熟产品，非极早期且无任何 mint/预售可参与。）, @biu_X（中文个人 KOL 账号，持续解说 TapeOut 生态数据，非 TapeOut 官方账号也无发行预告。）, @King_Memento（个人交易喊单号，仅讨论 $NAUTILO/$TWO 等二级标的，非项目官方账号，无早期发行可参与。）, @mingren86（中文分析型 KOL，拆解 TapeOut 五大组件，非 TapeOut 官方账号，无任何发行或参与入口。）, @perpltrade（官方已宣布关停 Perpl，核心流动性合作方退出，项目不可参与。）, @xlayer（零推文、零关注、无简介的空号，无任何项目自身信号；若指 OKX XLayer 则属基础设施，均不收录。）
- 404/失效 (2): @Kaleb, @kingprodi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2844)：ufNext=2983, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
