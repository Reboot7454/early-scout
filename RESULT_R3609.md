# RESULT R3609

- 时间：2026-12-28 11:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.001 -> 112.001 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 712 -> 762 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=422, bytes=3012647)

## 新收录 (1 张)

- mysolworld｜Solworld｜@mysolworld｜打新｜focus:false｜links.x=https://x.com/mysolworld｜这是 Solana 上极早期的社交虚拟世界官方账号（仅 4 条推文、12-15 建号），首度公布 $WRLD 质押与 $SOL 支付机制，被 Discord #alpha-1 捕获，仍可早期参与

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的模块化代币发射台，官号极早期（11-11 建号）且测试网已全面开放、仍可创建并交易代币）, @Stakinghybrid（发射台 12-28 刚上线但仍属已发行代币且暴跌后重启，团队匿名、fwing 0，风险过高先观察）
- reject (31): @jbear_crypto12（这是个人 KOL 账号，连续为已上线的 Solana meme 币（WASTED）发帖推广，不是项目官号）, @AggShaurya（该账号是 Lightspeed 投资人的个人号，只发融资新闻与职场内容，不是项目官号）, @GoogleCL（该账号是 Google 创意实验室的官方账号，发布 AI 音乐与代码 demo，不是加密打新项目）, @BaseBario（这是 Base 上已经上线的生态项目（Bario Punks 和代币化股票组合），已运营近两年，不是极早期，也没有明确的早期参与窗口）, @panik_eth（这是创始人个人账号，只发布日常和 meme 内容，不是项目官号）, @vellbright（这是 Solana 链上游戏（idle ricochet RPG），已于 12-27 开服并有赛季和活动，属于游戏类，不符合收录门槛）, @aerholdgame（这是浏览器和 Telegram 上的 3D 城市建造游戏，通过 USDT 付费赛事运营，属于游戏类，不收）, @colonythegame（这是 Solana 链上放置策略游戏，已进入第 4 赛季，并以季前预热为主，属于游戏类且并非极早期）, @1206Devisjim（这是个人生活类账号，发布足球、日常内容，没有项目或打新信息）, @satflow（2023 年起的 Ordinals 借贷/交易市场，借贷已上线并有成交量，非极早期打新标的）, @Pelagicfyi（Elysium 代币安全检查工具，免费且无需钱包，无代币/无 mint 参与入口，属基础设施）, @extendedapp（Perp DEX 已成熟运营，XTEN 代币已发放仅剩 T&C 签署窗口，属已上线老项目）, @ord_net（◉RD 已是运营中的 Ordinals 聚合市场，推文为日常成交与藏品展示，无新发行可参与）, @Ordinal_io（2023 年老 Ordinals 平台，最新推文停在 8 月、fwing 0，非极早期活跃项目）, @superalesha（个人号（llm.asm 作者、AI/GPU 技术博主），无任何代币发行或打新参与点）, @trygamma（Gamma.io 是 2021 年成立的老牌 Bitcoin 创作者发射台/市场，最新推文停在 9 月）, @612ceros（交易所返佣 KOL 号，内容为 BTC/ETH 行情与 ETF 新闻解读，非项目官号）, @FelixWu88888（个人 KOL／TapeOut 社区线下活动主理人，内容是「一城一桌」活动复盘与自我介绍，非项目官方新发行，也无参与入口。）, @bitcoin2themars（TapeOut 社区大 V／布道者，只发信仰类中文文案与活动合影，项目 $BEM 早已发行，无新一期参与窗口。）, @JackieWu（仅 12 关注、6 条推文，内容为 2012 年前后的西班牙语旧地址链接，与加密项目无关。）, @Hyperliq（6 关注、2 条推文、时间线为空，仅蹭用 hyper liquid 名称，无可验证官号信息或官网。）, @lifofifo（ord.net（◉RD）创始人账号，平台已运行并有真实成交量与荷兰拍功能，属已上线老项目而非极早期打新。）, @CreatorBitcoin（个人创作者号，仅反复宣传「DM for access」的 Ordinal app，无公开官网、无预售/mint/白名单机制，无法参与。）, @D2_Finance（2023 年至今运行的链上衍生品策略基金（ETH++/HYPE++、XTEN 已发），本轮只是 epoch 结算与文章输出，非早期打新。）, @cryptoklotz（个人 KOL，内容是行情吐槽与「1k-100k edutainment 挑战」预告，无独立项目官网与可参与的发行。）, @_itzsammy（个人号，推文全为美国政治/民生议题讨论，与加密项目、发行均无关。）, @NatalieHol6220（TapeOut/BEM 社区建设者个人号，发活动合影与生活日常，另带 @AntNestWars 邀请码推广，非项目官方新发行。）, @maksimmoon（个人号/已上线游戏推广，非项目官方极早期打新，拒收。）, @Riowgmi（个人KOL信息图账号，无项目官号与参与入口，拒收。）, @EMPEROR158519（个人社区成员与TapeOut提案/概念，非官方项目，拒收。）, @ShadooowOnX（个人剪辑/访谈KOL，无项目官方极早期发行，拒收。）
- 404/失效 (3): @Lift, @https, @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3610)：ufNext=762, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
