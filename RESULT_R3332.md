# RESULT R3332

- 时间：2026-12-22 13:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 105（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 3、五核心栏 KW 3、Mentions 2 + 候选复核 68）
- GetXAPI: balance_total 118.982 -> 118.871 | spendUsdEst≈0.1030
- smartFollow: {"calls": 17, "newHits": 4, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2447 -> 2497 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2869587)

## 新收录 (2 张)

- useopeninterest｜Open Interest｜@useopeninterest｜打新｜focus:false｜links.x=https://x.com/useopeninterest｜官号极早期（仅 18 推）、waitlist 已开放可参与，链上风险对冲市场首发，符合新收录两条门槛
- bloomshire｜Bloomshire｜@Bloomshire_｜打新｜focus:false｜links.x=https://x.com/Bloomshire_｜

## 观察 / 拒绝

- watch (0): 无
- reject (32): @FasterMultiplay（免费开源 GTA6 联机项目，属游戏/基础设施，无官号发起的铸造、白名单或预售入口，代币仅为社区 pump 地址）, @mcoinchecker（行情与叙事评论的个人 KOL 号，非项目方，无任何铸造或参与路径）, @anandx（创始人个人号（SkyPhone），非项目官号，无代币或铸造发售）, @appllamaio（AI 应用 remix 平台，属工具基础设施，官号无代币、铸造或白名单动作）, @NullPenguin（Overtake Games 联创的个人号，闲聊为主，无项目发售信息）, @overtake_games（1v1 真钱手游对战平台，属游戏类；官号 8 月后停更，无铸造或白名单预告）, @Nodaltracesi（$NODAL 已于 12-21 在 Robinhood Chain 上线交易并进入 DexScreener，属已发币项目）, @MiraiFi（$MIRAI 已上线并运行手续费分账合约，属发币后项目，非极早期打新）, @earendilworks（AI Agent 基础设施公司，仅发布 Pi Roam 公测与种子轮，无代币或社区参与发售）, @maestrobots（）, @HyperliquidPC（）, @perptools（）, @wacky_ville（）, @hypurrworld（）, @deltaliquidity（）, @Hyperliquid_ES（）, @LayerZero_Labs（）, @Hypurr_eu（）, @CanaryFunds（已发币ETF发行商，机构资管号，非极早期打新项目）, @caleb_banister（LayerZero联合创始人个人号，非项目官号）, @entropyIO（已上线交易平台，已融资1400万并上线Hyperliquid，非极早期）, @arilitan（LayerZero前高管个人号，非项目官号）, @tradeparagon（已上线Hyperliquid的永续产品，非极早期）, @voutwallet（已上线多年的RGB钱包，非极早期打新项目）, @unvault（已上线NFT市场与发射台，非极早期）, @Greywick_hq（已发行cLTC资产，属基础设施/合规资产发行，非极早期打新）, @unitxyz（已上线Hyperliquid资产代币化层，非极早期）, @amiasmg（QED投资人个人号，非项目官号）, @HyperliquidR（Hyperliquid 研究数据媒体号（GLC_Research/FourPillarsFP 运营），仅发布财报与季报，非可参与的极早期打新项目。）, @QEDInvestors（老牌 fintech 风投机构官方号，发布行业报告与播客，非加密极早期项目且无任何 mint/预售。）, @HLglobal_（Hyperliquid 访谈/电台媒体号（HL Radio），老项目内容平台，无 mint 或可参与窗口。）, @Bakxys（LayerZero Labs CBO 个人账号，非项目官号，且 ATLAS 已正式上线，非极早期可参与。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3333)：ufNext=2497, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
