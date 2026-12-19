# RESULT R3205

- 时间：2026-12-19 21:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 128.374 -> 128.326 | spendUsdEst≈0.0420
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2331 -> 2381 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2954985)

## 新收录 (2 张)

- qsharkworld｜Quantum Shark｜@Qsharkworld｜打新｜focus:false｜links.x=https://x.com/Qsharkworld｜项目官方推特（2026-12-08 新建、fwing 仅 2），bio 明示以太坊铭文「Play to mint」，极早期且仍可参与，符合新收录两条门槛。
- coupon-finance｜Coupon Finance｜@Coupon_Finance｜GIWA｜focus:false｜links.x=https://x.com/Coupon_Finance｜项目官方号（官网 couponfinance.app、tw 仅 1、fwing 2），定位 GIWA 生态固定利率台子，12-19 首发视频公告，属极早期 GIWA 生态。

## 观察 / 拒绝

- watch (0): 无
- reject (8): @EminAhmadov14（个人交易员/KOL 号（14996 推），内容是转述与推荐别人项目，非项目官号。）, @Prius633372（个人 NFT 玩家/Collab 经理号（34313 推），转发他人 free mint，非项目官号。）, @0xKnownxd（个人内容作者/NFT 交易者号，点评他人合集，不属于项目官方推特。）, @mysterymeat（个人开发者账号，推广自家基础设施（x402 按次付费 RPC）且为闭测，非打新向项目官号。）, @skynetinusol（围绕已上线 Solana meme 币 $SKYNETINU 的喊单账号，非未发币的极早期项目。）, @p0kadevil86（个人号喊单已在 pump.fun 上线的 Solana meme 代币，非项目官号也非未开盘。）, @0xsipu（个人小号自称 early meme/tek 玩家，内容是给他人项目写评述，非项目官号。）, @Kyotoplacet0p（个人碎片化发言账号，无任何项目、mint 或可参与线索。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3206)：ufNext=2381, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
