# RESULT R3199

- 时间：2026-12-19 18:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 46（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 128.687 -> 128.636 | spendUsdEst≈0.0440
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2031 -> 2081 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=16)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=425, bytes=2951143)

## 新收录 (1 张)

- mazeofgains｜Maze of Gains｜@MazeOfGains｜打新｜focus:false｜links.x=https://x.com/MazeOfGains｜极早期游戏官号（tw=32、fwing=2），有独立官网与预告视频，宣布迁移至 Ink 链并「soon」重开，仍可参与。

## 观察 / 拒绝

- watch (2): @mysterymeat（个人号，提及 0x4Mica x402 RPC 闭测与「very soon」预告，但非项目官号，列观察。）, @Memestonk_SF（Meme+股票主题官号，有官网与视频预热但无明确 mint/开盘预告，列观察。）
- reject (7): @saprmarks（Anthropic 安全研究员个人号，内容为 AI 安全政策讨论，非加密打新项目。）, @EminAhmadov14（KOL/教育内容创作者，推文为 NFT 与项目推广及推荐链接，非项目官号。）, @Prius633372（NFT 社区/合作经理个人号，内容为日常与转推他人项目，非项目官号。）, @harborframework（AI agent 评测框架开源基础设施，非加密打新项目。）, @skynetinusol（已发币 $SKYNETINU 的 meme 号，内容为代币喊单，非极早期未开盘项目。）, @p0kadevil86（个人号，内容为 Solana meme 代币喊单与 TG 贴纸推广，非项目官号。）, @0xsipu（自称 meme 早期玩家的小号，内容为项目点评与喊单，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3200)：ufNext=2081, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
