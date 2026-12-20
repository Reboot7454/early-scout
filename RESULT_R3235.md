# RESULT R3235

- 时间：2026-12-20 12:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 54（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 126.124 -> 126.066 | spendUsdEst≈0.0520
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 714 -> 764 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=4 nonNft=4 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=21)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=412, bytes=2942302)

## 新收录 (1 张)

- worglprotocol｜Worgl Protocol｜@worglprotocol｜台子/Meme｜focus:false｜links.x=https://x.com/worglprotocol｜官号极早期（新建、tw=3、fol 166）且为项目主体，WORGL 为 Solana 上无 admin key 的不可变程序，官方刚上线 x402 机器支付功能并引导用户直接参与，属于仍可参与的极早期项目。

## 观察 / 拒绝

- watch (0): 无
- reject (12): @coal_alarm（账号已建两年多（tw 4906），挂接智能关注，但近期推文全是无文字视频短链，没有项目定位，也没有任何 mint、预售或发行信号，不符合已确认官号早期预告的条件。）, @ArrakisFinance（2022 年建立，已发币运营多年，主体是链上做市商，近期内容是 TGE 指南与合作解读，不属于极早期新收录对象。）, @Invent_A_Story（该账号是艺术家/NFT 收藏者的个人号，推文只是在观察并转述别人家的早期 mint，没有自己的项目，也没有官方发行预告，所以个人号不收录。）, @NostraaProo（该账号是法语体育博彩投注的提醒副号，内容为赛事 BET 与抽奖，与加密打新无关。）, @0xBANDAL（该账号是 Monad 生态 KOL，绝大部分内容是转推，原创只是日常闲聊；它没有自有项目，也没有发行或参与线索。）, @wormandwalnut（账号是发布 Midjourney 生成的图像艺术号（tw 1058，非极早期），没有代币、mint 或项目发行信号。）, @VerticalxAI（该项目是传统 AI 招聘/工程师创业公司（融资 1500 万美元，并正在招聘），没有代币、mint 或预售，属于基础设施或公司项目，不收录。）, @peterdolan（该账号是 Vertical 创始人的个人号，内容为融资与招聘宣传，不是项目官号，也没有发行线索。）, @authenticexit（该账号是连续创业者/创始人的个人号，推文稀疏，最新活动停留在 9 月，没有新项目发行或参与线索。）, @ohalo（农业生物科技公司（杏仁、草莓育种），发的是新闻稿与作物进展，无代币、无 mint/预售预告，不属加密打新。）, @nairaprop（尼日利亚 CFD/合成品自营交易公司（Prop Firm），推文为圣诞折扣与交易赛促销，非加密早期发射或打新。）, @speeddialtv（科技新闻播客（YouTube/Spotify，De'Longhi 赞助），内容是访谈与话题剪辑，非加密项目或发射台，无任何可参与的打新动作。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3236)：ufNext=764, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
