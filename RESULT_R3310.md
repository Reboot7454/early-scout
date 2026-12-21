# RESULT R3310

- 时间：2026-12-22 02:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 50（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 1 + 候选复核 22）
- GetXAPI: balance_total 120.505 -> 120.452 | spendUsdEst≈0.0480
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1347 -> 1397 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=1 nonNft=1 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=371, bytes=2900399)

## 新收录 (1 张)

- k1n0-art｜K1N0｜@K1N0_art｜打新｜focus:false｜links.x=https://x.com/K1N0_art｜12-19 新号、8 粉、有独立官网 k1n0.art 且被 Discord #alpha-1 捕获，属极早期仍可参与项目，按新门槛收录

## 观察 / 拒绝

- watch (3): @qshift_ink（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号定位为在 @inkonchain 上发币的启动台并集成 DeFi，12-17 新号 46 粉、被聪明钱追踪捕获，极早期可参与，按发射台门槛收录）, @LevelsCommunity（仅有 Discord 交易社群邀请，无官网、无推文、无任何项目或开盘预告，列 watch 待其发出官宣）, @milo_labs（有独立官网 milolabs.com 但零推文、无预告、无参与入口，按新门槛仍不够收录，列 watch 待官宣）
- reject (8): @pgaff_digital（O2O Capital 联合创始人的个人 KOL/VC 号，只做 RWA、DeFi 的行业评论，并非项目官号，也没有发行或参与入口）, @SuperAppInc（旧金山 AI 多人协作应用，与加密资产以及打新、发行无关，也没有任何代币或参与入口）, @BlockScholes（机构级加密衍生品数据与研究平台，2020 年老号，只做数据订阅，无代币发行或早期参与机会）, @twilightlabs（隐私现金与抵押品跨链流通的结算基础设施，属于基础设施方向，且没有发行或早期参与线索）, @natal1e_c（个人号（VC 与硬件开源 toy 项目 Mona），内容为 3D 打印与电子 DIY，并非加密打新项目）, @SaikoHamster（$SAIKO 符文 meme 已上线并在 Magic Eden 交易，属老项目且无新发行，按已发币上线门槛排除）, @superstakefun（DogeOS 上的创作者街机平台已上线运营、有分账与排行榜在跑，属成熟游戏平台而非极早期可参与打新）, @superstakefun（项目已上线并持续运营，官方推特已发 3017 条，现为公开可玩的真钱街机游戏平台，没有 mint 或预售线索，且属于游戏类，因此不予收录。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3311)：ufNext=1397, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
