# RESULT R2847

- 时间：2026-12-12 10:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 40）
- GetXAPI: balance_total 6.918 -> 6.76 | spendUsdEst≈0.1460
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 16 -> 66 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=37 | keywordSentToDs=13 | nonKwSentToDs=7 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=422, bytes=3059087)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @X0nderi（极早期dev号，分析Orrery等Solana AI项目，但非项目官号本身）, @MakkuOnChain（SolOnChain 创始人个人账号仍在推 SpaceGoonz 免费 mint，2,222 个名额仍在参与，但发布者是创始人个人账号，非 @SpaceGoonzNFT 官号，先列观察。）
- reject (18): @kaleb0147（Space主持/NFT教育者个人号，仅转推他人项目，无自有打新预告）, @Hector001X（个人NFT爱好者号，仅参与他人whitelist，非项目官号）, @BarmanPalak（个人评论号，讨论AI token数据，无项目预告）, @0xcastle_chain（Solana审计师个人号，安全研究内容，非打新项目）, @stagedhappen（Dot(usedot)项目已上线运营，有代币staking，非极早期）, @bladethechamp（纯转推degen个人号，无原创无项目）, @BreathOfEstova（像素MMORPG游戏已Public Alpha上线，游戏类不收）, @Qsantabald（$QSANTA meme币已在Starknet发币上线，非极早期）, @USDDecentralize（USDD稳定币成熟项目，已大规模运营，非极早期）, @OndoPerps（Ondo 生态已上线运营的 RWA 永续产品线，既不是极早期项目，也没有任何可参与的打新窗口。）, @SocketAi（$ASK 代币已发币上线，CrypticPump 只是项目目录平台，日常发帖是打卡式宣传，没有可以参与的早期发行。）, @TrinaVerse（这是与 @SocketAi 同一项目的个人 Space 主持号，并非项目官方账号，也没有发行信息。）, @Firelightfi（Firelight 10 月已上线，运行 $50M 覆盖与 stXRP 金库，已经是正式运行的协议，不是极早期项目。）, @ConnorSullie（他是 Firelight CSO 的个人账号，只宣传自家产品，不是可参与的项目官方账号。）, @SpaceAlphaX11（美股太空板块个股分析号，只做行情解读，没有加密打新项目。）, @FortySaidIt（以 Rainbet 赌场赞助和短视频、meme 为主的娱乐推广号，没有项目，也没有发行。）, @DX_VAI_（这是为 TapeOutWorld 与 $BEM 做推广的 KOL 个人账号，$BEM 已流通，不属于极早期项目的官方账号。）, @NinjaRoninN（这是 Ronin 生态的 NFT 游戏创作者个人号；游戏类项目不收录，而且这里只是在抱怨宣传位被撤。）
- 404/失效 (18): @Kaleb, @kingprodi, @0xSunRun, @AeoriDewa, @foryoustd, @influencebyYe, @crypto_ninjas, @playcambria, @pandorfsol, @brtfit, @Dogepay_DRC20, @tavu_app, @rwaperp, @ZeroKnownHQ, @flarememecoins, @newonpolsia, @OrdiLinkTrade, @EMPEROR158519
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2848)：ufNext=66, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
