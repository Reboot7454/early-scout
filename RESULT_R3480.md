# RESULT R3480

- 时间：2026-12-25 18:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.634 -> 114.634 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 496 -> 546 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2969547)

## 新收录 (2 张)

- i-am-a-cats｜cat generative art｜@I_am_a_cats｜打新｜focus:false｜links.x=https://x.com/I_am_a_cats｜官号发布FREE mint预告，allowlist开放，极早期可参与
- serentixnetwork｜Serentix Network｜@SerentixNetwork｜挖矿｜focus:false｜links.x=https://x.com/SerentixNetwork｜极早期手机挖矿网络（25年11月建号，约100名矿工，Genesis Wave 1 开放中，免费下载 Google Play 即可参与），官号每日发矿码促活。

## 观察 / 拒绝

- watch (0): 无
- reject (32): @david_decato（个人号，内容是3D圣诞贺卡，非加密打新项目）, @asbryx（个人KOL号，讨论他人项目，非项目官号）, @ordinalOS（已发币并mint live，非极早期可参与项目）, @Inkwell_trade（交易终端已上线可交易，属基础设施非打新）, @0xiodotxyz（Octra钱包已发布多版本，属基础设施非打新）, @PlayMintXYZ（游戏平台已上线并有代币，属游戏/已发币）, @jellyjellyreal（已上线App并发行代币，属老项目）, @rira20233（个人KOL号，推广他人项目，非项目官号）, @jelly_stamps（已发行$STAMP代币并添加流动性，属已发币项目）, @amiasmg（QED Investors 合伙人个人号，VC 观点与转推，与打新无关。）, @QEDInvestors（老牌 fintech 风投机构官号，发行业报告与观点，非打新项目。）, @DogiDrc20（2023 年 3 月已发行的老 DRC20 代币（11000+ 持有者，已上线交易），非极早期打新。）, @Bakxys（LayerZero Labs CBO 个人号，仅观点与产品宣传，非新项目官号。）, @clanker_world（已运行超一年、发射超 150 万枚代币的成熟 meme 发射平台，非极早期。）, @LayerZero_Labs（ZRO 已上线的成熟协议主体新开的公告号（仅 2 条回购推文），非极早期项目。）, @Hannah_juzi（个人行情/科普 KOL 号，写 BTC 爆仓、芯片法案等评论，非项目官号。）, @world_of_stark（极早期 Starknet 链上卡牌游戏（1 条推文、testnet 开放试玩、免费首套牌），但按规则游戏类不收。）, @blakecduncan（Alchemy 工程师个人号，讨论 ETH 升级/账号抽象，非项目官号。）, @LoopScale（Solana 上成熟借贷协议，产品已上线，无 mint/预售窗口，非极早期。）, @HalseyHuth（个人开发者账号（Paybox/Moonpay 建设者），非项目官号，不收。）, @PayBox（已成型的 AI Agent 钱包产品，已上线多平台，非极早期且无打新窗口。）, @kleffew94（个人号（x402 合著者、前 Coinbase/Replit），非项目官号，不收。）, @caleb_banister（LayerZero Labs 联创个人号，非项目官号，不收。）, @arilitan（前 LayerZero COO 个人号，非项目官号，不收。）, @AnubisLayer1（已上线主网的 EVM L1 基础设施，非极早期且无打新窗口。）, @omniriskio（AI 行情/风险分析账号，无可参与打新或挖矿通道，非打新机会。）, @J72MeDia（足球视频剪辑媒体号，与加密打新完全无关。）, @ryanzarick（LayerZero 联创兼 CTO 个人号，非项目官号，不收。）, @SteakhouseFi（成立已久的机构级 DeFi 金库与顾问平台，产品已上线并有 TVL，无任何新 mint 或极早期参与入口。）, @reservoir_xyz（2022 年成立的收益金库平台，Agua 金库已运行数月且 TVL 超 2000 万，属已上线产品无新打新机会。）, @Rocket_Swap_（已上线的链上 DEX，推文均为功能展示与节日互动，无任何早期发射或 mint 预告。）, @iqramband（Venmo/JellyJelly 创始人个人号，推文推广已发币上线的 $JELLYJELLY 等项目，属个人号且代币已上线。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3481)：ufNext=546, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
