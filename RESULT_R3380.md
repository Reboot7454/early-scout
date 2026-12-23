# RESULT R3380

- 时间：2026-12-23 13:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.162 -> 116.162 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1730 -> 1780 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=364, bytes=2888647)

## 新收录 (1 张)

- wakeupolwen｜Olwen｜@wakeupolwen｜打新｜focus:false｜links.x=https://x.com/wakeupolwen｜极早期官号，正把1.7B模型分片上链并预告Bonsai上线，仍可参与。

## 观察 / 拒绝

- watch (2): @Blockpaws88（新建 meme 号（12-22 创建、fwing 3），但时间线无任何可见推文，官号未给出 mint/白名单/入口，暂列观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 无许可 NFT 发射台官号，12-08 上线主网并开放 Genesis（3,333）STRK 付费 mint 与一键建集合，极早期仍可参与，合同 MIT 开源零托管）
- reject (31): @PayneLarkin3（英国政治评论个人号，与加密打新无关。）, @KrakenWalletHQ（Kraken官方钱包产品号，已上线成熟产品，非极早期打新。）, @Zerodartz（隐私币研究者个人号，无项目发行或参与入口。）, @boot_GENESIS（AI村民模拟游戏类账号，游戏不收。）, @westkitedotcom（物理世界数据基础设施，非打新/发行项目。）, @arkteran（AI旅游/网络安全公司融资公告，非加密打新。）, @withturnstile（无推文、无项目信息，无法判断。）, @fram_nansen（AI算力数据中心基础设施，非打新项目。）, @neuralcontlabs（工业物理AI研究机构，无推文无发行信息。）, @amiasmg（QED 合伙人个人投资号，内容为 fintech 观点转发，非项目官方号，也无任何打新/参与信息。）, @Uni_Hexa（已上线运营的比特币资产 DEX，发布的是 v1.3.0 与挂单系统迭代，非极早期未开盘项目。）, @ZKGraph（代币已在 Solana 上线并公布 mint 地址，属已发币项目，仅在讨论后续新链与 perp 规划。）, @QEDInvestors（知名 fintech 风投机构官号，内容为行业报告与投资观点，非打新项目。）, @Peplord（PulseChain/HEX 行情与叙事 KOL 号（近 9000 推），已有 PulseTickers 产品，非极早期打新。）, @Bakxys（LayerZero Labs CBO 个人号，内容为公司播报与观点，属个人 KOL 不在收录范围。）, @Rahim4369（个人撸毛/宣传号，围绕 TapeOutWorld 与币安活动刷贴，非项目官方号。）, @Testnetly（已运营多年的测试网/空投任务聚合媒体号，每日荐测，非新项目官方发行方。）, @CrusherHODL（PulseChain 生态个人分析师/YouTuber，2.6 万推全为行情与情绪转发，非项目官方号。）, @LayerZero_Labs（LayerZero Labs 主账号，ZRO 早已发行上线，属于成熟老项目、基础设施，不满足「极早期、仍可参与」）, @dr_pegger（个人 KOL 号，专注 PulseChain 宏观与生态评论，非项目官方账号，也无新盘可参与）, @VexicanHexican（HEX/PulseChain 社区个人号，非项目官方账号，内容为喊单与社区动员）, @blakecduncan（个人工程师账号（Alchemy），内容为以太坊/智能账户技术评论，非极早期新盘官号）, @DeFiTriggs（个人 PulseChain 交易员/KOL 号，非项目官方账号，内容为晒单与币价喊话）, @yourfriendSOMMI（YouTube 加密 KOL 个人号，内容为宏观行情观点，非项目官号）, @LoopScale（Solana 订单簿借贷协议，产品与代币均已上线运营多年，属成熟项目，不满足极早期条件）, @HalseyHuth（个人账号（PayBox/MoonPay 任职、投资人兼 scout），内容为 AI 与 x402 观察，非项目官号）, @PayBox（面向 AI Agent 的钱包/支付产品官号，4.5 万粉丝、多端已上线，属成熟基础设施，无新 mint/开盘可参与）, @kleffew94（个人账号，x402/Coinbase 背景，非项目官号，无打新或铸造线索。）, @Auto_Router（官号为 AI 模型路由 SaaS，非加密打新/发射台，无 mint 或预售。）, @heypcbai（AI PCB/硬件设计平台官号，非加密项目，无代币或铸造安排。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，无新发射或参与入口。）
- 404/失效 (2): @giwa, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3381)：ufNext=1780, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
