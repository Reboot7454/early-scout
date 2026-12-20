# RESULT R3243

- 时间：2026-12-20 16:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.711 -> 125.666 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1114 -> 1164 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2935184)

## 新收录 (1 张)

- leverestagent｜Leverest｜@Leverestagent｜台子/Meme｜focus:false｜links.x=https://x.com/Leverestagent｜官号仅有1条推文，发布预告视频「每个代币即 AI Agent，Coming soon」；该账号粉丝仅1名，处于极早期，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (9): @NostraaProo（法语博彩/球赛竞猜返利号，自述是备用警示账号，并非加密项目官方推特。）, @Yizhiyangfund（2022年起运营的中文 KOL，发布代币喊单帖（solana、base 合约地址），属于个人账号，并非项目官方账号。）, @chasers24k（2015年起运营的 AI 模型资讯搬运、评测号，仅是媒体号，并非项目官方推特。）, @instarbuilds（该项目已发行 pump.fun 代币，并公开钱包采购零件，属于已经上线的实体或机器人项目，是 AI 自建机器人研究项目，并非极早期打新。）, @otc_reserve（已发行 Solana 代币（bio 中含 pump 合约地址），并且持续发布链上 Desk 竞拍记录，属于已经上线的策略资产账号。）, @MemeManonSF（该账号是 StonkFun 吉祥物 $MEMEMAN 的纯推广账号，代币已上线，既非极早期，也无可参与机会。）, @shaanspatels（这是 Slash 高管（CRO）的个人账号，发布团队日常动态，并非项目官方推特或打新标的。）, @nocktoshi（该账号是 Nockchain 生态名称服务（NNS）的开发者个人账号，项目已上线（nns.id），属于基础设施，并非极早期打新。）, @Thaolarry01（该账号是 9 万条推文的使节/内容 KOL 账号，撰写隐私、AI 项目长文，并非项目官方推特。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3244)：ufNext=1164, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
