# RESULT R3688

- 时间：2026-12-30 04:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.638 -> 109.636 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1545 -> 1595 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=449, bytes=3061381)

## 新收录 (4 张)

- thedeep-xyz｜The Deep｜@TheDeep_xyz｜挖矿｜focus:false｜links.x=https://x.com/TheDeep_xyz｜Ink 链上单币集中流动性 DeFi 协议，官号明确积分正在累积、流动性可立即部署参与，属极早期可参与项目。
- phantomsart-cc｜Phantom (Phantom Art)｜@phantomsart_cc｜打新｜focus:false｜links.x=https://x.com/phantomsart_cc｜官号仅 2 推即为 Ink 链 444 枚免费 mint 开放申请，极早期且仍可参与。
- hoodapesociety｜Hood Ape Society｜@hoodapesociety｜打新｜focus:false｜links.x=https://x.com/hoodapesociety｜官号宣布 Robinhood Chain 免费允许名单进行中并公布 1 月 1 日 OpenSea 发售，极早期且仍可参与。
- elyralive｜Elyra｜@elyralive｜Elysium 生态｜focus:false｜links.x=https://x.com/elyralive｜极早期官号（4条推文、34粉）自身推文明确公告 $ELYRA 代币将于 2027-01-02 17:00 UTC 在 Elysium 上线，且产品现可试用，具备官方推特和仍可参与两条条件，本次属于新收录。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号预告testnet开放，仍可参与）
- reject (29): @BiaLos（个人 NFT 艺术家/KOL 号，其作品合集已完成 mint，非新项目官方号。）, @AmbitiousTuu（个人撸毛/抽奖号，仅转发他人项目白名单活动，非项目官方推特。）, @Ox_pms（NFT 抽奖/GTD 分发类个人 KOL 号，非项目方官方账号。）, @bsentrylauncher（代币已在 Ink 上线并完成空投，官号自述 live，属已发币项目。）, @Nishat20907456（个人空投/抽奖撸毛号，仅转发他人项目 GTD 活动，非项目官方推特。）, @Cramer___（个人工程师账号（fal、前 Coinbase/Base），非项目官方推特。）, @nummanali（个人 AI 产品/研究者账号，无项目发行或可参与打新动作。）, @Treggs6（个人号，非项目官号，无新项目打新信息）, @UmbraPrivacy（已上线运行的隐私协议，非极早期新项目）, @amiasmg（个人VC投资人号，非项目官号）, @OnChainGm（已上线多链工具平台，非极早期新项目）, @luciaprotocol（已发币并开启空投，非极早期）, @SlateAgent（已发币上线，非极早期）, @QEDInvestors（传统VC机构号，非打新项目）, @xwinfinance（老项目DeFi资管平台，非极早期）, @Bakxys（LayerZero高管个人号，非项目官号）, @LayerZero_Labs（LayerZero 官方号但已发币（ZRO）上线多年，内容为增持 ZRO 的财库公告，非极早期新发行。）, @blakecduncan（个人号（Alchemy 工程师），非项目官号，内容为智能账户/以太坊升级技术讨论。）, @LoopScale（Loopscale 为已上线运行的 DeFi 借贷协议（Solana/Base，有真实金库与收益），非极早期、无新发行。）, @HalseyHuth（个人号（MoonPay/PayBox 团队成员），内容为 x402/智能体观点，非项目官号。）, @PayBox（PayBox 为已上线成熟产品（AI 钱包，iOS/Android/桌面/Web），非极早期，无 mint/预售或代币发行。）, @kleffew94（个人号（x402 合著者、前 Coinbase/Replit），内容为智能体产品评测与观点，非项目官号。）, @caleb_banister（LayerZero 联合创始人个人号，非新项目官号，内容为零散短评。）, @arilitan（个人号（前 LayerZero COO），最新内容为投资感悟与生活漫谈，非项目官号、无打新动作。）, @omniriskio（OmniRisk 为 AI 加密风险情报/数据分析产品，属基础设施类，无 mint/代币发行、非打新。）, @ZeroScanNet（ZeroScan 为 LayerZero Zero 链独立区块浏览器/数据站，属基础设施工具，无新代币发行。）, @agora_（个人日语吐槽、动漫感想号，无项目定位，也没有任何项目预告，不属于打新对象。）, @dogdamassa（$DOG 社区老项目，2022 年建号并 4.7 万条推文、$DOG 早已上线，轮次不属于极早期，也没有新的 mint 或预售可参与。）, @ianai_lab（台湾 $DOG 持仓和内容 KOL 号，只做 BTC 行情、$DOG 数据复盘与安全科普，非项目方账号，也无 mint 或预售。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3689)：ufNext=1595, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
