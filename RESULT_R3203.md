# RESULT R3203

- 时间：2026-12-19 20:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 46（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 128.485 -> 128.435 | spendUsdEst≈0.0440
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2231 -> 2281 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=17)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=424, bytes=2951103)

## 新收录 (2 张)

- memestonk-sf｜Memestonk｜@Memestonk_SF｜台子/Meme｜focus:false｜links.x=https://x.com/Memestonk_SF｜极早期项目官方号（fwing=7、有独立官网），高频视频/图片预热，符合极早期官号收录。
- usemanevia｜Manevia｜@usemanevia｜台子/Meme｜focus:false｜links.x=https://x.com/usemanevia｜项目官方号极早期（tw=47、fwing=4），已开保证名额、MNV-20名单上线，官号预告首日开放，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (8): @saprmarks（Anthropic AI安全研究者个人号，内容为AI治理文章，与打新无关。）, @EminAhmadov14（加密货币交易者/教程类KOL个人号，仅转发点评他人项目，非项目官方号。）, @Prius633372（NFT玩家/合作经理个人号，仅点评他人free mint，非项目官方号。）, @0xKnownxd（NFT内容作者个人号，点评他人项目铸币，非项目官方号。）, @mysterymeat（个人号推广@0x4Mica的x402 RPC基础设施，非项目官号且属基础设施类，不收。）, @skynetinusol（系@skynetonsol衍生仿盘号，$SKYNETINU代币已存在，非原始官方项目号。）, @p0kadevil86（社区shill号，推广已上线pump.fun代币$Donut，属已发币项目和社区推广。）, @0xsipu（小额KOL个人号，评议他人项目为主，非项目官方号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3204)：ufNext=2281, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
