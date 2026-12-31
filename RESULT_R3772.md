# RESULT R3772

- 时间：2026-12-31 22:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.4 -> 108.391 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2628 -> 2678 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=403, bytes=3010675)

## 新收录 (3 张)

- truxfun｜Trux｜@truxfun｜台子/Meme｜focus:false｜links.x=https://x.com/truxfun｜X Layer 官方发射台项目的官号，12-31 首发并自述 Soon，属仍可参与的极早期官号预告，予以收录。
- frens699｜Frens｜@Frens699｜打新｜focus:false｜links.x=https://x.com/Frens699｜项目官号，极早期、仍可参与，名称 Frens、有 Base 定位，官号自己以 coming very soon 发预告，按新门槛照样收录。
- slipnib｜Slipnib｜@slipnib｜Elysium 生态｜focus:false｜links.x=https://x.com/slipnib｜官方账号极早期，面向 Hyperliquid/Elysium 的池子发现与私密交易终端已上线，可参与

## 观察 / 拒绝

- watch (3): @memenewsnet_（官号虽发推「$MNN will launch soon」，但 bio 已挂 pump CA 表明可能已发币上线，是否仍可参与待核实，故只列观察、不建卡。）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 链上的 AI 代理集群控制层，官方账号极早期且控制台与开源 SDK 现已开放可参与）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号，$LCI 预 TGE 空投 Season 1 正在进行，封闭测试可加入，TGE 定于 2027 Q1）
- reject (28): @zerotorich（个人 KOL、抽奖转发型账号，并非项目自己的官方推特，所提 NFT 项目均为第三方。）, @aymandefi（加密 KOL、营销与播客主持人个人号，非任何项目的官方推特。）, @mdp_sec（AI 漏洞挖掘个人账号，内容为 bug bounty 技术分享，无任何加密打新项目属性。）, @sr_faucet（相关代币已在 pump.fun 发币上线，持币数已超 20 万，属已上线项目，不符合极早期门槛。）, @RunningJarvis（内容为 Jarvis 段子配图，且已以 $STRK 运行，无任何极早期打新或参与预告。）, @mangusxbt（个人加密 KOL 与空投博主，讨论第三方项目，非项目自己的官方推特。）, @chaddu（Austin 线下高尔夫练习场创始人个人号，与加密打新无关。）, @Treggs6（Seedplex 关联者个人账号，非项目官方号，无自有项目发射或参与入口）, @amiasmg（QED 合伙人个人号，只谈 fintech 与 AI，不是项目官方号）, @StarknetBro（Starknet 社区梗图或搬运账号，没有项目发射或参与入口）, @QEDInvestors（风投机构官号，发布行业报告与投资观点，不是打新项目）, @bestinslotxyz（BRC20 与 BRC2.0 老牌项目、BISDEX 已上线发币，不是极早期）, @StarkMoustache（$STACHE 已于 10 月发币并上线交易，非极早期）, @Bakxys（LayerZero CBO 个人号，以转推与观点为主，不是项目官方发射号）, @DohmFinance（DOHM 已结束债券周并进入主网前阶段，属已发币/老项目，非极早期可参与。）, @LayerZero_Labs（LayerZero Labs 官方实体号，已发币 ZRO，属老项目/基础设施。）, @Ducatstable（Ducat 主网已上线并已发币，属已上线老项目。）, @blakecduncan（个人号，Alchemy 工程师，非项目官号。）, @LoopScale（Loopscale 已上线运营的借贷协议，属老项目。）, @HalseyHuth（个人号，Moonpay/PayBox 员工，非项目官号。）, @PayBox（PayBox 已上线产品（iOS/Android/Web），属成熟项目非极早期。）, @kleffew94（个人号，x402 合著者，非项目官号。）, @caleb_banister（个人号，LayerZero 联合创始人，非项目官号。）, @arilitan（个人号，前 LayerZero COO，非项目官号。）, @DefinitiveFi（跨链订单基础设施已产品化上线（Flash API 被 OpenSea、Matcha、Moonshot 等接入），无新代币发行、无 mint/预售/等待名单，属成熟存量项目，非极早期。）, @repponet（$REPPO 已发币并在 Base 上持续回购、销毁与提供流动性，官网有 ARR 数据并筹备迁移 RH，属已上线老项目，不可早期参与。）, @omniriskio（官号只发风险认知类行情短文，没有任何 mint、预售、waitlist、申请或正式上线预告，且最新更新停在 6 月，无可参与早期事件。）, @StarknetDegenz（$DEGENZ 已是流通运行的 Starknet 社区 Meme 币（含 Pumpfun/图表引用与社区定投），属已发币老项目，无新发行或早期参与动作。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3773)：ufNext=2678, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
