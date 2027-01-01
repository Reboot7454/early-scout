# RESULT R3830

- 时间：2027-01-02 03:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 104.945 -> 104.934 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2411 -> 2461 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2991849)

## 新收录 (1 张)

- astrorascals｜Astro Rascals｜@AstroRascals｜打新｜focus:false｜links.x=https://x.com/AstroRascals｜Base上10,000个外星人NFT项目，官方推特宣布Discord免费白名单已开放，目标在1月31日OpenSea铸造，目前处于极早期且仍可参与。

## 观察 / 拒绝

- watch (1): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Pre-TGE空投Season 1正在进行，TGE定在2027年Q1，封闭beta仍然可以加入，项目处于极早期且仍可参与。）
- reject (32): @ctrlcreep（个人创作者账号，无项目/代币/打新信息，非加密项目官号。）, @jzl86（DeepMind 研究员个人号，讨论AI论文，非加密项目。）, @stockstreet（股票行情/微盘股推送号，撞名Tape类，非加密项目。）, @MrRayInk（$MRAY 已在 MANTA 上线发币，属已上线项目，非极早期。）, @CallOfTheStarsX（NakedArmy 品牌 NFT 艺术活动号，非打新/发射台，且已运营较久。）, @ClawrenceOnInk（$CLAWRENCE 已发币并在运行回购销毁，属已上线 meme，非极早期。）, @DNworks_（Ronin Ichizoku NFT 项目已进入 WL/路线图阶段，非极早期打新，且为NFT非发射台。）, @WeirdW3Nerd（KOL/品牌设计个人号，做NFT抽奖推广，非项目官号。）, @yvngxruddy2_0（Tesser 创始人个人号，内容为行情观点，非项目官号打新。）, @satheghishere（视频创作者/KOL，做游戏与平台推广，非项目官号。）, @Treggs6（这是个人从业者的KOL账号，只发布代币发行机制的观点和关于Seedplex的讨论，没有项目官方账号发布的新项目预告。）, @amiasmg（这是QED Investors合伙人的个人账号，推文都是对于fintech和AI的观点，既有多年历史，又不是项目官方账号。）, @DogiDrc20（DOGI是2023年就已经发币的DRC20老项目，本轮只有社区维护内容，以及新市场和测试网的计划，已经过了极早期。）, @inkrouters（这是Ink上的私密推理基础设施，inkrouter-mcp已上线并有下载数据，属于已经上线的基础设施，并没有代币、mint或预售发布。）, @QEDInvestors（这是QED风投机构的官方账号，内容都是fintech投资报告和机构动态，不是项目发行，也没有可参与的机会。）, @kaleidoswap（这是面向比特币层RGB的兑换与浏览器钱包工具，扩展1.0已经部署到主网并开源，属于已经上线的基础设施，没有新的发行安排。）, @Leanboysol（这是Solana后量子硬件签名项目，其pump.fun代币已经部署，并作为赏金支付代币使用，因此不属于尚未发币的极早期阶段。）, @Bakxys（这是LayerZero Labs CBO的个人账号，内容为高管观点和ATLAS宣传，并非项目官方账号的发行信息。）, @LiquidiumFi（已上线运营的跨链借贷协议，有真实借贷量与审计，属成熟项目非极早期打新。）, @turretobelisk（TURRET代币已上线并已分发分红，属已发币项目，非极早期。）, @LayerZero_Labs（LayerZero官方实体号，已发ZRO代币，属成熟基础设施非打新。）, @sonsofsatoshi0（Bitcoin Ordinals老项目，2024年创建，无新发行预告。）, @TheAntAcademy（NFT教育/研究KOL号，非项目方，不属打新标的。）, @blakecduncan（Alchemy工程师个人号，讨论基础设施，非项目发行。）, @caissonone（CAISSON发射台已上线并已发$ONE代币、87个代币已发射，属已运营项目非极早期。）, @pawupdotsh（PAWUP发射台已上线主网并已发币，属已运营项目非极早期。）, @LoopScale（Loopscale已上线借贷协议，有真实TVL与产品，属成熟项目。）, @HalseyHuth（Moonpay/PayBox团队成员个人号，非项目发行方。）, @PayBox（已上线成熟产品（iOS/Android/Web、57万用户），非极早期打新项目）, @kleffew94（个人号，讨论 agent 界面与 x402，非项目官号）, @caleb_banister（LayerZero 联创个人号，无新项目打新预告）, @arilitan（前 LayerZero COO 个人号，现为保姆遛狗，无项目打新）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3831)：ufNext=2461, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
