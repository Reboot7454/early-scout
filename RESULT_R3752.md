# RESULT R3752

- 时间：2026-12-31 12:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.665 -> 108.665 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1628 -> 1678 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=3012425)

## 新收录 (1 张)

- xbrokersdotfun｜xbrokers.fun｜@xbrokersdotfun｜打新｜focus:false｜links.x=https://x.com/xbrokersdotfun｜官方号处于极早期（40 粉 / 19 推），在 X Layer 发售带链上钱包的 pixel broker NFT；v2 的 50 个名额正在以 0.05 OKB 铸造，仍可参与

## 观察 / 拒绝

- watch (2): @degenscenes（该账号是第三方 NFT mint 线索聚合号，不是项目官号；它提到的项目多为 mint details TBA 或无官号确认的时间，因此暂列观察、不建卡）, @Kascade_Network（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期新链官号，仅13推、40粉，官号发布项目介绍与路线图，仍处早期可参与阶段。）
- reject (31): @ryanvogel（该账号是 Anomaly 联创的个人号，内容为围绕 Claude/AI 对齐的批评讨论，与加密打新无关）, @0xburga（该账号是 Gondi 联创的个人号；Gondi 的 NFT 借贷平台已上线运营并有大额贷款成交，非极早期新发行）, @airdropfamer_（该账号是加密内容创作者 KOL，发布空投研究、Bittensor 点评与推广内容，不是项目官号）, @TheBlackZedef（该账号是 NFT 收藏者个人号，发布作品展示和 meme 活动参与内容，不是项目官号，也无发行或 mint 预告）, @Theendin_（该账号是个人 KOL 号，内容为 prophubpro 抽奖推广与项目点评，不是项目官号，也没有官号发行预告）, @prophubpro（该账号是预测市场 Prop Firm 平台官号，产品和资金活动已大规模上线运行，没有代币发行或 mint，不属于极早期、仍可参与的打新）, @arminbuilds（该账号是 OpenAI/Grove 员工个人号，讨论 AI 行业与投资，与加密打新无关）, @UdyHighs（该账号是 STONK/$EMU 的 meme 币个人号，代币已经发行并上线交易，不具备极早期仍可参与的条件）, @Treggs6（个人号，讨论Launch to Seed与行业观点，非项目官号，无自身打新动作。）, @caissonone（X Layer发射台已上线运营、83个代币已发、$ONE已存在，属已发币老项目。）, @luciaprotocol（已发$LCI并开启Season 1空投、TGE定Q1 2027，属已发币项目。）, @amiasmg（QED投资人个人号，讨论fintech与AI，非项目官号。）, @QEDInvestors（老牌VC机构号，发布fintech行业报告，非打新项目。）, @Bakxys（LayerZero Labs CBO个人号，讨论ATLAS上线，非新项目官号。）, @LayerZero_Labs（LayerZero Labs官方号，仅2推，讨论ZRO回购，属成熟项目非极早期。）, @blakecduncan（Alchemy工程师个人号，讨论智能账户与AI agent，非项目官号。）, @LoopScale（已上线借贷协议，发布SMB金库与APY产品，属成熟DeFi项目。）, @HalseyHuth（个人号（PayBox 建设者），仅技术/行业评论，无项目官号预告、无 mint 或白名单入口。）, @PayBox（AI Agent 钱包产品已全平台上线，属已发币/已上线老项目，官号无 mint、白名单或新一期预告。）, @newgodev（个人安全研究员，仅发开源小工具与日常吐槽，无项目官号、无 mint 或可参与入口。）, @kleffew94（个人号（x402 合著者、前 Coinbase/Replit），仅 AI 观点与转发，无官号预告与可参与入口。）, @caleb_banister（LayerZero Labs 联创个人号，LayerZero 早已发币上线，属老项目创始人个人账号，无新发行预告。）, @arilitan（前 LayerZero Labs COO 个人号，推文几乎全为转发，无任何官号预告或可参与入口。）, @zksecurityXYZ（2023 年成立的 ZK/密码学审计公司官号，属已运营的基础设施服务商，仅推广审计与 zkao 产品，无打新入口。）, @0xTugg（个人工程师号，内容为日常与调侃，pair.fund/相关链部署仅零星提及，未看到官号公告、mint 或白名单。）, @syntral_（AI Agent 目录产品已正式 live，属工具/基础设施且无代币、mint 或白名单等可参与入口，不构成打新标的。）, @AnubisLayer1（Anubis Chain 主网 4 月已上线、链上交易与 DEX 量成熟，属已发币上线的老项目，非极早期可参与。）, @omniriskio（AI加密风险情报分析号，无官方打新/mint预告或参与入口，属基础设施且非极早期窗口）, @ZeroScanNet（LayerZero Zero链社区浏览器，产品已上线且无打新/参与入口，属基础设施）, @mboilyETH（个人比特币生成艺术家号，DMT-CENT拍卖已结束，非极早期可参与项目）, @Arietoshi（个人Ordinals艺术家号，Ordskul/DigiGolds已发行上线，非极早期可参与）
- 404/失效 (3): @marygooneratne, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3753)：ufNext=1678, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
