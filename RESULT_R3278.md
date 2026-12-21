# RESULT R3278

- 时间：2026-12-21 10:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 58（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 122.981 -> 122.923 | spendUsdEst≈0.0560
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2864 -> 2914 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=7 nonNft=7 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=22)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2908958)

## 新收录 (2 张)

- launchonink｜Ink Launch｜@launchonink｜台子/Meme｜focus:false｜links.x=https://x.com/launchonink｜Ink 主网 ERC-20 发射台官号，创建于 2026-12-21、仅 20 条推文，极早期且产品已上线可立即参与。
- bunkerpqc｜Bunker PQC｜@BunkerPQC｜台子/Meme｜focus:false｜links.x=https://x.com/BunkerPQC｜项目是 Solana 抗量子（post-quantum）发射台，官方推特虽只发了 17 条但已在活跃更新，主网产品和 BunkerLang 均已上线，仍属极早期且可参与。

## 观察 / 拒绝

- watch (1): @sigilpq（$SIGIL 已在 launchpad 上线交易，产品偏向铭文校验工具或基础设施，官号未发布新的 mint、预售或白名单等仍可参与入口，因此列入观察。）
- reject (9): @charge_（创始人个人号，推广已在运营的 Prest 卡产品，非新项目官号，也无新发射预告。）, @L0GURT（无简介、无项目定位的个人号，推文仅表情、照片和视频，无任何项目或预告信息。）, @migo5468（个人 NFT 玩家或 KOL 号，转发他人项目（Pixelateids）内容，非项目官方号，也无新发射预告。）, @DamianoNotes（个人 AI 内容创作者或 KOL 号，售卖 AI 视频提示词，与加密打新无关。）, @sightxyz（虽然官号是新账号，但 $SIGHT 已发币并 DEX Paid(15k)，不属于发行前可参与的一级打新机会。）, @austinellismohr（生物计算科研人员的个人号，讨论神经元逻辑门论文，与加密项目或打新无关。）, @GuillaumeAIinSF（个人号，在做 Lean 数学证明验证基础设施（Left to Solve），不是加密项目，没有打新或空投线索。）, @gmi_fun（Solana 抽卡游戏项目，属于游戏类，且零推文，无任何 mint、预售等官方预告。）, @SolRanch（Solana Play-to-Earn 游戏已上线运营（RANCH 代币流通、赛事常态化），属于游戏类，不是新发行项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3279)：ufNext=2914, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
