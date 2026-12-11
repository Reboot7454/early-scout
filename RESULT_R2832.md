# RESULT R2832

- 时间：2026-12-12 02:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 9.882 -> 9.735 | spendUsdEst≈0.1380
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2383 -> 2433 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=67 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=423, bytes=3116085)

## 新收录 (1 张)

- sixfamilydotfun｜SixFamily｜@SixFamilydotfun｜台子/Meme｜focus:false｜links.x=https://x.com/SixFamilydotfun｜极早期多链发射台（12-01 新建、15 推、26 粉），官号自述 SIX Launchpad 且发币/领费入口已开放，仍可参与；按发射台规则收录。

## 观察 / 拒绝

- watch (4): @Frogtoshi_（bitcoinfrogs 创作者个人号，最新仅视频无项目预告文字，非项目官号）, @foryoustd（NFT 艺术家个人号，提及他人 free mint 项目但非项目官号）, @with_lumina（极早期金融基础设施官号，仅 1 条介绍推文，无 mint/参与入口）, @ZeroKnownHQ（Robinhood Chain 代币安全基础设施（API/报告已自服务上线），$ZKN v2 尚未开盘，暂列观察。）
- reject (29): @alphabatkim（个人号，内容为韩国公益广告与零散项目推广，非项目官号）, @PatmetaX（研究员/KOL 号，内容为他人项目点评与转发，非项目官号）, @Fatcatpluss（零推文、零信息，无法确认项目与可参与性）, @Rzndao（WL 抽奖/GTD 分发聚合号，非项目官号本身）, @benshapiroau（量子科研个人号，内容为观点评论，非打新项目）, @tori_finance（已上线运行的机构收益产品，非极早期打新）, @athinkingape（游戏工作室企业号，非打新项目）, @BreathOfEstova（Monad 像素 MMORPG，Public Alpha 已上线，属游戏且非极早期打新。）, @miningchamp（PoW 矿池聚合分析平台，已上线运营，属基础设施工具。）, @crypto_ninjas（加密新闻研究媒体，非项目官号，不属极早期打新。）, @QMSNetwork（后量子 L1 项目，测试网与开发者计划开放，属基础设施非打新。）, @rCOMSDEP（加纳负责任合作采矿计划，传统政府矿业项目，非加密打新。）, @perpupfun（Solana 永续市场协议，代币已主网上线，属已发币项目。）, @LayerZero_Labs（LayerZero Labs 官方号，ZRO 已上线，老项目非极早期。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，不收。）, @Dogepay_DRC20（Doge 链 DRC-20 项目，$DPAY 与市场已上线，老项目。）, @arilitan（前 LayerZero COO 个人号，非项目官号，不收录。）, @amiasmg（QED 合伙人个人号，只发 fintech/AI 评论与转推，不是项目官号，也没有可参与的打新入口。）, @QEDInvestors（老牌 fintech VC 机构号，只发行业报告和播客，不发行任何项目。）, @Bakxys（LayerZero CBO 个人号，宣传 ATLAS 已上线，无新的可参与发行。）, @blakecduncan（Alchemy 工程师个人号，讨论后量子与监管政策，非项目官号。）, @LoopScale（Solana 借贷协议已上线并发行代币，属成熟 DeFi，不是极早期可参与项目。）, @trnchfun（Elysium/Robinhood Chain 交易终端已正式上线，属工具型产品，不是新发行项目。）, @HalseyHuth（MoonPay/PayBox 开发者个人号，AI Agent 技术讨论为主，非项目官号。）, @PayBox（AI Agent 钱包已上 iOS/Android/桌面/网页，属成熟上线产品，非极早期。）, @flarememecoins（Flare 链上 meme 数据核查/科普号，非项目方官号，无 mint 或预售参与入口）, @newonpolsia（Polsia 平台新应用告示聚合号，非加密打新项目，无代币或 mint 预告）, @omniriskio（AI 风控情报工具营销号，无代币发行、无 mint 或白名单可参与）, @ryanzarick（LayerZero 联合创始人个人号，按规则个人号不收录）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2833)：ufNext=2433, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
