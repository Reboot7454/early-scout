# RESULT R2848

- 时间：2026-12-12 10:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 46）
- GetXAPI: balance_total 6.747 -> 6.587 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 66 -> 116 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=55 | keywordSentToDs=17 | nonKwSentToDs=6 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=422, bytes=3059284)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @X0nderi（极新的个人开发分析号，连续发帖核查 Orrery Node，尚未出现自有项目的官方预告或 mint 入口。）, @ZeroKnownHQ（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（创建不足1月、47粉/关注2），已自助上线Robinhood Chain代币安全验证，并预告自建工厂将发$ZKN v2。）
- reject (21): @kaleb0147（个人 KOL 账号，以转发为主，只发布 Perle Labs 分析帖，不是项目官号，也没有可参与入口。）, @Hector001X（个人 NFT 收藏号，3.4 万条推文，只转发别人的白名单活动，没有自有项目官号预告。）, @BarmanPalak（个人闲聊号，2326 条推文，只发 AskSurplus 叙事数据帖，不是项目官号。）, @0xcastle_chain（Solana 和 Rust 安全审计师的个人职业号，内容只有审计观点，没有打新或发行预告。）, @stagedhappen（Dot 团队成员的个人号；产品已上线收费，$DOT 已可质押，属于已有代币的成熟产品，并非极早期打新。）, @BreathOfEstova（Monad 上的像素 MMORPG 游戏官号，Public Alpha 已上线运营，游戏类按规则不收。）, @crypto_ninjas（加密新闻媒体号，7.6 万推文，只做 CAS20 等标准科普解读，媒体号不收。）, @playcambria（浏览器 MMO 游戏，$RSGP 已于 10/29 上线交易，非极早期；游戏和已发币均属排除项。）, @caleb_banister（LayerZero 联合创始人的个人号，只发日常互动；成熟项目无新发行，个人号不收。）, @arilitan（个人号，前LayerZero高管，现仅转发与生活内容，无任何打新动作。）, @amiasmg（QED投资人个人号，内容为金融科技观点，不打新。）, @QEDInvestors（风投机构官号，只发行业报告与活动，无打新。）, @Bakxys（LayerZero CBO个人号，ATLAS已上线，非早期打新。）, @blakecduncan（Alchemy工程师个人号，讨论技术标准，无打新。）, @LoopScale（借贷协议已长期上线，且刚遭攻击暂停部分金库，非早期打新。）, @HalseyHuth（个人号，做AI产品开发，Paybox已上线运行。）, @PayBox（面向AI Agent的钱包/卡产品，已全平台上线，无mint或预售。）, @flarememecoins（独立的Flare链上代币数据核查/科普号，无自有发行与参与入口。）, @newonpolsia（平台自动播报用户作品的信息流号，非加密打新项目、无 mint/代币/可参与早期发售。）, @omniriskio（AI链上风险分析工具号，仅发市场感悟式文案，无代币/铸造/早期发售可参与。）, @USDDecentralize（USDD为已上线运营的成熟超额抵押稳定币，非极早期项目，无新铸造可参与。）
- 404/失效 (21): @Kaleb, @kingprodi, @bladethechamp, @0xSunRun, @AeoriDewa, @foryoustd, @1, @MiningRabid, @GatysiumProject, @Dogepay_DRC20, @GOJIPOWER, @copedotcash, @tavu_app, @brtfit, @rwaperp, @LayerZero_Labs, @marygooneratne, @OndoPerps, @RedPandaMining, @OrdDropz, @ryanzarick
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2849)：ufNext=116, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
