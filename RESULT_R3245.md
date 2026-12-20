# RESULT R3245

- 时间：2026-12-20 17:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 41（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.607 -> 125.56 | spendUsdEst≈0.0390
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1214 -> 1264 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2935677)

## 新收录 (1 张)

- fuwacousin｜fuwa ($fuwa / fuwa Angels)｜@fuwacousin｜打新｜focus:false｜links.x=https://x.com/fuwacousin｜官号自己宣布 $fuwa 将在 Ink 上由 Sentrylauncher 进行 100% 公平发射，日期与 CA 待公布，属于极早期、仍可参与的项目。

## 观察 / 拒绝

- watch (1): @QNFTV_（只有 bio 写了 Coming soon；0 推文、无官网，也没有 mint 或白名单的参与线索，暂列观察。）
- reject (8): @NostraaProo（这是法语体育博彩返佣号；该账号自述是主号的提醒备用帐号，没有任何项目或 mint 预告。）, @Yizhiyangfund（这是个人 KOL 角度的喊单帐号，发帖谈的都是已上线的 solana、base 代币，不是项目官号，也没有可参与的早期打新。）, @chasers24k（该账号是 AI 模型资讯搬运与评测号，非项目官号，也没有任何代币或 mint 预告。）, @yvngxruddy2_0（该账号是创始人个人号，用来推广已上线的免费社区工具 Tessera；属于工具或基础设施，并非可参与的打新、发射。）, @MemeManonSF（这是已上线 meme 币 $MEMEMAN 的喊单号，每天发图喊持币，没有尚未开启的打新或发射环节。）, @shaanspatels（这是 Slash 的 CRO 个人高管号，只发团队日常与会议内容，既不是项目官号，也无打新预告。）, @nocktoshi（这是 Nockchain 名称服务的开发者和基础设施帐号，技术分享为主，另有 base 代币喊单，不构成可参与的早期打新。）, @Thaolarry01（这是接近十万推文的加大型 KOL、推广大使账号，内容为 AMA Hub、Amadeus、primus_labs 等软文式长贴，不是项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3246)：ufNext=1264, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
