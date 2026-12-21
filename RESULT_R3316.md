# RESULT R3316

- 时间：2026-12-22 05:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 47（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 22）
- GetXAPI: balance_total 120.167 -> 120.114 | spendUsdEst≈0.0450
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1647 -> 1697 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=3 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=11 | dsFallback=false
- docsSynced: true (candidates=358, bytes=2881723)

## 新收录 (1 张)

- tapdotfamily｜Tap｜@tapdotfamily｜打新｜focus:false｜links.x=https://x.com/tapdotfamily｜项目官号仅2推(粉丝5)且已发预告视频「Soon, you'll play it」，BNB Chain 上 tap 式预测市场仍可参与，符合极早期官号预告收录。

## 观察 / 拒绝

- watch (2): @milo_labs（0推文、无简介，仅有官网与纽约定位，无任何官号预告或参与信号，暂列观察待其发声。）, @milo_labs（该账号零推文、简介为空，只有官网 milolabs.com 和极少的关注者，信息严重不足，仍无法判断项目；因此列入观察。）
- reject (18): @0xundess（个人号，靠代打 mint 机器人拉客与收费，非项目官号，亦非打新标的。）, @OntorWeb（个人账号自述重建账号经历，无项目产品或发行信息。）, @pushcreator（Web3/AI 品牌创作者分发平台已上线，属营销基础设施而非极早期打新标的。）, @Gathi32（2021年老号个人 NFT 收藏者，纯收藏评论与转推，非项目官号。）, @BlockScholes（机构级加密衍生品数据研究机构，2020年老号且有 Bloomberg 分发，非早期项目。）, @twilightlabs（隐私支付/抵押品跨链基础设施项目，仅发一句观点无任何发行或参与信号。）, @natal1e_c（个人号，内容为开源自制迷你电脑硬件日志，与加密打新无关。）, @LevelsCommunity（0推文、仅 Discord 交易社群引流，无项目、代币或发行线索。）, @VibeCoinOnAnon（DogeEVM 上已上线的 meme 币(Vibecoin)账号，2850推偏成熟，非极早期新标的。）, @0xundess（这是个人 KOL 和代打 bot 服务号，主要发布 mint 战绩与 Discord 邀请，不是项目官号。）, @OntorWeb（这是个人账号，因为旧号被封而重建，推文内容是自我介绍，没有项目或打新信息。）, @pushcreator（这是面向创作者与品牌的分发网络工具，属于基础设施；官号已经宣布“Push is live”，并且没有代币、预售或挖矿参与路径。）, @Gathi32（这是 NFT 收藏者或 KOL 账号，推文以转推和收藏盘点为内容，没有项目发行信息。）, @BlockScholes（这是机构级加密衍生品数据与研究媒体，属于行情和研究类，不是打新项目。）, @twilightlabs（这属于隐私支付或抵押品的跨链基础设施；官号只有理念类推文，没有代币发行、积分或预售等参与入口。）, @natal1e_c（这是个人账号，内容为白天做 VC、晚上做硬件 DIY；它既不是项目官号，也与打新无关。）, @LevelsCommunity（这是 Discord 交易社群账号，没有推文，也没有项目发行或参与信息。）, @VibeCoinOnAnon（Vibecoin 是已经发行的 meme 币社区号，有 2850 条推文；它主要在蹭 DogeOS 主网和 SpaceX 热点，既没有新 mint，也没有仍可参与的窗口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3317)：ufNext=1697, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
