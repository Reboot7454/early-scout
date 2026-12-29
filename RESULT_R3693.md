# RESULT R3693

- 时间：2026-12-30 06:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.522 -> 109.522 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1795 -> 1845 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=31 nonNft=28 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3059229)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (5): @bsentrylauncher（Baby Sentry 官号极早期(Ink 链)、有官网，但已发币上线且空投发完，按门槛不建新卡，列观察。）, @CrackedDev（Ink 链 @inkulecat 代币已在 inkubator 上有合约地址并交易，属已发币，暂列观察不建卡。）, @CrwnFun（Base 发射台官号但零推文、无任何预告，无法确认仍可参与）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期发射台官号，测试网已开放可参与）, @JustTellMurphy（官号开放 waitlist 与免费试用，属极早期可参与，但为 AI 桌面工具、无代币/加密打新要素，暂列观察。）
- reject (29): @umutgunbak（fal.ai 员工的个人运营号，非项目官号，也无任何新项目/开盘预告。）, @ruleonx（OntosRobotics 的 CMO 个人号，发 AI/机器人新闻摘要，非极早期可参与项目官号。）, @Ox_pms（NFT 抽奖/白名单刷量型 KOL 个人号，仅转发他人免费 mint，无自有项目官网与开盘。）, @Nishat20907456（白名单/GTD 抽奖型 KOL 个人号，只推他人项目，无自有项目与开盘。）, @JosephineOriak_（个人 memecoin 交易/内容写作者，讨论他人已发币项目，非官号。）, @cRs727（NFT 艺术家/收藏者个人号，发 #1337Skulls 艺术贴，非项目发售官号。）, @AjayKP0786（仅 10 粉的个人小号，单条推文喊单他人已上线代币 $OPAN，无自有项目。）, @RodinsRevenge（个人政治/宏观评论号，无任何加密项目、预售或 mint 信息。）, @Treggs6（个人号，讨论代币设计观点，非项目官号）, @UmbraPrivacy（隐私基础设施已上线运营，非极早期打新）, @OnChainGm（已上线多链工具平台，非极早期打新）, @MiningWithVijay（推广返佣挖矿/空投的 KOL 号，非项目官号）, @luciaprotocol（营销基础设施已运营并有 TGE 计划，非极早期）, @SlateAgent（代币已上线交易，非极早期）, @ZeroScanNet（LayerZero Zero 链区块浏览器，基础设施类不收）, @BoomBotsOnSui（游戏类项目且已上线运营，非极早期）, @0xOBSlDlAN（宏观与加密新闻搬运号，无自有产品或打新/预售预告。）, @agora_（日语个人生活吐槽号，与加密打新无关。）, @dogdamassa（$DOG 老币社区号，账号 2022 年建，代币已上线，非早期打新。）, @ianai_lab（$DOG 内容与行情数据 KOL，非项目官号、无打新。）, @TangoTango（纯转推的 $DOG 个人 KOL 号，无官号原创与打新信息。）, @Jova_Beta（$DOG 布道 KOL，围绕已上线代币喊单，非早期项目。）, @BMCryptoSwe（比特币/Runes 数据播报自媒体，非项目官号，无打新。）, @etherfuse（已上线并商用的 RWA 稳定债公司，产品已发行，非极早期。）, @ALGO_BRO（Algorand 行情吹捧类个人 KOL 号，无项目官号与打新动作。）, @payward（Kraken 母公司成熟机构，非极早期打新项目，且仅面向合格投资者的私募份额。）, @Numpayapp（Elysium 生态支付应用已上线并持续回购销毁 $NUM，属已发币项目，本轮无新打新入口。）, @AstraCoreGlobal（多链钱包已正式上线运营，内容为推广第三方 $CALLDOG 白名单，非极早期新项目。）, @cryptolution101（个人 KOL／数据分析号，只输出 $DOG、Runes 行情解读，无项目官方预售信息。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3694)：ufNext=1845, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
