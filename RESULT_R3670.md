# RESULT R3670

- 时间：2026-12-29 19:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.969 -> 109.96 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 645 -> 695 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3048925)

## 新收录 (2 张)

- nikoiaisinclair｜BlockBondETH｜@nikoIaisinclair｜打新｜focus:false｜links.x=https://x.com/nikoIaisinclair｜极早期个人开发者官号，仅1条推文即发布以太坊链上生成艺术项目BlockBondETH预告，符合极早期官号预告收录。
- pulso-ink｜Pulso｜@pulso_ink｜打新｜focus:false｜links.x=https://x.com/pulso_ink｜极早期官号，明确宣布Ink链上5,000枚全链上像素NFT白名单开放，仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台官号，测试网已开放仍可参与，符合收录。）
- reject (31): @wavespeed_ai（AI媒体生成平台，已运营近两年、3000+推文，属成熟基础设施产品，非极早期打新项目。）, @SkrimpOnInk（已发布CA并上线交易（trade now），属已发币上线项目，不符合极早期未开盘收录标准。）, @quantperp（已发币$QUANT并上线DEX、锁定代币，属已上线项目，非极早期未开盘。）, @outliercapx（股票投资研究KOL，内容为NVDA等美股分析，非加密打新项目。）, @baobab_ventures（深科技VC基金，0推文，非加密打新项目。）, @planet_forgecom（Solana链上游戏项目，已发币并运营Season 3/4，属游戏且已上线，按规则不收。）, @Suirift（Sui链上Idle RPG游戏，已上线testnet并运营竞技场，属游戏类，按规则不收。）, @HumanBehindArt（0推文，仅bio「Keep art human」，无任何项目预告或参与线索，无法判断为极早期打新。）, @amiasmg（QED 合伙人个人号，非项目官号，且与早期打新无关。）, @RGB_Pioneers（RGB 生态资讯聚合号，非单一项目官号，无自营 mint/预售。）, @OnChainGm（多链 faucet/任务/桥接平台，属基础设施，非早期代币首发。）, @AlphaEliteTOP（KOL/社区互推与免费 mint 搬运号，非项目官方号。）, @OGAudit（加密审计/研究媒体号，非项目官号，且非早期打新。）, @QEDInvestors（老牌 fintech VC 官方号，非加密早期项目。）, @Bakxys（LayerZero CBO 个人号，非新项目官号，LayerZero 已成熟。）, @LayerZero_Labs（LayerZero Labs 官方号，但项目已成熟且已发币，非早期打新。）, @blakecduncan（Alchemy 工程师个人号，非项目官号，无早期发行。）, @LoopScale（已上线运营的 Solana 订单簿借贷协议，3.6万粉、1423推，非极早期新盘。）, @HalseyHuth（个人账号（MoonPay 员工/投资人），非项目官号。）, @PayBox（已上线 AI Agent 钱包产品，4.5万粉，非极早期且无新盘/预售。）, @kleffew94（个人账号（x402 合著者、前 Coinbase），非项目官号。）, @HODLonAnubis（已发币上线 meme，市值一度达$20M，属已发币老项目不符合极早期。）, @AstraCoreGlobal（已上线钱包产品，仅推广他方（ThumbLaunchpad）Call Dog 白名单，非自身极早期打新。）, @Anubis_Labs（AnubisChain 生态孵化器/资本引擎，非极早期可参与的打新项目。）, @caleb_banister（个人账号（LayerZero 联创），非项目官号且非极早期。）, @Rocket_Swap_（已上线 DEX，推文为常规社区互动，无新盘/预售且非极早期。）, @arilitan（个人账号（前 LayerZero COO），非项目官号。）, @omniriskio（官号仅发布巨鲸资金流与风控观点类内容，无 mint、预售、白名单或测试网等任何可参与入口，属已成型的数据分析工具，非打新早期项目。）, @0xweiqigaoshou（个人交易/心得号，内容为美股 IPO 复盘与情绪随笔，无项目方身份、无 mint 或预售入口，不进收录。）, @cryptoyiyi（个人打金 KOL，内容是点评 Ink/Flap 等他人项目与 OKX 活动，非项目官号，也无自营发行或可参与入口。）, @boring616888（个人交易员日常号，晒收益、生活与 OKX 活动，无项目官方身份与任何 mint/预售入口，不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3671)：ufNext=695, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
