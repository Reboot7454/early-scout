# RESULT R3229

- 时间：2026-12-20 09:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.62 -> 126.576 | spendUsdEst≈0.0420
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 414 -> 464 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2947867)

## 新收录 (1 张)

- ukiyo-rh｜ukiyo｜@ukiyo_rh｜打新｜focus:false｜links.x=https://x.com/ukiyo_rh｜项目自身官号，「3333 ukiyo on @RobinhoodCrypto」定位明确，官号连发影片预告（ukiyo takeover / long live nfts），极早期仍属可参与阶段；无公开钟点不影响收纳。

## 观察 / 拒绝

- watch (0): 无
- reject (9): @mecalor0x（土耳其语行情/打新 KOL 的个人号，内容是自述 mint 体验与带 ref 拉人，不是项目官号。）, @Invent_A_Story（NFT 收藏者个人号，反复说「keeping an eye」「just be early」，不指向自己发行的项目。）, @0x_socratic（个人创始人号，主体是 @noir_wallet 隐私钱包与 SDK 基础设施，非极早期打新项目。）, @csp88g（noir_wallet 的增长岗个人号，内容为科普长贴与项目宣传，非项目官号、非打新。）, @0xBANDAL（Monad/Backpack 生态刷量个人号，9 万推文 18 转推，无自有项目与预告。）, @wormandwalnut（个人 AI 绘画号，连续贴 Midjourney 图片，无项目定位、无官网、无任何 mint/预售预告。）, @VerticalxAI（AI 硬件自主工程师初创公司官号，招聘与融资内容，非加密打新项目。）, @peterdolan（Vertical 创始人个人号，宣布 $15m 融资与招聘，非打新项目官号。）, @authenticexit（AI 内容公司创始人个人号，含 uncensored.com/datasetai 宣传，最近推文停更在 9 月，非打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3230)：ufNext=464, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
