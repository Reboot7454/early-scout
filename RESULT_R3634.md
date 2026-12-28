# RESULT R3634

- 时间：2026-12-28 23:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.289 -> 111.272 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1962 -> 2012 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3045741)

## 新收录 (1 张)

- zeroxagentxyz｜Zerox Agent (ZEROX)｜@ZeroxAgentXYZ｜台子/Meme｜focus:false｜links.x=https://x.com/ZeroxAgentXYZ｜3 粉 5 关、2026-12-28 新建的 X Layer AI Agent 发射台官号，人机创建入口已开放，属极早期仍可参与。

## 观察 / 拒绝

- watch (7): @realx（官号0推文，仅官网app.real.xyz与「Own the Markets」定位，无任何预告或可参与信息，暂列观察。）, @play_arda（Arda Games官号0推文、6关注，仅官网ardagaming.site，无预告无参与信息，暂列观察。）, @supplycontrol（Supply Control仅2条推文为招聘创意运营，无mint/预售/上线预告，暂列观察。）, @Book_of_Ink（Book of Ink已发$BOOK代币并上线Rabby，属已发币项目，非极早期，暂列观察。）, @heyrobinsi（HeyRobin已发$HeyRobin代币并上线staking，属已发币项目，非极早期，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期模块化发币发射台，官方号仅 63 粉 89 推，testnet 已全开放且可直接创建/交易代币。）, @kadrocash（X Layer 上 Uniswap v4 流动性工具，官号仅科普与 beta 功能，无明确打新/开盘预告）
- reject (26): @gothicsavior（个人号（Arda Games创始人），推文为个人观点闲聊，非项目官号，按规则个人号不收。）, @daniellewis（Marlowe CEO个人号，AI基础设施公司已融资2.77亿美元，非加密打新项目，按规则不收。）, @Ben__Rapport（Perfect联合创始人个人号，Perfect已发币上线并融资7000万美元，非极早期，按规则不收。）, @Perfect（Perfect已正式上线并融资7000万美元，属已发币上线成熟项目，非极早期，按规则不收。）, @ashmarkxyz（Ashmark为浏览器开放世界RPG游戏，按规则游戏类不收。）, @Bitcoin_GreenX（2024年建号的 1.5 万粉大号，时间线全是 BTC 宏观/矿业新闻，官号从未发布任何 mint、预售或上线预告。）, @Oringold_（MEME/CAS20 中文 KOL 号，自述只提供叙事角度，不是项目官号也无 mint 预告。）, @CyreneAI（已成熟运营的 Solana 发射/代币化平台（8773 粉、4837 推），无新 mint 或极早期参与窗口。）, @amiasmg（QED Investors 合伙人个人号，仅转发与 VC/Fintech 评论，非项目官号。）, @ethnimbus（以太坊 Nimbus 客户端开发团队，属基础设施团队官号，不属打新标的。）, @POXT_Official（项目已官宣全球正式上线，主打 AI 短剧分发与线下沙龙补贴，无代币 mint 或极早期参与窗口。）, @QEDInvestors（老牌 Fintech 风投机构官号，内容为行业报告与合伙人文章，不是可参与的打新项目。）, @cartnx_ltd（尼日利亚本地电商 marketplace，仅 Web2 候补名单，无代币或链上打新机制。）, @miningchamp（PoW 矿池聚合/分析工具，属基础设施，非打新项目）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号）, @Satmint_（$SMINT 已发币上线并公布 CA，非极早期未开盘项目）, @LayerZero_Labs（LayerZero 官方实体号，已成熟项目，非极早期）, @ZeroxAgent_XYZ（$ZEROX 已发币并公布 CA，非极早期未开盘）, @blakecduncan（Alchemy 工程师个人号，非项目官号）, @LoopScale（已上线成熟借贷协议，非极早期打新）, @HalseyHuth（Moonpay/PayBox 团队成员个人号，非项目官号）, @PayBox（已上线成熟产品（iOS/Android/Web 多端），非极早期打新）, @kleffew94（个人号（x402 作者、投资人），非项目官号，无任何新币或打新预告，按门槛属个人号不收。）, @HODLonAnubis（$HODL 已在 OFTFUN 发币上线并上 CoinGecko、官网加游戏板块，属已上线老 meme，非极早期可参与阶段。）, @AstraCoreGlobal（AstraCore Wallet 是已成型的钱包/DEX 基础设施号（2023 年创建），推文只是推广第三方 $CALLDOG 白名单，非自身极早期打新。）, @Anubis_Labs（Anubis Labs 为 2022 年建立的生态孵化/资本机构号，仅发品牌与运营内容，无自身 mint 或极早期预售可参与。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3635)：ufNext=2012, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
