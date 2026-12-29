# RESULT R3672

- 时间：2026-12-29 20:17 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.933 -> 109.925 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 745 -> 795 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=451, bytes=3058620)

## 新收录 (3 张)

- qfrogpeg｜QFrogPeg｜@QFrogPeg｜打新｜focus:false｜links.x=https://x.com/QFrogPeg｜官号自己发「We will coming soon!」预告，且是 X Layer 上极早期量子抗性 NFT 项目（1 Token=1 Frog，4200 枚），仍可参与。
- bluesquareagent｜BlueSquare Agent｜@bluesquareagent｜台子/Meme｜focus:false｜links.x=https://x.com/bluesquareagent｜官号明确「SOON… Square 在 Base 建自己的 B20 发射台」且 waitlist 已开放、代币尚未上线，属极早期可参与的发射台。
- qcast｜QCAST｜@QCast_｜台子/Meme｜focus:false｜links.x=https://x.com/QCast_｜BNB Chain 极早期后量子发射台，官号仅 6 推、57 粉，0 BNB 一键发币现已可参与。

## 观察 / 拒绝

- watch (3): @siroccofinance（X Layer 上 TapeOut 电路约束的杠杆 RWA 协议，主网已可试用但无代币或预售，先观察。）, @usekrisis（用 TapeOut 电路做链上防骗检测器，主网已运行、无代币发行，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的可编程发射台，测试网已全开可发币，官号仅 92 推、63 粉的极早期项目。）
- reject (28): @wavespeed_ai（已成规模的 AI 媒体生成平台（约 9.7k 粉、3000+ 推），无代币、mint 或预售线索，非极早期项目。）, @SkrimpOnInk（代币已上线（CA 已公布并给出 trade now 链接），属于已发币上线，非仍可参与的一级打新。）, @muallimin_biri_（个人账号，仅一条土耳其语寒暄推文，无项目、官网或打新线索。）, @m0dest___（个人 NFT 艺术家号（老号、万粉），推文是创作日常，未给出任何 mint/预售计划或时间。）, @quantperp（$QUANT 代币已在 pump.fun 上线并交易、加池锁定，属于已发币上线；产品虽在 devnet，但一级打新窗口已过。）, @outliercapx（美股/宏观研究型 KOL，子栈付费研究为主，与加密一级打新无关。）, @baobab_ventures（深科技风投基金官号，0 条推文，无任何发行或参与入口。）, @OmegaXReview（个人观点号，推文为行业吐槽与影评，无项目、合约或预售信息。）, @CanaryFunds（Canary Capital 是已发行多只现货 ETF 的机构，非极早期可参与打新项目。）, @amiasmg（QED 投资人的个人号，非项目官方号，无打新信息。）, @OnChainGm（已成型的 Web3 任务、水龙头聚合平台，非极早期新项目或打新入口。）, @QEDInvestors（老牌 fintech 风险投资机构官方号，非项目方、无打新。）, @hashdex（老牌加密 ETF 与指数管理机构，无早期参与机会。）, @Bakxys（LayerZero 高管个人号，非可参与项目官方号。）, @Khasiontape（TapeOut/X Layer 社交应用已上线运营，非极早期打新，且属基础设施类）, @LayerZero_Labs（LayerZero 官方实体号，已发币成熟项目，非极早期）, @blakecduncan（个人号，Alchemy 工程师，非项目官号）, @Nominalcoin1（已发币挖矿项目，KYC 与减半为运营更新，非极早期）, @LoopScale（成熟借贷协议，已上线多链，非极早期）, @HalseyHuth（个人号，Moonpay/PayBox 成员，非项目官号）, @PayBox（已上线产品（iOS/Android/Web），成熟项目非极早期）, @kleffew94（个人号，x402 合著者，非项目官号）, @HODLonAnubis（已发币 meme，市值 20M，非极早期）, @AstraCoreGlobal（已上线钱包产品，成熟项目非极早期）, @Anubis_Labs（AnubisChain 上的生态孵化与资本类机构，推文以建设者内容和辟谣声明为主，无 mint、预售或白名单等参与入口。）, @caleb_banister（这是 LayerZero 联合创始人的个人账号，转推为主，没有官号级打新或预售公告。）, @Rocket_Swap_（AnubisChain 上已上线的 DEX，推文全是 V2/V3 流动性、Range Limit 等产品运营，没有新代币发行或预售。）, @arilitan（这是 LayerZero 前 COO 的个人账号，仅 2 条原创推文且为转推为主，无任何项目发行信息。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3673)：ufNext=795, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
