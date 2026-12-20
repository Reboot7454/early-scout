# RESULT R3237

- 时间：2026-12-20 13:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.012 -> 125.966 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 6, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 814 -> 864 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2935806)

## 新收录 (2 张)

- shrincsbook｜Shrincsbook｜@shrincsbook｜打新｜focus:false｜links.x=https://x.com/shrincsbook｜官号明示「biggest update still on the way/soon」且为测试期早期产品，仍可参与，按新门槛收录。
- fal-folio｜fal.folio｜@fal_folio｜打新｜focus:false｜links.x=https://x.com/fal_folio｜官号仅 4 推、fwing=1、有项目定位与独立链接，且推文均为 video/photo 预热，按极早期纯媒体官号铁律收录。

## 观察 / 拒绝

- watch (1): @instarbuilds（AI 机器人自我建造项目，官号极早期且有 Solana 钱包线索，但无代币/mint 或参与入口，先列观察。）
- reject (7): @otc_reserve（bio 已带 pump.fun 代币地址，时间线为机械「Desk #N acquired」交易播报，属已发币上线项目。）, @MemeManonSF（已上线 meme 币 $MEMEMAN 的宣发号，内容为持币喊单，非极早期新发行。）, @shaanspatels（Slash 员工个人号，内容为团队/差旅日常，非项目官方发新号。）, @Invent_A_Story（2014 年老号、7000+ 推的 NFT 收藏 KOL 个人号，只转述他人项目，非项目官号。）, @NostraaProo（法语体育博彩推单/返利号，非加密项目官号。）, @adammcdan（IBM 员工个人号，内容为 IBM Bob 营销，非加密项目官号。）, @syntonate（2011 年老号，音乐/数学科普与 bitECS 作者个人号，非加密发行项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3238)：ufNext=864, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
