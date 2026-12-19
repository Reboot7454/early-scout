# RESULT R3200

- 时间：2026-12-19 19:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 128.632 -> 128.588 | spendUsdEst≈0.0410
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2081 -> 2131 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=423, bytes=2949009)

## 新收录 (1 张)

- sid-9000｜SID 9000｜@SID_9000｜打新｜focus:false｜links.x=https://x.com/SID_9000｜项目官号，ETH 全链上 SVG、面向 agent 的 CC0 NFT，官号连发 soon/Dropping in Dec 且已公布 glitch 机制，仍可参与

## 观察 / 拒绝

- watch (1): @ScrapCage（有独立官网与 @inkonchain 定位但无任何 mint、预售或上线预告，暂无参与动作，列观察）
- reject (8): @damilola_0x（个人开发者日常吹水与骂人帖，无任何项目、官网或打新动作）, @saprmarks（Anthropic 安全研究负责人，AI 政策与安全议题个人号，与加密打新无关）, @EminAhmadov14（个人内容创作者/KOL，发他人项目推广与返利链接，非项目官号）, @Prius633372（NFT 合作经理/个人 KOL 号，转发他人 freemint 信息，非项目官方）, @0xKnownxd（内容创作者个人号，发他人项目点评与白名单检查信息，非项目官号）, @harborframework（AI agent 评测/轨迹格式开源框架，属基础设施，无代币无 mint）, @mysterymeat（个人号（3miLabs/0x4Mica 成员），推广旗下 x402 RPC 产品而非独立项目官号，且非可参与打新）, @skynetinusol（bio 已挂出合约地址，代币已上线，属已发币 Meme 马甲号）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3201)：ufNext=2131, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
