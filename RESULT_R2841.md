# RESULT R2841

- 时间：2026-12-12 07:17 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 107（SmartFollow 18、UF 批量 0 次覆盖 50 号、Must 0、ThinWatch 批量 0、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 42）
- GetXAPI: balance_total 7.956 -> 7.844 | spendUsdEst≈0.1050
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2833 -> 2883 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=42 | keywordSentToDs=12 | nonKwSentToDs=9 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=426, bytes=3099276)

## 新收录 (1 张)

- perpupfun｜PerpUp｜@perpupfun｜台子/Meme｜focus:false｜links.x=https://x.com/perpupfun｜极早期Solana永续发射台官号，Devnet已上线仍可参与

## 观察 / 拒绝

- watch (1): @QMSNetwork（抗量子L1测试网已上线，但无代币发行/打新预告，属基础设施）
- reject (19): @kaleb0147（个人NFT主持人/教育号，内容为他人项目(Perle Labs)分析线程，非自身项目官号，无早期打新线索）, @Hector001X（高频degen回复号，仅有申请Tosheez白名单等互动，非项目官号无自身项目）, @SarahSenobari（Black Forest Labs(FLUX)高管个人号，AI公司非加密打新项目）, @X0nderi（极早期dev/KOL分析号，内容为他人项目(Orrery)点评，非自身发币或官号）, @BarmanPalak（个人AI/加密评论号，为@AskSurplus等发内容，非自身项目官号）, @0xcastle_chain（Rust/Solana安全审计个人号，非发币或打新项目）, @stagedhappen（Dot(usedot)产品已上线运营，含$DOT质押与平台促销，非极早期打新）, @bladethechamp（纯转发degen回复号，0条原创，无自身项目）, @AeoriDewa（个人/ambassador式互动号，仅参与ZOI抽奖与他人项目互动，非项目官号）, @BreathOfEstova（Monad上的像素MMORPG游戏，Public Alpha已上线，游戏类不收录）, @crypto_ninjas（新闻媒体号，只做CAS20标准科普解读，非项目官号）, @tavu_app（匿名聊天App，NFT社区功能预告非代币打新）, @rwaperp（RWA永续已上线运营，进入reduce-only模式，非极早期打新）, @Dogepay_DRC20（DRC-20老代币已发币上线，非极早期）, @Qsantabald（Starknet上已发币meme，CA已公布，非极早期）, @RONIN_GASHIRA（$RONIN已发币老项目，生态扩展非极早期打新）, @NoosProtocol（NOOS已发币上线运营，代币经济已运行，非极早期）, @ForceDBK（行情分析个人号，非项目官号）, @DX_VAI_（个人KOL推广号，非项目官方号，且推文均为已上线代币（$CON 上所、$BEM 推广）的宣传，不符合极早期可参与项目条件。）
- 404/失效 (17): @Kaleb, @kingprodi, @playcambria, @USDDecentralize, @nippin_by_grok, @OndoPerps, @SocketAi, @TrinaVerse, @biu_X, @coinsinkstudio, @FolesterX, @King_Memento, @mingren86, @perpltrade, @atlascard, @OrdiLinkTrade, @EMPEROR158519
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2842)：ufNext=2883, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
