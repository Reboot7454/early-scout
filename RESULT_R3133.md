# RESULT R3133

- 时间：2026-12-18 09:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 135.224 -> 135.072 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1848 -> 1898 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=33 nonNft=32 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=434, bytes=2931402)

## 新收录 (3 张)

- glyf-sol｜Glyf｜@Glyf_sol｜打新｜focus:false｜links.x=https://x.com/Glyf_sol｜官方账号处于极早期，只有2条推文，已有独立官网并发布预告视频和图片；用户可销毁$GLYF来认领石刻，目前仍可参与。
- meow-co0｜Meow & Co.｜@meow_co0｜打新｜focus:false｜links.x=https://x.com/meow_co0｜官号自运营 Robinhood Chain 上 2222 只 Meow NFT，WL 抽签与第二轮 Quest 仍开放可参与，属极早期可参与。
- pactolus-fi｜Pactolus｜@pactolus_fi｜Elysium 生态｜focus:false｜links.x=https://x.com/pactolus_fi｜创建仅 9 天的官号，已在 Elysium/Montra 部署自动 LP 金库且 TVL 仅 $1K 仍可存，并预告随 HyperCore 上线自动对冲金库。

## 观察 / 拒绝

- watch (4): @nftsupply（官方账号极新且只有10名粉丝，没有任何推文、官网或项目定位，仅被Discord alpha-1捕获，暂列观察。）, @Yucagg（Solana数据项目，官方账号20名粉丝、12-11创建，极早期且有官网；但仅有黑客松MEV分析，未见代币或领取，列观察。）, @WithPNL（官方账号有官网，但0条推文、无项目说明，仅被Discord alpha-1捕获，信息不足，暂列观察。）, @xlayer（账号零推文、零粉丝、无 bio 无官网，仅被第三方 WatchLink(@Swornfund) 提及，无法确认是项目官号也未见任何预告，先列观察不建卡。）
- reject (24): @RiolaAdri58499（个人生活号，推文包括红包、防封等无关内容，不是加密项目。）, @kboysen（科技公关个人账号、播客主持，没有加密打新内容，不是项目。）, @griffinjack（VC投资人个人账号，推文为AI和agents观点，非加密打新项目。）, @VieiraWarg（个人交易者账号，0条原创推文（全部为转推），不是项目。）, @jareddk（Anthropic联合创始人个人账号，推文是关于生物研究，与加密打新无关。）, @falcosc（MOA AI耳机硬件预售，用户需用美元预订，不是加密代币项目，超出打新雷达范围。）, @Tokenized99（个人号推广多款手机挖矿App，并用推荐码刷量，不是项目官号，也没有可参与的正式打新或预售。）, @RamsesExchange（老牌多链DEX，已运行至Epoch 56，属于成熟运营项目，不是极早期项目，也没有新的mint或预售可参与。）, @perptools（DEXTools 旗下永续合约DEX已正式上线并开启 Season 2 积分，属于成熟产品，不是极早期新盘。）, @MynerBtcMining（MBTC 已在 Solana/Raydium 发币上线并公开喊单，属于已发币项目，不是极早期的新打新项目。）, @crypto_ninjas（加密新闻聚合媒体号，内容只有安全与行情新闻转载，没有自营打新或可参与项目。）, @ApyPulsePro（DeFi 收益与链上数据解读号，推文都是对协议数据的点评，没有项目发行或可参与的早期打新。）, @pandorfsol（个人开发者或 KOL 账号，主要在刷 GIWA 测试网任务并自述开发开源工具，不是项目官号，也没有自身可参与的打新。）, @DogiDrc20（2023 年已经发行的 Dogecoin DRC-20 老项目，1.1 万持有者，且 DAO 治理已运行，不是早期新盘。）, @influencebyYe（个人 KOL 账号，发 GIWA 与 BNB 测试网任务和白名单自投记录，不是项目官号，也没有自身首发。）, @DEFADE_（已上线的 Solana 信号扫描工具，自称约两周前上线；内容是对第三人代币的风险分析，没有可参与的早期打新。）, @conduitxyz（企业级区块链基础设施服务商，2022 年已上线，非极早期打新机会。）, @envio_indexer（2023 年已上线成熟的链上索引/API 基础设施，非极早期项目。）, @Icebergdotcash（$ICE 已上线并持续回购分红，属已发币运行的 prop firm，非极早期。）, @inscribenow_io（2023 年成立的 OG Ordinals 发射台，已成熟运营，非极早期。）, @mempoolsurfer（个人开发者账号（Boop.it 联创），非项目官方号，不予收录。）, @xing8047（个人 KOL 号，内容为拉人头/游戏推广返佣，非项目官方号。）, @MaestroBots（2021 年成立的老牌交易机器人，功能成熟且已上线，非极早期。）, @EMPEROR158519（自称 Crypto Analysts 的个人/社区成员号，非 TapeOut/BEM 官方号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3134)：ufNext=1898, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
