# RESULT R2853

- 时间：2026-12-12 13:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 5.877 -> 5.711 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 316 -> 366 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=426, bytes=3041462)

## 新收录 (3 张)

- rememberpunch｜Remember Punch｜@rememberpunch｜台子/Meme｜focus:false｜links.x=https://x.com/rememberpunch｜极早期纯图文/视频预热官号，创建仅一天、tw=15、fwing=0，发布多张 Punch 图片与视频，符合极早期官号必收
- patchborn｜PATCHBORN｜@Patchborn｜打新｜focus:false｜links.x=https://x.com/Patchborn｜极早期项目官号发WL活动预告，网站每日任务开放仍可参与
- copedotcash｜COPE｜@copedotcash｜GO盘｜focus:false｜links.x=https://x.com/copedotcash｜Elysium上首个去中心化赌场，官号预告$COPE coming soon且极早期

## 观察 / 拒绝

- watch (0): 无
- reject (31): @CalypsoMeme（$CALYPSO 已在 Solana 发币上线并在 DEXScreener 交易，属已上线项目）, @BagworkerLayer（已有 pump.fun 代币与实时 payout/XP 系统，项目已上线运营）, @mETHmarkets（平台已上线首日发行 23 个币并执行回购销毁，属已上线项目）, @kaleb0147（个人 KOL 号，非项目官方账号）, @Hector001X（个人 NFT 爱好者账号，非项目官方账号）, @stagedhappen（个人账号，宣传已运营的 Dot 平台，非极早期新项目官号）, @bladethechamp（纯转推、无原创内容的个人号）, @0xSunRun（个人账号，讨论 Bittensor/AI 观点，非项目官方账号）, @lunar_vc（欧洲 DeepTech 风投基金账号，非极早期打新项目）, @mant3lxyz（Elysium 浏览器挖矿项目已上线运行（38矿工99区块），代币已在，非早期打新）, @BreathOfEstova（像素MMORPG游戏，Public Alpha已上线，游戏类不收）, @xposuremarkets（RWA链上市场基础设施，无明确代币或打新参与入口）, @MiningRabid（个人挖矿YouTuber博主号，非项目官方推特）, @crypto_ninjas（加密新闻研究媒体号，CAS20等纯科普解读，媒体不收）, @playcambria（浏览器MMO游戏，$RSGP已上线交易，非早期打新）, @GOJIPOWER（Solana代币已上线，现仅发行情分析，非早期打新）, @fallhavenweb3（Web3像素生存RPG游戏，游戏类明确不收）, @Dogepay_DRC20（DRC-20 老项目，已发币上线多年，非极早期打新。）, @PerpsFun_（已官宣 live 并给出合约地址，已发币上线，非极早期。）, @NoosProtocol（已发币运行、有排放与销毁数据的成熟项目，非极早期。）, @rwaperp（已上线交易平台并进入 reduce-only 模式，非极早期打新。）, @ZeroKnownHQ（代币安全基础设施工具，非打新/发射台，且已自建代币 v2。）, @flarememecoins（Flare 生态数据分析/科普号，非项目官号打新。）, @newonpolsia（平台新用户公告机器人号，非打新项目官号。）, @RedPandaMining（挖矿 YouTuber 个人号，非项目官号。）, @OndoPerps（Ondo 旗下已上线永续产品，成熟项目非极早期。）, @EASYResidency（YZi Labs 孵化项目展示号，非可参与打新项目。）, @Firelightfi（DeFi 保险协议已上线运行数月，成熟项目，非极早期打新。）, @ConnorSullie（个人号（Firelight CSO），非项目官号，不收录。）, @FortySaidIt（KOL/娱乐个人号，菠菜赞助，无项目打新。）, @xing8047（个人推广号，tapeout 拉新返佣，非极早期官号。）
- 404/失效 (2): @Kaleb, @kingprodi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2854)：ufNext=366, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
