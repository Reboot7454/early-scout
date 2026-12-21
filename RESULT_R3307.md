# RESULT R3307

- 时间：2026-12-22 00:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 52（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 2、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 120.696 -> 120.636 | spendUsdEst≈0.0500
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1197 -> 1247 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=2 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=17)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=370, bytes=2898291)

## 新收录 (3 张)

- anonifacts｜ANON ARTIFACTS｜@ANONifacts｜打新｜focus:false｜links.x=https://x.com/ANONifacts｜项目官号极早期（4推/7粉关），定位明确且连续发布末世叙事预告图，符合极早期图片预热官号收录条件。
- usesolaos｜Sola OS｜@UseSolaOS｜台子/Meme｜focus:false｜links.x=https://x.com/UseSolaOS｜官方账号于12-19新建、3天内发布44条推文并连发视频，启动台与商店已上线且可参与，属于极早期官方账号，按门槛原文应直接收录。
- astrobuddycoin｜AstroBuddy｜@AstroBuddyCoin｜打新｜focus:false｜links.x=https://x.com/AstroBuddyCoin｜官方账号自己发帖确认12-27通过HostPay上线$ASTRO，社区仍可参与；按门槛原文，没有明确到具体钟点也要收录。

## 观察 / 拒绝

- watch (2): @qshift_ink（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号自述为Ink链发币发射台（自带DeFi设施），仅1条转推、未上线，属极早期仍可参与，按新规收录。）, @xlayer（该号 2014 年注册、0 推文、0 简介、无官网，仅被 WatchLink(@Swornfund) 提及，官方账号没有任何动作，因此只列入观察名单，不建立项目卡。）
- reject (8): @0xKnownxd（NFT/空投内容创作者个人号，仅点评他人项目（Sector_444、hookitfun），非项目官方推特。）, @mecalor0x（土耳其语NFT/mint玩家个人号，只讨论和提示他人项目风险，非项目方。）, @InkcelsUnited（$INKCELS 已在 Ink 上通过 sentrylauncher 发币并交易（官网直连交易页），属已上线项目，不收。）, @Hesappylsim1（土耳其语Steam游戏账号分享/垃圾推广号，与加密打新无关。）, @pgaff_digital（O2O Capital 联合创始人个人号，RWA/借贷观点输出，非项目官号。）, @SuperAppInc（AI多人协作应用官方号，与加密打新无关且0推文、无代币线索。）, @BlockScholes（成立于2020年的机构级加密衍生品数据分析与研究平台，老项目且非打新。）, @PONSCATS（已运行中的Solana游戏并带2%/日存款农场，属游戏+高风险盘结构，且代币已上线，不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3308)：ufNext=1247, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
