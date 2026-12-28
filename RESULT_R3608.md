# RESULT R3608

- 时间：2026-12-28 10:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.057 -> 112.038 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 662 -> 712 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=69 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=423, bytes=3013936)

## 新收录 (4 张)

- cc0-mon｜CC0mon｜@cc0_mon｜打新｜focus:false｜links.x=https://x.com/cc0_mon｜官号亲自公布 Trainers 铸造时间表与持有者免费 1:1 claim，仍可参与，按新规收录。
- esseymarkets｜Essey｜@EsseyMarkets｜打新｜focus:false｜links.x=https://x.com/EsseyMarkets｜Sui 上极早期的私密信贷协议，官方账号每日更新测试网进展，Launchpad 结算已跑通，目前仍可早期参与
- rushetch｜RushEtch｜@RushEtch｜挖矿｜focus:false｜links.x=https://x.com/RushEtch｜Solana 新币合约地址刚公开数小时，平台费用全部投入比特币挖矿并在比特币 L1 上刻录 Runes，属仍可参与的极早期打新
- kinetiq-xyz｜Kinetiq / Elysium｜@Kinetiq_xyz｜Elysium 生态｜focus:false｜links.x=https://x.com/Kinetiq_xyz｜官号明确 Elysium 预编译已在测试网 alpha 上线，并开放首届黑客松报名与builder激励，仍可参与，符合Elysium生态测试网部署收录条件。

## 观察 / 拒绝

- watch (2): @Pelagicfyi（Elysium 上极早期的免费代币安全检测工具，仅 4 条推文、粉丝 3 人且产品已自行上线，暂无发币或打新动作，列入观察名单，下轮再判断）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态模块化代币发射台，Chikyū 测试网已全面开放创建与交易代币，极早期仍可参与）
- reject (28): @BlueLightCapit1（股票和币圈宏观评论 KOL 个人号，并非项目官号，也没有打新或铸造预告。）, @via_ssia（散户链上交易 KOL，只转发点评他人的 meme 币，并非项目官方号。）, @TensorWorldAI（AI 物理仿真公司发布模型产品，并非加密打新项目，也没有代币或 mint。）, @santorilabs（AI 人机交互内容工作室，并非加密项目，也没有任何打新元素。）, @saramlindsey（a16z 公关总监的个人账号，并非项目官号，也无打新内容。）, @MinoicAI（工业 AI 公司宣传融资和招聘，并非加密打新项目，也没有代币发行。）, @BaseBario（Base 上已有 $baes 和 bariOS 的成熟项目，并非极早期，也没有新的 mint 参与窗口。）, @panik_eth（项目方创始人个人账号，个人号一律不收。）, @vellbright（Solana 链游，游戏类明确不收；且已开服运营，并非打新。）, @amiasmg（QED Investors 合伙人个人账号，非项目官方账号，无任何打新动作）, @satflow（2023 年创立的老牌比特币 Ordinals 交易市场，Ordinal 借贷已上线，非极早期打新）, @QEDInvestors（老牌 fintech 风险投资机构官方账号，非打新项目）, @ord_net（Ordinals 聚合交易平台，日常发布成交播报，没有处于极早期的打新或发行动作）, @Bakxys（LayerZero Labs CBO 的个人账号，且 ATLAS 已正式上线，不属于极早期新项目）, @Ordinal_io（2023 年设立的 Ordinals 收藏市场，8 月后基本停更，属于老项目，且无打新动作）, @superalesha（AI硬件开发者个人号，分享技术内容，不是项目官号，也没有打新预告。）, @LayerZero_Labs（LayerZero官方号，仅公告自购ZRO，项目已成熟上线，不是极早期。）, @trygamma（Gamma.io比特币NFT发射台，2021年的成熟老平台，近期无新打新预告。）, @612ceros（交易所联盟KOL，内容主要是BTC行情资讯，不是项目官号，也没有发币预告。）, @blakecduncan（Alchemy工程师个人号，讨论智能账户与EIP，不是项目官号，也没有打新预告。）, @LoopScale（Loopscale是链上借贷协议，产品已上线运营，不是极早期新项目，也没有新发币预告。）, @HalseyHuth（个人账号，PayBox成员，讨论AI与x402，不是项目官号，也没有mint预告。）, @PayBox（PayBox AI Agent钱包，iOS、Android和Web产品已上线，属成熟基础设施非极早期，也无mint预告。）, @kleffew94（个人账号，x402联合作者，讨论agent交互，不是项目官号，也没有打新预告。）, @caleb_banister（LayerZero联合创始人个人号，不是项目打新官号，且LZ已成熟上线，无mint预告。）, @arilitan（个人号（a16z/前LayerZero COO），仅两条原创且无任何项目发行或参与预告，非项目方官号。）, @extendedapp（Perp DEX 已上线且 $XTEN 已发币空投并进入回购销毁阶段，属已发币老项目，不符极早期门槛。）, @omniriskio（AI风控数据/情报工具，无代币发行、测试网或任何可参与入口，推文停在6月且内容为行情箴言。）
- 404/失效 (3): @https, @givalaunchpad, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3609)：ufNext=712, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
