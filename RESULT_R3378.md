# RESULT R3378

- 时间：2026-12-23 12:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.197 -> 116.194 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 14, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1630 -> 1680 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=368, bytes=2895523)

## 新收录 (2 张)

- bloophq｜BLOOP｜@BLOOPhq｜打新｜focus:false｜links.x=https://x.com/BLOOPhq｜Ink链上$BLOOP代币+NFT项目，官号活跃且已公布合约地址，仍处早期可参与阶段
- hare-xyz｜Hare by GSR｜@hare_xyz｜挖矿｜focus:false｜links.x=https://x.com/hare_xyz｜GSR 背书的链上信贷与金库平台官方号，官号自己发布 coming soon 预告且金库现已开放存入，属仍可参与的早期项目。

## 观察 / 拒绝

- watch (4): @HireArtie（AI员工产品，仅1条推文无任何代币/打新预告，暂列观察）, @shapesSI（仅1条推文高浏览但无代币/打新预告，定位模糊，暂列观察）, @ZKGraph（Starknet/Solana跨链发射协议，但已发币并锁仓，非极早期可参与。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 上无需许可的 NFT 发射台官方号，账号极新（32 粉、39 推），官号宣布 Genesis 3333 枚抗量子 NFT 仍可支付 STRK 铸造。）
- reject (28): @4earthinc（水处理硬件公司，2021年老号，与加密打新无关）, @VelocityTurbine（数据中心燃气轮机硬件公司，非加密项目）, @presceralabs（Linux内核漏洞研究实验室，非加密打新项目）, @fabPlane（PCB设计工具/硬件内容号，非加密打新项目）, @westkitedotcom（物理世界数据API公司，非加密打新项目）, @arkteran（AI旅游/网络安全公司，已融资$19M，非加密打新项目）, @withturnstile（CI工具类账号，0条推文，无任何加密打新信号）, @TruePrintSeal（链上研究/情报平台，非打新发射或可参与早期项目，且产品2027年才上线。）, @amiasmg（QED Investors合伙人个人号，非项目官号。）, @Uni_Hexa（已上线运营的BTC资产现货交易市场，非极早期打新。）, @QEDInvestors（老牌风投机构官号，非打新项目。）, @Peplord（PulseChain生态KOL/媒体号，非项目官号。）, @Bakxys（LayerZero Labs CBO个人号，非项目官号。）, @Testnetly（测试网聚合/任务平台，非打新发射项目。）, @CrusherHODL（PulseChain生态KOL/分析师号，非项目官号。）, @LayerZero_Labs（LayerZero Labs官方号，已成熟基础设施项目，非极早期打新。）, @dr_pegger（PulseChain 宏观策略分析 KOL 个人号，非项目方，无任何铸造/预售/上线线索。）, @VexicanHexican（Hexican/PulseChain 社区 KOL 个人号，无项目官方身份与打新线索。）, @blakecduncan（Alchemy 工程师个人账号，讨论 EIP/AI 智能账户，属个人号非项目方。）, @DeFiTriggs（PulseChain 社区喊单 KOL 个人号，非项目官方，无铸造或预售线索。）, @yourfriendSOMMI（YouTube 宏观内容 KOL（4.2 万粉），个人号非项目方，无任何打新线索。）, @LoopScale（成熟 DeFi 借贷协议（3.6 万粉、2021 年账号、多产品与金库已长期上线），非极早期项目。）, @HalseyHuth（PayBox/Moonpay 创始人个人账号，属个人号而非项目官方推特。）, @PayBox（已成熟上线的 AI Agent 钱包产品（4.5 万粉、1362 推，iOS/Android/桌面/网页全端可用），非极早期且无代币发行线索。）, @kleffew94（个人号：x402 合著者，以个人观点、AI 产品和转推为主，无项目官方打新动作；已知项目不属于早期可参与范畴。）, @Auto_Router（AI 模型路由 SaaS 工具，没有代币、mint 或白名单，属于非加密基础设施产品，因此不收录。）, @heypcbai（AI 原生 PCB 与硬件设计平台，热度很高，但没有代币、mint 或白名单等链上参与方式，属于非加密产品。）, @caleb_banister（LayerZero Labs 联合创始人的个人账号，只发布日常互动和转推，没有官方打新预告，也不是项目官方账号。）
- 404/失效 (2): @giwa, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3379)：ufNext=1680, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
