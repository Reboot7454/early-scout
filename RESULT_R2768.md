# RESULT R2768

- 时间：2026-12-10 18:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 19.956 -> 19.814 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2300 -> 2350 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=475, bytes=3622719)

## 新收录 (4 张)

- vaultsbid｜Vaults｜@vaultsbid｜台子/Meme｜focus:false｜links.x=https://x.com/vaultsbid｜抗量子meme币发射台，$VAULTS已在，官号Coming soon后极早期上线。
- runebelldotfun｜RuneBell｜@runebelldotfun｜打新｜focus:false｜links.x=https://x.com/runebelldotfun｜比特币Runes经Solana发行的极早期平台，$RUNEBELL，订阅/配售基础设施临近上线。
- nauronwallet｜Nauron｜@Nauronwallet｜台子/Meme｜focus:false｜links.x=https://x.com/Nauronwallet｜Solana GPU租赁钱包，$NAURON今日pump上线，极早期可参与。
- zksnarks｜zkSNARKs / The Forge｜@zksnarks_｜打新｜focus:false｜links.x=https://x.com/zksnarks_｜官号自宣「THE FORGE_ $ZEC // DEC_14_」，铸造尚未开始，符合极早期且官号预告即收录。

## 观察 / 拒绝

- watch (3): @satoshipad_io（比特币铭文发射台极早期但暂无自身代币或mint，列观察。）, @AnulusNetwork（Solana隐私协议$ANULUS约两周已交易，偏隐私基础设施，列观察。）, @Monara_Bank（账号仅两天、面向 AI agent 的 USDC 账户产品刚起步，但 bio 已挂合约地址、未见 mint 或代币发行安排，先列观察。）
- reject (27): @fossilabs（Gnoland老项目，mint为2026年初旧事，非当下打新。）, @egorsidelska（个人号，NEAR机构业务VP，非项目打新。）, @pyra_agent（Robinhood Chain上AI代理经济基础设施，无代币/mint，暂不收录。）, @fidesora（以太坊只读清算预警工具，无代币/mint，基础设施不收。）, @horizon_trade_x（2025年成立的交易/自营盘平台，老项目且非打新。）, @BirchHill_io（已上线 Base 信贷金库并完成 400 万美元种子轮，属机构级 RWA 借贷基础设施，非极早期打新。）, @LayerZero_Labs（LayerZero 官方老号，$ZRO 早已发币，仅披露二级市场增持，不属打新。）, @robinmarketsxyz（Polymarket 收益增强产品，V2 已上线，无代币发行或 mint 计划。）, @tradeonhudi（社交永续产品号，近期推文全为交易心得与行情点评，无任何 mint/发行预告。）, @caleb_banister（LayerZero 联创个人号，非项目官号，无发行信息。）, @___openPunt（Base 上 P2P 杠杆合约已正式上线并持续加新标的，属已上线产品而非极早期打新。）, @arilitan（前 LayerZero COO 个人生活号，与打新无关。）, @manyworlds_ex（条件永续产品已「Live now」并持续迭代，属已上线交易平台而非极早期打新。）, @amiasmg（个人VC账号(QED投资人)，非项目官号，无发行线索。）, @QEDInvestors（老牌Fintech VC机构官号，非极早期打新项目。）, @Bakxys（个人账号(LayerZero Labs CBO)，非项目官号。）, @blakecduncan（个人账号(Alchemy基建)，非项目官号，无发行线索。）, @LoopScale（成熟链上借贷协议，2021年起运营，非极早期项目。）, @HalseyHuth（个人账号(Moonpay/Paybox AI)，非项目官号。）, @PayBox（已上线运营的AI钱包产品(2024起)，非新发行项目。）, @ryanzarick（个人账号(LayerZero Labs CTO)，非项目官号。）, @OrdDropz（既有Ordinals发布/市场平台，非新打新项目，官号无发行预告。）, @PinetSwap（$PINE已发币且质押上线，老项目非极早期。）, @AveaiGlobal（已是成熟链上行情交易平台，2024年创建，无早期参与或打新入口。）, @SteakhouseFi（机构级稳定币金库与咨询，2022年老项目，无 mint 或预售安排。）, @reservoir_xyz（多策略收益金库平台，产品早已上线，无新 mint 或预售窗口。）, @RubaetRSR（Web3 内容创作者个人号，只推广 TapeOut，并非项目官方号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2769)：ufNext=2350, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
