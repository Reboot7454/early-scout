# RESULT R3004

- 时间：2026-12-15 16:57 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 132（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 3、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 17.048 -> 16.868 | spendUsdEst≈0.1300
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1632 -> 1682 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=58 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2819938)

## 新收录 (4 张)

- etchlana｜Etchlana｜@etchlana｜台子/Meme｜focus:false｜links.x=https://x.com/etchlana｜官号新注册（23 粉）且官网 etchlana.fun 已上线，Solana 原生 Runes 蚀刻发射台并已发布 CA，极早期可参与。
- tryancora｜Ancora｜@TryAncora｜打新｜focus:false｜links.x=https://x.com/TryAncora｜官号新注册（10 粉）并宣布在 Robinhood Chain 上线，$ANCORA 已发、dev 份额已烧，极早期可参与。
- quoinmarkets｜Quoin｜@quoinmarkets｜打新｜focus:false｜links.x=https://x.com/quoinmarkets｜官号新注册（68 粉）且官网 quoin.markets 活跃，$QUOIN 已发、手机端交易预告 Soon，Robinhood Chain 上极早期可参与。
- uwbcapital｜UWB Capital｜@UWBcapital｜打新｜focus:false｜links.x=https://x.com/UWBcapital｜官号 bio 自报「Coming Soon...」，创建仅 2 天、19 关注，属尚未开盘的极早期项目，按新规收录。

## 观察 / 拒绝

- watch (6): @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布 Tolly RGB 发射台在 Bitcoin signet 上线，仍处测试网可参与，属极早期打新。）, @wickbacktrade（官号零推文，仅 bio 描述 Hyperliquid 清算保险池，无任何预告或参与入口。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布 DogeOS 上可编程代币发射台 PAWUP 已就绪，处 Chikyū 测试网，极早期可参与。）, @outrun_market（官网 outrun.market 与 Solana 定位在，但时间线 6 条全为转推，官号自己未发任何预告或参与入口，暂列观察。）, @oonacompany（仅 37 关注、0 推文、无官网、无任何预告，虽极早期但看不到可参与路径，列观察。）, @BARRIERest2026（9 关注、0 推文、无官网，bio 仅「barrier-ing things」，官号尚未发任何预告，列观察。）
- reject (24): @tristan_cte（个人创始人号（pancake.ai），非项目官方号且无代币发行/预售活动。）, @abitzamines（个人 KOL 号（MAYC 玩家），仅助推 BloxBroker NFT mint，非项目官方号。）, @explabsai（YC 系 AI 网关基础设施，无代币发行/预售，非打新标的。）, @0xpips_（个人号且时间线全为转推，无任何自身项目预告或发行线索。）, @divikkk1（个人号运营 $LAST 投票游戏，非项目官方号且已发币，非极早期打新。）, @jack__sanford（个人号（Sherlock CEO），谈安全审计话题，非打新项目官号。）, @HamXspace（自述为 HamX 粉丝号（非官方），且 HAMX 已在 pump.fun 发币上线，非极早期。）, @bitflow（Stacks 上成熟 DEX，已发币上线多年，非极早期打新。）, @crypto_ninjas（加密新闻媒体号，非项目官号，不收录。）, @pantheonvaults（已上线运营的创作者指数金库平台，非极早期打新。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号。）, @_wayland（私募股权二级市场平台，已上线 Neuralink 交易，非加密打新。）, @arilitan（前 LayerZero COO 个人号，非项目官号。）, @GraniteBTC（已上线运营的 BTC 借贷协议，积分计划已运行，非极早期。）, @PinkBrains_io（DeFi 内容工作室/媒体号（2023 年建号、15k 关注），发周报与文章，不是待参与的早期项目。）, @amiasmg（QED Investors 合伙人的个人号，内容为金融科技投资观点与转发，非项目官号。）, @QEDInvestors（2016 年建号的老牌 fintech 风投机构官号，非加密打新项目。）, @Bakxys（LayerZero Labs CBO 的个人号，内容为转推与个人观点，非项目官号。）, @VelarBTC（2023 年建号的 Bitcoin DeFi 老项目，$VELAR 已发币，近期为 PerpDEX 漏洞与回购公告。）, @LayerZero_Labs（LayerZero 官方已发币（ZRO）的成熟项目，本轮仅公告从市场增持 $10m ZRO，非打新标的。）, @one_bns（Stacks 上的 BTC 域名/身份项目，2023 年已上线运营，是成熟老项目；官号仅发日常和生态营销，无新 mint、预售或早期参与窗口。）, @blakecduncan（该账号是个人工程师账号（Alchemy 员工，曾在 ZeroDev 和以太坊基金会），并非项目官方号，无代币发行或打新预告。）, @ArkadikoFinance（2021 年上线的 Stacks 稳定币协议（USDA），是成熟老项目，官号只做金库健康提醒和文档科普，无新发行或早期参与窗口。）, @LoopScale（这是 Solana 已上线且规模较大的订单簿借贷协议，近期还因攻击暂停部分金库，属于成熟老项目，官号无任何新发或预售预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3005)：ufNext=1682, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
