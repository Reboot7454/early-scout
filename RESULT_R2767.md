# RESULT R2767

- 时间：2026-12-10 17:41 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 75（SmartFollow 18、UF 批量 0 次覆盖 50 号、Must 0、ThinWatch 批量 0、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 46）
- GetXAPI: balance_total 20.028 -> 19.956 | spendUsdEst≈0.0730
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2250 -> 2300 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=34 | keywordSentToDs=23 | nonKwSentToDs=0 (probed=32)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=474, bytes=3625661)

## 新收录 (1 张)

- proto-xyz｜Proto｜@proto_xyz｜台子/Meme｜focus:false｜links.x=https://x.com/proto_xyz｜官号开放 beta 候补名单，属官号确认、仍可参与的极早期预测市场项目

## 观察 / 拒绝

- watch (3): @QwaddlePad（官号仅宣布建设中，无 mint/白名单等可参与入口，暂列观察）, @OffworldPrivacy（隐私 DeFi 基础设施，官号无原创预告仅转推，暂列观察不建卡）, @unigamev4（自称代币即游戏、基于 Uniswap v4 hook，极早期但官号零发帖，无法确认可参与，列观察。）
- reject (19): @nooddies_hood（官号零动态，自述已 minted 且已死，非可参与早期项目）, @BirchHill_io（RWA 信贷平台产品与金库均已上线并有种子轮，属老项目/基础设施，非早期打新）, @robinmarketsxyz（Polymarket 收益产品 V2 已上线，账号创建于 2024 年，非早期打新）, @tradeonhudi（社交永续平台，内容多为行情教育，无明确 launch/白名单等早期打新预告）, @HypurrM（Hyperliquid 上的游戏项目，虽 launching soon 但游戏类不收）, @___openPunt（P2P 杠杆产品已上线 Base，tokenized stocks/memecoin 均已上线，非早期打新）, @terminum_labs（部署运维基础设施，官号零动态，非早期打新）, @manyworlds_ex（多元宇宙永续合约交易所，官方称 Live now 已上线，属成熟产品而非极早期打新。）, @tryarcanist（AI 代码信任层基础设施，时间线全为转推无官号原创，也无打新动作。）, @Monara_Bank（面向 AI agent 的 USDC 账户与支付基建，已有合约和 API 属上线产品，非打新。）, @qreatelabs（物理原生计算基础设施，官号零发帖，非打新资产发行。）, @AveaiGlobal（成熟链上行情与交易平台，2024 年即运营，非极早期打新项目。）, @PinetSwap（$PINE 已发币上线，当前仅质押功能开放，非新项目打新。）, @spinor_（个人 KOL 账号（挂 MontraXYZ/cashcat），非项目官号，无打新可参与点。）, @SirYura_（个人 OSINT/德语账号，与加密打新无关。）, @Tousifux（个人 KOL 账号，持续为 TapeOut/$BEM 做宣传帖，非项目官号。）, @DX_VAI_（个人 KOL 账号，非项目官方推特，内容多为转发推广 TapeOut/$BEM，无自有项目可参与）, @EMPEROR158519（自称 Crypto Analysts 的个人号，仅为 TapeOut/BEM 做推广，非项目官号且无自身打新）, @Tendiestoday（项目已发币上线，$TPC 已在 Solana 流通并有手续费回购销毁，平台已运行，非极早期可参与打新）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2768)：ufNext=2300, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
