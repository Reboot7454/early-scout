# RESULT R2919

- 时间：2026-12-13 22:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 35.062 -> 34.916 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 499 -> 549 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2852885)

## 新收录 (4 张)

- foil｜Foil｜@foil｜打新｜focus:false｜links.x=https://x.com/foil｜极早期官号(tw=7,fwing=5)有独立官网并发布post-human web预告视频，符合极早期预热必收
- blowflyhq｜BlowFly / Grubz｜@BlowFlyHQ｜打新｜focus:false｜links.x=https://x.com/BlowFlyHQ｜Blow World官号，Grubz合作申请开放且14日全面开放，官号自宣仍可早期参与
- klashtrade｜Klash｜@KlashTrade｜台子/Meme｜focus:false｜links.x=https://x.com/KlashTrade｜Elysium上纸交易应用，极早期且积分赛季进行中，可免费参与，符合收录标准。
- goodtermsxyz｜Good Terms｜@goodtermsxyz｜打新｜focus:false｜links.x=https://x.com/goodtermsxyz｜极早期（tw=10, fwing=1），有官网和项目定位，发布预告视频并释放closed beta邀请码，仍可参与。

## 观察 / 拒绝

- watch (1): @outrun_market（官号仅6条转推、0条原创，无自身预告，仅第三方提及可能，列入观察。）
- reject (29): @RichJWidmann（谷歌云Web3战略负责人个人号，仅行业评论与会议，无任何打新预告）, @JetJadeja（个人创始人号推广tiny.xyz内测，需私信邀请、非项目官号且无公开mint）, @HoodRichies（个人NFT/KOL号，转推@perpsonx抽奖，非项目官号无发行）, @TelcoinTAO（Telcoin协会运营实体，老项目已上线，仅会议与生态运营）, @lanceyyan（AI对齐研究员个人号，纯观点讨论，无任何发行或打新）, @Temi_eo（摄影/NFT个人号，转发@perpsonx抽奖，非项目官号）, @dquinton__（个人KOL号，纯闲聊与图片，无项目发行）, @Hassan_NY（Coinbase东南亚个人员工号，无早期发行或打新）, @0xTaker（个人做市/KOL号，近全是转推，仅顾问复盘，无发行）, @deLeyritzluc（个人投资人号，讨论AI与基金，无项目方发行或早期打新）, @abliondotai（AI模型API服务，已发币上线并有持币解锁，非打新阶段）, @runmothai（隐私AI API产品，已发$MOTH代币，非打新阶段）, @Albertardira_（个人KOL号，仅推广GIWA测试网项目，非项目官号）, @hamieverse（TCG游戏IP项目，已上线运营，非打新）, @USDDecentralize（USDD稳定币官方号，成熟项目，非打新）, @Zeustrade_XYZ（Elysium永续合约台子，已发币上线，perpme类硬排除）, @crypto_ninjas（加密新闻媒体号，仅科普CAS20标准，媒体号不收）, @attesta_（GPU算力验证基础设施，非打新发射台或代币首发）, @selfxyz（身份验证基础设施，成熟项目，非打新）, @trade_nyx（Elysium隐私DeFi台子，已发币上线交易，非打新窗口）, @zolva（日本个人号，内容为猫与勇者斗恶龙日常，非加密项目，也无预告）, @newonpolsia（平台展示用户新建应用，非加密代币首发，无 mint/白名单）, @drjingle（BTC/Ordinals 评论型KOL，无项目自营打新或预告）, @CrawlScan_（代币已上线、持币分层与bot均已live，属已发币老项目）, @StaxFinance（已有代币CA、多集成上线并做空投，属已发币项目）, @AbsurdbunnyABSB（已发币项目方并以资讯软文反复喊单自家DBTC，属老项目+BTC大V号）, @PaprElysium（Elysium上永续合约台已live(3180万成交)、点数与产品均已运行，属已上线非极早期）, @elyt（西班牙艺术家个人号，内容为画展Cosmic Matter，非加密项目）, @NoosProtocol（项目已发币并运行代币经济，非极早期，且属AI Agent基础设施，不符合打新收录标准。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2920)：ufNext=549, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
