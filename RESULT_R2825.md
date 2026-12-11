# RESULT R2825

- 时间：2026-12-11 23:12 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 106（SmartFollow 18、UF 批量 0 次覆盖 50 号、Must 0、ThinWatch 批量 0、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 68）
- GetXAPI: balance_total 11.105 -> 10.995 | spendUsdEst≈0.1040
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2033 -> 2083 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=3171343)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @Frogtoshi_（Bitcoin Frogs创作者个人官号，近期只发无文字视频和隐晦言论，未见新mint或白名单预告。）, @JpegRaider（账号定位为NFT合作/社群对接方，只喊GTD名额开放，但未指明自有发行项目。）
- reject (32): @Kikispams（个人KOL或CM账号，只转发他人GTD放额，无自有项目或打新预告。）, @AustineChu26295（NFT收集者或alpha caller个人号，内容为参与他人白名单，无自有项目。）, @Fatcatpluss（账号零推文、无简介、无官网，无任何项目信息可判断。）, @foryoustd（NFT艺术家个人号，推文为宣传@ama_protocol的Wolf Gang免费mint，非自有项目发行。）, @BlindxxSquirrel（个人NFT收藏者账号，内容为BAYC持仓与BTC行情感慨，无项目发行。）, @0xmryan（Spout Finance创始人个人号，项目beta已上线运营，非极早期可参与打新。）, @FaradayYouTube（YouTube增长顾问个人号，与加密打新无关。）, @berboche（个人链上玩家账号，内容为对meme与launchpad的吐槽点评，无自有发行。）, @pandorfsol（个人开发者账号，主要做LP机器人并大量交互他人测试网，非自有打新项目官号。）, @BreathOfEstova（已上线的像素MMORPG游戏，公开Alpha在跑，游戏类不收录。）, @FireblocksHQ（大型机构级托管基础设施公司，成立多年，非极早期打新标的。）, @crypto_ninjas（加密新闻与研究媒体号，纯资讯解读，非项目官方打新号。）, @DuneFennec（关注1粉丝1、零推文、无简介无官网，空壳账号无可审信息。）, @QMSNetwork（后量子Layer-1公链基础设施，Testnet阶段，基础设施类不收。）, @ZeroKnownHQ（定位为Robinhood Chain代币安全检测基础设施/API工具，非打新发行项目。）, @flarememecoins（Flare meme币持仓/锁仓检测分析工具，非项目发行方，无参与入口。）, @Dogepay_DRC20（已上线的DRC-20代币$DPAY及配套市场，非极早期未开盘项目。）, @khoa_twt（个人KOL/链上情报号，转发他人早期mint信息，非项目官方号。）, @newonpolsia（平台公告新用户，非极早期加密打新项目。）, @Qsantabald（已发币并公布合约，非极早期可参与阶段。）, @medialane_io（已上线的 NFT 市场/发射台，非极早期项目。）, @QbitDotOrg（主网已于 7 月上线，非极早期可参与项目。）, @OndoPerps（已上线永续合约交易平台，非极早期项目。）, @Firelightfi（产品已上线并产生收益，非极早期可参与项目。）, @ConnorSullie（Firelight 团队成员个人账号，非项目官号。）, @richnotlucky（个人 KOL/持币者账号，非项目官方。）, @SKY_UPz（游戏内容创作者个人账号，非加密打新项目。）, @biu_X（社区/KOL 账号推广 TapeOut，非项目官方。）, @mycoin68（内容创作者/研究员，只发行情与项目点评，非项目官号，也无任何仍可参与的打新预告）, @TheDAOLabs（2021 年即存在的 Social Mining 老平台（现推 WhoTweets），已运营多年并持续 Workdrop 结算，不属极早期新项目）, @stabledash（访谈类媒体节目（Stabledash 直播/播客），只做采访与新闻解读，非项目官号）, @DX_VAI_（KOL 推广号，主推已在 WEEX/LBank 上线交易的 $CON 与 TapeOut 相关 $BEM 项目，非极早期未开盘官号）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2826)：ufNext=2083, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
