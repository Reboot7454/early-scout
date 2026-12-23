# RESULT R3376

- 时间：2026-12-23 11:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.219 -> 116.214 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1530 -> 1580 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=69 nonNft=68 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=367, bytes=2893762)

## 新收录 (1 张)

- hornfi｜HORNFI｜@hornfi｜台子/Meme｜focus:false｜links.x=https://x.com/hornfi｜极早期BNB/ETH/Base多链社交交易发射台，官号已发预告并上线App，仍可参与。

## 观察 / 拒绝

- watch (2): @amihealthapp（项目官号 bio 写 Coming soon，但时间线 0 条、无加密/代币或参与路径线索，暂列观察。）, @hare_xyz（GSR 旗下极早期链上信贷台，官号称首批金库 coming soon，但暂无代币/白名单等可参与打新机制，列观察）
- reject (31): @startdancingai（面向小微企业的 AI 建站服务，产品已可直接购买，非加密打新且已过极早期。）, @SkybandSystems（软件定义航电/GPS 抗干扰硬件公司，已有 FAA 认证机型，非加密项目。）, @PantheonInc（机器人基础模型与数据集公司，属硬排除的机器人/游戏类，非加密打新。）, @DRPC777（个人 KOL 号（医生/预测分析），92880 条推文，非项目官方号。）, @PayneLarkin3（英国政治个人号，内容全为 Reform UK 政治话题，与加密无关。）, @KrakenWalletHQ（Kraken 官方钱包产品号，已成熟上线，非极早期、不可参与打新。）, @0xAlee_9（个人艺术家/个人号，自推 $LEO memecoin 已开盘上线，非项目官方极早期号。）, @SoliXBT（个人 KOL/开发者号，内容为 teneo、Velvet 等推广，非项目官方推特。）, @briancheong（个人号，讨论 AEP 协议与 AI 代理，无加密项目官方极早期发行线索。）, @TruePrintSeal（链上研究/情报平台，非打新或发射台，且产品2027年才上线，属基础设施类。）, @amiasmg（QED投资人个人号，非项目官号，无打新内容。）, @ZKGraph（已发币（pump地址）并已上线launchpad，属已上线老项目。）, @QEDInvestors（风投机构官号，非打新项目。）, @Bakxys（LayerZero Labs CBO个人号，非项目官号。）, @Testnetly（测试网导航/任务聚合平台，非打新发射台，属工具类。）, @LayerZero_Labs（LayerZero Labs官方号，已成熟项目，非极早期。）, @blakecduncan（Alchemy工程师个人号，非项目官号。）, @Peplord（PulseChain生态KOL/媒体号，非项目官号，无打新。）, @CrusherHODL（PulseChain 个人 KOL 分析号，非项目官方，无任何发射或打新事件）, @QRLedger（2017 年创立的量子抗性老链，已发币 $QRL 并长期运营，不属极早期）, @LoopScale（2021 年创立、订单簿信贷协议已上线多链金库，产品成熟非极早期）, @HalseyHuth（个人号（MoonPay/Paybox 成员、投资人），非项目官方账号）, @bittensor（已上线成熟 L1 项目，官号仅转推无原创，非极早期打新）, @PayBox（AI Agent 钱包已在 iOS、Android、桌面和 Web 全端上线，4.5 万粉成熟项目）, @kleffew94（个人号（x402 联合作者、前 Coinbase/Replit），非项目官方账号）, @PQabelian（Abelian 为 2022 年起运行的量子抗性 L1，已发币 $ABEL，属老项目）, @Auto_Router（AI 模型路由与订阅池化工具（非加密打新），属基础设施类不收）, @QANplatform（2019 年注册的量子抗性 L1 老项目，代币已上线多年，当前处于主网代码审计阶段，不属极早期、无 mint/预售可参与。）, @cellframenet（2018 年注册的老公链项目，CEll 代币与节点网络已运行多年，本轮内容仅为 Node 5.8 稳定版发布，不属极早期。）, @heypcbai（定位为 AI 硬件/PCB 设计工具的非加密产品，无代币、无 mint 或预售，无法参与，不满足打新收录门槛。）, @quranium_org（2024 年成立的量子安全 L1，主网与代币已上线运行，本轮仅为科普与迁移宣传，不属极早期、无可参与首发。）
- 404/失效 (2): @giwa, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3377)：ufNext=1580, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
