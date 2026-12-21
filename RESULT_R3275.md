# RESULT R3275

- 时间：2026-12-21 08:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 45（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 123.195 -> 123.149 | spendUsdEst≈0.0430
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2714 -> 2764 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=384, bytes=2911155)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @0xDamah（个人KOL/内容号，转发他人项目WL与CA喊单，非项目官方号）, @charge_（Prest 已上线运营的加密卡/支付产品，非极早期打新）, @L0GURT（无项目定位与预告，仅零散图片/视频，非可参与打新）, @migo5468（个人号，仅转发他人项目 Pixelateids，非项目官方）, @DamianoNotes（AI内容创作/教程类个人号，与加密打新无关）, @sightxyz（$SIGHT 已发币上线（Dex Paid 15k），非极早期）, @austinellismohr（个人科研号，生物神经元计算论文，非加密项目）, @gmi_fun（Solana 抽卡游戏，游戏类不收，且无官号推文）, @SolRanch（Solana Play-to-Earn 游戏，游戏类不收）, @runeworldfun（像素 RPG 游戏，游戏类不收）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3276)：ufNext=2764, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
