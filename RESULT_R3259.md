# RESULT R3259

- 时间：2026-12-21 00:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 67（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 1、Mentions 0 + 候选复核 30）
- GetXAPI: balance_total 124.308 -> 124.23 | spendUsdEst≈0.0650
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1914 -> 1964 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=8 nonNft=8 | keywordSentToDs=7 | nonKwSentToDs=8 (probed=28)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=393, bytes=2920813)

## 新收录 (2 张)

- theinkinu｜Inku ($Inku)｜@TheInkinu｜台子/Meme｜focus:false｜links.x=https://x.com/TheInkinu｜12-20新建的极早期官号，定位Ink链meme「The Dog of Ink」，连续发布视频、图片预告且尚未见CA，由Discord #alpha-1捕获，符合极早期官号预告收录。
- octo-inu｜Octoinu ($OCTOINU)｜@octo_inu｜台子/Meme｜focus:false｜links.x=https://x.com/octo_inu｜12-19新建的极早期官号（tw=4、fwing=5），有独立官网octoinu.ink，并发布视频、图片预告，由Discord #alpha-1捕获，按极早期纯图视频预热官号收录。

## 观察 / 拒绝

- watch (1): @xlayer（官号0推文、无简介，仅第三方 WatchLink 提及，无法确认任何极早期发行线索，暂列观察。）
- reject (12): @AskSurplus（$Surplus V1已在Base发币上线，本轮仅为V2迁移通知，属于存量项目，不符合只收极早期新项目、只收首发这两条收录标准。）, @marksoares（这是个人账号，内容为AI开放知识倡议与donate呼吁，没有任何代币、mint或项目发行预告。）, @Ugbuericsam（个人KOL与分析师账号，发布研报、substack和生活内容，无任何项目发行或mint预告。）, @ultimateoba1（账号几乎全部为转推，唯一原创只是引用别人的推文链接，无项目定位、官网或任何预告。）, @zanarchy15（这是个人参与号，内容为打卡领取其他项目的GTD、WL及游戏互动，不是项目官号，也无自身发行预告。）, @gmi_fun（Solana上抽卡游戏项目，官号0推文、没有任何预告，且属于游戏类，按门槛不收录。）, @instarbuilds（这是AI机器人自建项目日记号，只有采购、设计内容，没有代币、mint、白名单、waitlist 等任何参与入口，不属于打新或发射台。）, @Forma_Robotics（这是机器人RaaS基础设施项目，自2026年5月后停更且无任何代币发行预告，不属于打新或发射台。）, @ohalo（农业生物技术公司（杏仁、草莓育种），与加密打新无关，且账号已多年运营。）, @a_g_e_n_c（Solana 上已上线运营的 AI 代理劳务市场，30天1.6万笔交易，属成熟产品非极早期打新。）, @perptools（DEXTools 官方永续合约 DEX，已上线并有第二季积分活动，属成熟台子非极早期打新。）, @OFTCAT_（$OFT 已发币上线并公开合约地址，正在跑 UXUY 交易campaign，属已上线 meme 老项目。）
- 404/失效 (1): @speeddialtv
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3260)：ufNext=1964, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
