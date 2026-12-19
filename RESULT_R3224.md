# RESULT R3224

- 时间：2026-12-20 07:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 41（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.854 -> 126.81 | spendUsdEst≈0.0390
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 164 -> 214 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2946087)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @mcquonalds（Ink 链 meme 币，$MCQ 已发币上线，多条推文仅为图片互动，无新 mint/预售可参与，暂列观察）, @ar15ink（Ink 链 dev 个人号（work.boi.market），推文极少且仅短句无媒体预告，未见成型 mint 信息，暂观察）
- reject (8): @A_cRyPtIc_one（个人 alpha 寻宝 KOL 号，内容均为他项目推荐（Aerohood、FlipBananaRH 等），非项目官号）, @gtfu_n_grind（Spaces/社区主持号，仅做第三方项目白名单抽奖，非自身项目发行方）, @BigmanOGxt（个人 mint 日历型 KOL 号，汇总他项目 mint 时间与合约，非项目方）, @mecalor0x（土耳其语个人 mint 测评 KOL 号，点评他人 Ink 链项目合约，非项目官号）, @Invent_A_Story（2014 年老号，NFT 收藏者/艺术家个人号，仅转述发现他项目，非项目方）, @Jizhang00（中文交易日记/带货 KOL 号（gmgn 邀请码），个人化内容，非项目官号）, @0xdeathx（个人生活/行情吐槽号，内容为电影评论与 BTC 观点，与打新无关）, @bokaiixu（中文 meme 币交易直播 KOL 号，带 gmgn 邀请链接，非项目方）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3225)：ufNext=214, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
