# RESULT R3198

- 时间：2026-12-19 18:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 59（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 2 + 候选复核 22）
- GetXAPI: balance_total 128.754 -> 128.692 | spendUsdEst≈0.0570
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1981 -> 2031 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=3 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=19)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2952295)

## 新收录 (2 张)

- rattleclient｜Rattle｜@RattleClient｜台子/Meme｜focus:false｜links.x=https://x.com/RattleClient｜12-19 新号（tw=37、fwing=1），自研 Solana 编译器与官网上线，官号正筹备 launchpad，属极早期仍可参与的发射台与工具项目。
- enclavebtc｜Enclave｜@enclavebtc｜台子/Meme｜focus:false｜links.x=https://x.com/enclavebtc｜12-17 新号（tw=4、fwing=3），官号发视频预告 Bitcoin L1 RGB 代币发射与交易平台「Mainnet Soon」，极早期仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (10): @Memestonk_SF（2024 年老号，仅有 meme 图或视频与口号，无任何 mint、预售或开盘预告，无法参与。）, @MazeOfGains（Ink 上的迷宫链游，属游戏类硬排除，非打新或发射台。）, @saprmarks（Anthropic 研究员个人号，内容为 AI 安全文章，非加密打新项目。）, @EminAhmadov14（个人 KOL 号，转发各类 NFT 与 mint 并带邀请链接，不是极早期项目官号。）, @harborframework（开源 AI Agent 评测框架（与 Google 合作 ATIF），属 AI 基础设施，非加密打新。）, @mysterymeat（个人号（0x4Mica 成员）转发产品信息，按规则个人号不收；相关发射应跟踪项目官号 @0x4Mica。）, @skynetinusol（meme 衍生号，$SKYNETINU 已上线，以段子或视频为主，无新发射与参与窗口。）, @p0kadevil86（2021 年个人 KOL 号，只推广已有 $Donut 代币的 Telegram 贴纸，非极早期项目官号。）, @spinor_（个人号，仅评论 Elysium 与 Montra 叙事，无 On testnet 或具体部署公告。）, @spinor_（这是个人评论型 KOL 账号，不是项目官方账号；推文仅评论 Hyperliquid、Elysium 与 MontraXYZ 的叙事，没有 mint、预售或可参与入口，且该账号被标记为 KW_TierD(GO盘)。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3199)：ufNext=2031, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
