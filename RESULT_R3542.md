# RESULT R3542

- 时间：2026-12-27 01:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.528 -> 113.523 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 479 -> 529 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2998215)

## 新收录 (1 张)

- oreumnetwork｜Oreum Network｜@oreumnetwork｜挖矿｜focus:false｜links.x=https://x.com/oreumnetwork｜极早期自动化原生 L1（官号仅 43 条、2026-06 建号），官号已开放挖矿 App 与大使申请，并预告 OG KYC 名额与早期测试网，仍可参与。

## 观察 / 拒绝

- watch (3): @fliqgg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号处于极早期（tw=15，建号 2026-11-30），已自行发布 whitelist open 与可参与申请，符合新收录两条门槛。）, @0xwillypicky（这是个人 alpha 号，正在替 @robi20app 分发 GTD 名额，并非项目自己的官方推特；暂不建卡，待官方号另行核验。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（fol 61/fwing 20，tw 82，2026-11 建号），宣布 DogeOS Chikyū 测试网全开放，任何人可创建并交易代币，仍可直接参与，符合「官号+极早期+仍可参与」两条门槛。）
- reject (30): @coven_xx（这是个人 NFT 交易/评论 KOL 号，只转述他人项目（PebbleCrows、holdcomp、BlockBond 等），并非项目自己的官方推特。）, @stablemark_（这是加密安全研究/早期 alpha 个人的账号，只做复盘和打假，不是任何项目的官方推特。）, @ku2125133390752（这是中文散户个人号，内容是情绪记录和他人代币经济学转述，既非项目官号，也无参与入口。）, @IQIM_Caltech（这是 Caltech 量子物理研究所的官方学术账号，与加密打新无关。）, @JQInews（这是马里兰大学/NIST 的量子联合研究所账号，属于学术机构，非加密项目。）, @KayonNew19（这是个人 NFT 研究者或 KOL 账号，内容只是参与和转发他人 mint，并非其自有项目的官方推特。）, @Hey_Nahid_（这是加密内容创作者或商务 KOL 账号，只推广第三方项目，并非项目自己的官方推特。）, @liamihorne（这是 Optimism 联合创始人的个人账号，讨论的是已经上线的 @tempo 支付或钱包基础设施，既非项目官号，也非打新标的。）, @clanker_world（Clanker 已是成熟上线项目（3.7 万粉、5.7 万推文、代币已流通并接入 Ink/Base），非极早期可参与标的。）, @Poorboyai（生态已正式上线并发行 $PBAI/$PBLP、开放代币购买入口，属已发币上线项目而非极早期打新。）, @DebotZHT（已是成熟链上交易终端的官方中文号，内容为功能更新与接入公告，属基础设施工具号，不属打新。）, @lakzonevn（第三方 mint 日历/撸毛聚合 KOL 号（非项目官号自身发声），按规则不建卡。）, @amiasmg（QED 投资人的个人号，只有 fintech 观点转发，无新项目发射或参与窗口。）, @QEDInvestors（传统 fintech 风投机构官号，仅发布行业报告与被投案例，无加密发行或参与入口。）, @Bakxys（LayerZero Labs CBO 个人号，转述 ATLAS 等已上线产品动态，属个人/内部人账号不收录。）, @LayerZero_Labs（LayerZero 既有机构号且仅 2 条关于回购 ZRO 的财务公告，非极早期项目、无参与窗口。）, @blakecduncan（Alchemy 工程师个人号，讨论 AI 代理账户与以太坊升级，无项目发行信息。）, @LoopScale（已是成熟在运行的链上借贷协议（多个 vault 与 SMB 杠杆均已上线），并非极早期可参与的打新项目。）, @HalseyHuth（这是个人账号（Moonpay/Paybox 员工），不是项目官号，不符合新收录第一条。）, @PayBox（面向 AI agent 的钱包/卡片产品已全面上线（iOS/Android/桌面/Web），属成熟基础设施，不满足极早期仍可参与。）, @kleffew94（个人账号（x402 联合作者、前 Coinbase AI GTM），非项目官号，也无发行信息。）, @caleb_banister（LayerZero Labs 联合创始人个人账号，非新项目官号，且 LayerZero 已发币上线。）, @arilitan（个人账号（前 LayerZero COO），内容零散，非项目官号。）, @omniriskio（AI 加密风险情报的内容号，推文为行情叙事短文，无 mint/预售或极早期可参与动作。）, @andrealopezuria（个人/推广账号，只推广 $AGE 与第三方在 Quadra 发行的 $BCAT，非项目自己的官方号。）, @ryanzarick（LayerZero Labs 联创兼 CTO 的个人账号，讨论 Zero/ATLAS 与后量子，项目已发币上线，非极早期新盘。）, @SteakhouseFi（成熟的机构级 DeFi 金库管理方（Morpho/Base 上已运行多款金库），非极早期项目也无新发行。）, @reservoir_xyz（DeFi 收益金库产品（Agua vault 已运行 4 个月、TVL 2000 万+），既非极早期也未开放 mint 或预售，属于已上线老项目。）, @MeteoraEco（Solana 成熟发射台 Meteora 的生态号（2.9 万推、1.8 万粉），仅做 Shipmas 活动与构建者内容，非极早期新项目、无 mint。）, @DefinitiveFi（跨链高级订单交易平台 Definitive 已上线成熟产品（移动端、DCA、热力图），2.7 万粉、6879 推，非极早期且无 mint/预售。）
- 404/失效 (2): @holdcomp, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3543)：ufNext=529, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
