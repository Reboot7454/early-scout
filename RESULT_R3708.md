# RESULT R3708

- 时间：2026-12-30 14:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.322 -> 109.313 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 12, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2545 -> 2595 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=451, bytes=3065529)

## 新收录 (1 张)

- curvewell｜Curvewell｜@Curvewell｜台子/Meme｜focus:false｜links.x=https://x.com/Curvewell｜X Layer 上的公平代币发射台官方账号；极早期、已开放 Early access 可参与，按发射台类型收录

## 观察 / 拒绝

- watch (6): @empirical_ai（极早期账号（2026-12-10 建，33 关注）但零推文、无 bio、无官网、无任何代币或参与线索，官号本身尚未发声，暂列观察。）, @organicml（stealth 阶段 ML 研究团队（官网 organicresearch.dev），极早期但零推文、无参与入口，暂列观察待其发出预告。）, @diverge____（2026-12-23 新建、仅 1 条原创推文，官网 godiverge.com，无任何代币/白名单/空投预告，官号尚未说明参与方式，列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方 PRE-TGE 空投与封闭测试开放中，$LCI TGE 排 2027 Q1，属极早期且仍可参与）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号极早期（2026-11 建号、67 粉、21 互关），PAWUP 是 DogeOS 上的模块化代币发射台，测试网已完全开放、仍可参与，符合新收录两条标准。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上融资发射台官方号，公开 beta 进行中、官号亲自预告主网临近，极早期且仍可参与，符合新收录两条标准。）
- reject (27): @DidiCamelOnSol（官号 bio 已挂 pump.fun 合约地址（…pump），代币已上线交易，属已发币项目，不属未开盘极早期。）, @CreteLabsAI（YC W27 机器人自动化公司，推文只介绍 Mason 产品，无代币、空投、白名单等加密打新要素。）, @vitruvialabs（医疗健康世界模型 AI 公司，旧金山，零推文，无任何加密/代币/空投参与入口。）, @trytheaAI（AI 抵押贷款 co-broker 金融科技号，零推文，无代币/空投/白名单，非加密打新。）, @Cambridge_Aero（剑桥航空航天账号，建立于 2025-08，零推文，无任何加密、代币或参与入口。）, @skunkworks_ai（2022 年老账号的开源 AI 研究平台（sknk.ai），12-24 已上线平台，无代币/空投/链上参与，属基础设施且非极早期。）, @Martingaleio（YC S27 的私有 AI 桌面模型公司，12-29 mac 应用已上线、waitlist 阶段结束，无代币/空投/链上参与，非加密打新。）, @Treggs6（个人 KOL 号（Seedplex 员工），非项目官方账号，内容为观点评论）, @UmbraPrivacy（已上线的成熟隐私协议官号（3.6 万粉），非极早期；仅公告 Elysium 存款开放，非新项目打新）, @clanker_world（Base 老牌代币发射台，已运营一年以上并大规模上线，非极早期）, @amiasmg（QED Investors 合伙人个人账号，非项目官方账号）, @OnChainGm（已上线的多链水龙头/任务/跨链聚合平台，非极早期新项目）, @RealFinOfficial（$ASSET 已于 4 月发币且链上/测试网运营中，属老项目，非极早期打新）, @ssheyii（个人营销/合作 KOL 账号，非项目官方账号）, @swarms_corp（成熟 AI Agent 基础设施+Solana 发射台（周榜第 7），非极早期）, @QEDInvestors（老牌金融科技 VC 机构号，既非加密项目官号也非极早期可参与标的，属机构内容号。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号；且 ATLAS 已正式上线，非极早期。）, @Elyon_Chain（$ELN BEP-20 已审计发币、上市推迟至 2027，空投活动已有 31.8 万钱包，非极早期且当前无打新窗口。）, @mdadnankabir575（个人 KOL/推广号，带邀请码推广 Sible 挖矿，非项目官号，按规则个人号与媒体推广号不收。）, @LayerZero_Labs（LayerZero Labs 官方号，但 $ZRO 已发行、项目成熟，不符极早期可参与门槛。）, @FX100Perp（AladdinDAO 旗下永续合约 DEX，公开测试网已运行 20 周、12.3 万钱包，属成熟基础设施，非极早期。）, @blakecduncan（Alchemy 员工个人号，内容为智能账户/以太坊升级评论，非项目官号。）, @0xOBSlDlAN（个人加密资讯/Market intelligence 号，只做行情与宏观回顾，非项目官号且无打新可参与动作。）, @LoopScale（已上线运营的借贷协议，非极早期打新项目。）, @HalseyHuth（个人号，非项目官方账号。）, @PayBox（已上线多端产品，非极早期打新项目。）, @kleffew94（个人号，非项目官方账号。）
- 404/失效 (2): @Lift, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3709)：ufNext=2595, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
