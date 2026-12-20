# RESULT R3228

- 时间：2026-12-20 09:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.665 -> 126.62 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 364 -> 414 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2947342)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @ar15ink（个人开发者账号，非项目官号，无明确打新或铸造公告）, @mecalor0x（土耳其 NFT 收藏与 KOL 账号，仅转述他人项目，非项目官号）, @Invent_A_Story（NFT 艺术家个人号，仅观察与转述项目，非官方项目账号）, @0x_socratic（Noir 钱包团队成员个人号，属基础设施且非新发行项目）, @csp88g（Noir 钱包增长人员个人号，非项目官号，无打新发行）, @0xBANDAL（Monad 与 Backpack 生态个人 KOL 账号，非项目官号，无发行公告）, @wormandwalnut（AI 艺术图片账号，非加密项目官号，无 mint 或发行信息）, @VerticalxAI（AI 硬件工程初创公司官号，非加密项目，仅招聘信息）, @peterdolan（Vertical 创始人个人号，非加密项目官号，无打新发行）, @authenticexit（多个产品创始人个人号，长期未更新，无加密打新发行）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3229)：ufNext=414, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
