# RESULT R2911

- 时间：2026-12-13 18:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 36.448 -> 36.282 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 99 -> 149 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=77 nonNft=66 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=409, bytes=2914088)

## 新收录 (2 张)

- visorsyndicate｜Visor Syndicate｜@VisorSyndicate｜打新｜focus:false｜links.x=https://x.com/VisorSyndicate｜官号明确预告 Mint plans in the works 并开放 Discord，极早期可参与
- loxostravos｜Loxostravos｜@LoxoStravos｜打新｜focus:false｜links.x=https://x.com/LoxoStravos｜极早期官号（tw=2、fwing=2）发布西部题材预告图并开放合作，属官号自身预热

## 观察 / 拒绝

- watch (3): @rohunvora（创始人个人号推广Paste交易研究产品，有官网与视频，但非项目官号且无代币/参与发售）, @JetJadeja（创始人个人号推广tiny.xyz交易beta，有官网且经Discord alpha捕获，但非项目官号、无代币发售）, @BlowFlyHQ（NFT项目开放合作，但无明确mint预告与钟点）
- reject (26): @duitkripto（个人KOL号，非项目官号，无任何发币或参与入口）, @kaepora（应用密码学学者个人号，讨论AI与密码学政策，无项目发售）, @WhatMathMeans（理论物理学者个人号，讨论物理论文，与加密打新无关）, @HoodRichies（NFT/KOL转发抽奖号，非项目官号，无自身发售）, @TelcoinTAO（Telcoin老项目运营实体官号，成熟组织非极早期）, @sadbryce（基础设施公司Turnkey联创个人号，成熟infra非极早期打新）, @swunicorn（个人号，前Uniswap成员构建creatorgen，生活/活动分享为主，无发币）, @tj_littlejohn（个人号，构建iPhone agent产品tapkit，日常随笔无发币线索）, @longbowlend（Robinhood Chain 借贷协议已上线运营，非打新且非极早期）, @pennywhaleio（已发币上线279天的 GameFi 挖矿项目，非极早期）, @crypto_ninjas（新闻资讯媒体号，非项目官号）, @BitMask_App（RGB 钱包基础设施，GOAT mint 已结束，非极早期打新）, @RogueInfra（Zcash 矿池运营方，非打新项目）, @0xHedgehood（已上线代币化股票期权协议，非极早期打新）, @newonpolsia（平台新用户公告聚合号，非单一项目官号）, @RGB_Bitcoin（RGB 协议资讯/资源号，非极早期打新项目）, @rooqtrade（已发币 $ROOQ 并上线测试的隐私永续 DEX，非极早期）, @SaimunSiam03（个人KOL号，非项目官号，仅推广TapeOut生态）, @pantheonvaults（已上线运营的创作者指数金库项目，非极早期打新）, @AbsurdbunnyABSB（已发币上线项目，内容为新闻搬运与喊单）, @NoosProtocol（已发币运营的AI Agent项目，非极早期）, @Payward（Kraken母公司成熟金融集团，非打新项目）, @cmnetwork112（手机云挖矿平台，属挖矿类且已运营）, @qivaliseu（欧洲银行欧元稳定币项目，非打新且早期2027才开放）, @Anchorage（成熟数字资产托管机构，非打新项目）, @RWA_xyz（成熟RWA数据平台，2022年创建且无任何mint/预售/白名单，不符合极早期可参与门槛。）
- 404/失效 (1): @Authorize
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2912)：ufNext=149, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
