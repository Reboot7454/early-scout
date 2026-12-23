# RESULT R3370

- 时间：2026-12-23 08:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.286 -> 116.281 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1230 -> 1280 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=62 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=360, bytes=2883360)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @moonxfi（官号 12-23 确认 $MNX 已在 bankrbot 上线交易（CA 公开），mint 已完成，仅剩 1/21 首期堆叠与 $SPCX 分成，非未开盘打新）, @null403protocol（Solana 后量子 Agent 授权工具极早期（12-18 建号），但 bio 已带 pump 代币 CA、无新 mint/预售公告，列观察）
- reject (32): @rushb_game（浏览器对战游戏＋链上开箱（代币化股票奖品），属游戏/娱乐台子，按规则游戏类不收）, @DRPC777（个人 KOL/预测分析号（92K 推文、2023 年注册），非项目官号，无打新要素）, @neham_jain（个人账号（MeshyAI 员工），发布 Soccer Arena 开源 AI 游戏，属个人+游戏，不收录）, @quackle_io（AI 助手互相对话的基础设施产品，无代币、无 mint/预售公告，属基础设施不收）, @antonzoi（个人账号（Quackle 创始人），内容为产品使用演示与吐槽，非项目官号，无打新）, @0xAlee_9（个人 NFT 艺术家/KOL 自行在 hookitfun 发 $LEO memecoin，非项目官号，按规则个人号不发币收录）, @SoliXBT（个人后端开发者/带货 KOL 号，内容为推广与日常，非项目官号，无自有打新资产）, @briancheong（个人账号在讲 Agent Exchange Protocol（AEP）思路，属 AI Agent 基础设施，无代币、无 mint 预告）, @TruePrintSeal（链上数据情报/代币扫描工具平台，属基础设施类，无代币发行、mint 或空投等可参与打新入口。）, @amiasmg（QED Investors 合伙人的个人号，仅发 fintech/AI 观点与转推，非项目官方推特。）, @marrnueldev（个人开发者号，仅顺带提到 TapeOut 电路项目，非项目官方推特且无代币/名额。）, @ZKGraph（自称 Starknet 抗量子 launchpad，但自有代币已在 Solana 上线并锁仓，属已发币项目。）, @QEDInvestors（老牌 fintech 风投机构官号，仅发行业报告与投后新闻，非打新项目。）, @rugshield_app（代币安全检测与 rug 警报工具号，属工具/基础设施，无自身代币发行或早期名额。）, @Bakxys（LayerZero Labs CBO 的个人号，内容为 ATLAS 上线与 LayerZero 动态，非早期项目。）, @Testnetly（测试网任务聚合站官号，属第三方媒体/工具，非项目自身发行方。）, @LayerZero_Labs（LayerZero Labs 官方号，ZRO 早已上线，属成熟项目增持公告，非极早期打新。）, @SoloFuryPool（已稳定运行约 9 个月的 solo 矿池服务，无代币、空投或限时早期激励，属服务类基础设施。）, @blakecduncan（Alchemy 工程师个人技术号，内容为观点与以太坊升级评论，非项目官方账号也无任何发行预告。）, @Peplord（PulseChain/HEX 生态 KOL 资讯号，非新项目官方账号，没有可参与的发行，也没有预售预告。）, @CrusherHODL（PulseChain 社区个人 KOL 兼链上分析师，非项目官方账号，无早期发行或参与信息。）, @LoopScale（已在 Solana 上线的链上信贷协议，金库与产品均已运行并接入多方合作，属成熟项目，非极早期打新。）, @QRLedger（2017 年即上线并已发币的抗量子 L1 老项目，只有节日活动与科普，非新收录对象。）, @HalseyHuth（MoonPay/PayBox 成员个人号，内容为行业评论与转推，非项目官方账号也无发行预告。）, @PayBox（面向 AI Agent 的钱包产品已上线 iOS、安卓、桌面与网页端，属成熟项目，没有早期发行与预售预告。）, @bittensor（知名去中心化 AI 网络的大项目账号，推文全为转推且无原创预告，属老项目已发币，不是打新对象。）, @kleffew94（x402 白皮书联合作者的个人账号，内容为工具评测与转推，非项目官方账号且无发行预告。）, @PQabelian（已上线主网并已发币($ABEL)的抗量子隐私链老项目，只有科普与观点内容，不符合极早期打新门槛。）, @caleb_banister（LayerZero 联创个人闲聊号，无任何新项目、mint 或预售预告，属个人号不收。）, @QANplatform（已运行多年的抗量子 L1，进入 MainNet 审计阶段、既有代币上线，属老项目不收。）, @arilitan（前 LayerZero COO 的个人生活号，推文极少且与打新无关，不收录。）, @cellframenet（2018 年成立的老链项目，当前仅为节点 5.8 稳定版发布，无新代币首发或早期参与，属老项目不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3371)：ufNext=1280, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
