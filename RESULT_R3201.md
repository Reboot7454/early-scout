# RESULT R3201

- 时间：2026-12-19 19:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 128.583 -> 128.535 | spendUsdEst≈0.0420
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2131 -> 2181 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=423, bytes=2949148)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @DegenLegendsRH（游戏项目（Anime Tower Defense），按规则游戏不收，且已上线非极早期。）, @saprmarks（Anthropic 安全研究员个人号，非项目官号，内容为 AI 安全讨论。）, @EminAhmadov14（KOL/教育内容创作者，非项目官号，内容为多项目推广与推荐链接。）, @Prius633372（NFT 玩家/合作经理个人号，内容为日常与第三方项目提及，非项目官号。）, @0xKnownxd（NFT 内容创作者个人号，内容为第三方项目评论与观察，非项目官号。）, @ScrapCage（仅 1 条原创推文且为无意义图片，无项目定位、无预告，非可参与打新项目。）, @harborframework（AI agent 评测框架/基础设施项目，按规则基础设施不收。）, @mysterymeat（个人号（3miLabs/0x4Mica 成员），内容为个人研究与 0x4Mica 推广，非项目官号。）, @skynetinusol（Meme 代币 $SKYNETINU 相关账号，已发币上线，非极早期可参与打新。）, @p0kadevil86（Solana meme 代币推广个人号，代币已上线（pump），非极早期可参与打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3202)：ufNext=2181, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
