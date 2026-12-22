# RESULT R3333

- 时间：2026-12-22 14:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 56（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 2、Mentions 0 + 候选复核 28）
- GetXAPI: balance_total 118.867 -> 118.809 | spendUsdEst≈0.0540
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2497 -> 2547 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=6 nonNft=4 | keywordSentToDs=4 | nonKwSentToDs=10 (probed=18)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2869734)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (14): @meowi_org（$MEOWI 已发币上线并出现 ATH 行情，属已上线 meme 项目，非极早期打新。）, @appllamaio（AI 应用 taste layer 工具/基础设施，非打新或发射台，无代币或 mint 线索。）, @NullPenguin（个人号（Overtake 联合创始人），非项目官号，不收。）, @overtake_games（游戏平台项目，按规则游戏类不收，且无 mint/预售线索。）, @Nodaltracesi（$NODAL 已于 12-21 17:00 UTC 在 Robinhood Chain 上线交易，属已发币项目。）, @MiraiFi（$MIRAI 已上线并有 creator fee 分账与借贷产品运行，属已发币项目，非极早期打新。）, @earendilworks（AI agent 基础设施公司（Pi Roam/Radius），已宣布种子轮，非打新或发射台。）, @theinkucat（$INKU 已上线 DexScreener 并申请 CoinGecko 收录，属已发币 meme。）, @anandx（个人号（SkyPhone 开发者），非项目官号，不收。）, @sloptokme（AI agent 社交平台，$SONA 已上线 DexScreener，属已发币产品，非极早期打新。）, @wacky_ville（Wackyville 是已上线并持续成交的 NFT 收藏系列（OpenSea 二级、1/1 成交 1.6 WETH）。不属于仍可参与的极早期项目或打新预算，因此不收录。）, @energy_0x（Energy 是个人创作/KOL 号，内容为视频剪辑、UGC 接单与转发路人推文，无项目、无发射或参与入口。）, @cryptomedics01（JAMAL 是个人 Web3 增长/社区运营 KOL，推文为生活日常与喊单，无官方项目与可参与发射。）, @xlayer（该账号无推文、无简介、无官网，仅有 58 关注，账号注册于 2014 年，疑似闲置或抢注号，无任何项目证据或可参与信息。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3334)：ufNext=2547, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
