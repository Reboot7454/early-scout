# RESULT R3288

- 时间：2026-12-21 15:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 84（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 1 + 候选复核 50）
- GetXAPI: balance_total 122.079 -> 121.993 | spendUsdEst≈0.0820
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 247 -> 297 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=20 nonNft=20 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=37)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=375, bytes=2902357)

## 新收录 (1 张)

- latentphysics｜Latent Physics｜@LatentPhysics｜打新｜focus:false｜links.x=https://x.com/LatentPhysics｜极早期 AI 项目官号，有独立官网并被 Discord #alpha-1 捕获，官号已发布首条 Hello World 亮相。

## 观察 / 拒绝

- watch (2): @irvansansz（个人号推广 MEE Genesis 白名单开放（12/31 16:00 UTC 发币），非项目官号，列 watch 待官号确认。）, @xlayer（0推文、空简介、仅58关注，无官网无任何可判断线索，暂列观察。）
- reject (22): @IamVeeraa_（个人 KOL 号，内容为 AI 工具推广与推广链接，无项目官号属性。）, @Therminkdotxyz（$THERMINK 已在 Ink 上线并给出 CA、完成 dev 销毁，属已发币上线，不再收。）, @Almondgodd（个人号（Pi 员工），发布个人观点与 API 候补名单，非项目官方账号。）, @santamousesol（meme 币 $SANTAMOUSE 已给 CA 上线，属已发币上线，不收。）, @SeizeEndowments（个人号（斯坦福教授），发布个人技术评论，非项目官方账号。）, @afterpartyworld（链上游戏项目，$PARTY 已上线并持续空投活动，属游戏类，不收。）, @rootbitlang（Solana 编程语言开发工具，属基础设施且自述无官方代币，不收。）, @hydra_ai_base（Base 上 AI agent 项目 $HYDRA 已上线并销毁、有交易量，属已发币，不收。）, @LayerZero_Labs（LayerZero 官方机构号，已发币上线，非极早期打新项目）, @caleb_banister（LayerZero 联创个人号，非项目官号）, @arilitan（个人号，前 LayerZero COO，无项目官号预告）, @amiasmg（QED 合伙人个人号，非项目官号）, @QEDInvestors（老牌风投机构号，非极早期项目官号）, @Bakxys（LayerZero CBO 个人号，ATLAS 已上线非早期）, @blakecduncan（Alchemy 工程师个人号，非项目官号）, @LoopScale（已上线借贷协议，非极早期打新项目）, @HalseyHuth（Moonpay/PayBox 个人号，非项目官号）, @PayBox（已上线产品，非极早期打新项目）, @omniriskio（已是成熟运营的AI风控情报号（3565条推文），无任何可参与的打新或预售线索。）, @ryanzarick（LayerZero联合创始人个人号，个人号不收录；提及的ATLAS/Zero均已上线。）, @SteakhouseFi（2022年成立、1.3万关注的成熟金库/资管机构，非极早期项目。）, @reservoir_xyz（2022年成立的DeFi金库平台，Agua等产品早已上线数月，无早期机会。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3289)：ufNext=297, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
