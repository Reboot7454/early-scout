# RESULT R3544

- 时间：2026-12-27 02:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.479 -> 113.465 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 579 -> 629 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=419, bytes=3000540)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @fliqgg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官网和官号都极早期（tw15/fwing1），官号 12-26 确认白名单开放 24 小时、仍可申请，按新门槛两条就够，收录。）, @0xwillypicky（个人找早期项目的号，在替 @robi20app 发 GTD，发的不是官方信息；官方账号不在待审，先放观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态官方号，极早期且测试网已全面开放，可创建并以 $DOGE 计价交易代币，仍可参与）
- reject (31): @stablemark_（2021 年开设的个人防骗/看项目 KOL 号，只转述别人项目的复盘，不是项目官方账号。）, @Kore313xo（造型师/创意人个人号，内容跟加密打新无关。）, @ku2125133390752（中文个人玩家号（120 粉），只晒自己参与铭文和转述别家代币经济，不是任何项目官方账号。）, @IQIM_Caltech（加州理工量子信息研究所官方学术号，跟加密打新无关。）, @JQInews（马里兰大学/NIST 联合量子研究所官方号，纯科研新闻。）, @KayonNew19（NFT 研究员个人号，只转发别家项目邀请链接（BlockBond、ink20、Bibi20、Nylum），不是官方账号。）, @Hey_Nahid_（内容创作者/推广个人号（tw 4.3 万条），只发日常和软文推广，不是项目官方账号。）, @liamihorne（Optimism 联合创始人个人号，现在 @tempo 做成熟的支付钱包产品，不是极早期打新项目。）, @amiasmg（QED 合伙人个人号（前美财政部），非项目官号，无任何打新或可参与动作）, @QEDInvestors（风投机构官号，发布 fintech 报告与播客，非打新项目）, @Bakxys（LayerZero Labs CBO 个人号，ATLAS 已正式上线，非极早期且无可参与窗口）, @flipwf（公平发射台已上线以太坊/Base/BNB 三链且 $FLP 已发行，非极早期）, @LayerZero_Labs（LayerZero 官方号但项目已成熟发币（ZRO），仅公告回购，无新股或参与机会）, @blakecduncan（Alchemy 工程师个人号，以太坊/抗量子讨论，非项目官号亦无打新）, @LoopScale（Solana 借贷协议已长期上线运营，有多个成熟金库产品，非极早期）, @HalseyHuth（PayBox 开发者个人号，以 AI/agent 观点为主，非项目官号）, @PayBox（AI 代理钱包已全平台（iOS/Android/桌面/Web）上线，成熟产品，无新开盘或参与窗口）, @kleffew94（个人 KOL 号（x402 共同作者），只发观点与幻灯片，无项目发行或可参与入口，非打新标的。）, @caleb_banister（LayerZero 联创个人号，推文多为调侃/转推，无任何新发行或可参与入口。）, @arilitan（前 LayerZero COO 个人生活号（自称保姆/遛狗），无项目、无发行，不收。）, @omniriskio（AI 链上风险分析工具，只有数据看板/营销短文，无代币机制与可参与入口，不属打新。）, @Debot_Official（2021 年起的成熟链上交易终端，内容为产品更新与活动，无代币/预售可参与环节。）, @agentcardhq（YC 支持的 agent 电商支付/SDK 基础设施，无代币或预售安排，属基础设施类不收。）, @getpayos（支付数据 API 服务商，Web2 支付数据生意，无代币与可参与打新入口。）, @evervault（2018 年成立的数据加密/支付安全平台，B2B 合规产品，无代币发行，不属极早期打新。）, @basistheory（支付数据保险库/BIN 智能基础设施，2020 年项目，无代币或可参与发行环节。）, @LasoFinance（agent 原生金融钱包产品，已运营且有融资与客户评价，无代币/预售/白名单，不属极早期打新；「圣诞惊喜」未涉代币。）, @raincards（稳定币支付卡发行商（2021年起运营，21k粉），推文全是活动、合作与合规公告，非极早期项目，也无任何可参与的铸造或预售入口。）, @crossmint（成熟的钱包与支付API平台（32k粉，2021年），企业级基础设施，仅合作集成与访谈内容，非极早期、无参与入口。）, @zakk_okx（OKX Wallet 与 X Layer 负责人个人号，非独立极早期项目，内容为交易所产品更新与抗量子路线宣传。）, @ryanzarick（LayerZero Labs 联合创始人个人号，LayerZero/ATLAS/Zero 均已上线并发行 ZRO，非极早期可参与项目。）
- 404/失效 (2): @holdcomp, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3545)：ufNext=629, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
