# RESULT R3035

- 时间：2026-12-16 08:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 153.608 -> 153.464 | spendUsdEst≈0.1350
- smartFollow: {"calls": 18, "newHits": 76, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 65 -> 115 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2857536)

## 新收录 (2 张)

- loopsterminal｜loopsterminal（the backrooms）｜@loopsterminal｜台子/Meme｜focus:false｜links.x=https://x.com/loopsterminal｜12-16 刚上线的 Solana Meme 台：每个币绑定两个 AI 模型在终端无限对话生成 lore，官号连发 10 条预告，极早期且仍可参与。
- solgenerator1｜Solgenerator｜@SolGenerator1｜台子/Meme｜focus:false｜links.x=https://x.com/SolGenerator1｜官方号仍极早期（92粉）的Solana无代码SPL发射台，0.049 SOL即可发币并仍在开放招揽，属可参与的早期台子。

## 观察 / 拒绝

- watch (5): @artemi_tech（Artemi 团队今日首发 Solana 公平预售平台 FairStart 并已发行 $FAIR 交易，属已发币上线边缘、无自身 mint/预售窗口，先列观察）, @animemakersol（平台 12-16 刚上线且仍有使用入口，但 $ANIMAKER 已在 pump.fun 发币、无预售或白名单，先观察。）, @outrun_market（官号仅有转推、无任何原创预告，简介与官网仅「Outrun the markets」，无法确认参与方式，列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期可编程代币发射台，官号连发视频预告且状态为 Going online soon，仍在测试网可参与，按发射台规则收录。）, @nomorelabs（老牌 Ordinals 艺术团体，官号自述新系列 Comrades of the Hood 已推迟到明年，暂无铸造条件与入口。）
- reject (27): @unsiloed_ai（AI 文档解析 API 初创（YC、$7.5M 种子轮），无代币、mint 或打新参与通道，属基础设施不属于打新范围）, @brielee_lu（Menlo Ventures 投资人个人号，7 条全为转推、无原创与项目信息，个人号不收）, @AvarthaAI（AI 语音 Agent 推理基础设施（Georgia Tech 分拆团队），无代币/mint 或打新参与计划，属基础设施排除）, @wakefield_ai（账号仅 3 推、一条链接，定位为持续补丁类 AI/开发工具，无代币或 mint 预告，属基础设施不收）, @thirdmomentres（AI 评测研究机构（生命科学 benchmark 调查），纯研究内容，无代币/mint 或任何打新要素）, @Prosaic_int（AI 安全评测研究账号（Image Safety Bench、phony.fm），无代币发行或可参与打新入口）, @sft_hq（仅 1 条「testing」推文、无视频/图片预热，定位 AI 产品（skyflare.tech），无任何打新或代币线索）, @sophia_luo_（Greylock VC 投资人个人号，仅活动合影与转发，非项目官号，个人号不收）, @SelendisAI（AI 视频编辑产品（Archon 模型）开放 waitlist，但为纯 AI 消费产品，无代币/mint 或加密打新参与路径）, @plether_fi（Arbitrum 上美元指数永续 DEX 已主网上线并开启手续费分成，属成熟运营项目，非极早期。）, @realfi_co（真实收益稳定币已多链上线、市值约 320 万美元且有持续 APY 分发，非极早期。）, @influencebyYe（个人 KOL 号，主要发测试网任务与邀请链接，非项目官方号。）, @vesuxyz（Starknet 上成熟借贷协议，2024 年起运营且已处理预言机事故赔付，非极早期。）, @crypto_ninjas（加密新闻媒体号，内容为行业快讯与解读，非项目官方推特。）, @EkuboProtocol（Starknet 上最大 DEX，2023 年起持续运营并已上线私有 swap 等成熟功能，非极早期。）, @hellotradeapp（已上线并真实交易的链上券商App（现货/永续/私测），属成熟产品服务，非极早期打新机会。）, @flarememecoins（Flare链上meme数据播报/分析号，只做第三方链上数据监控，非项目方发行或发射台。）, @trovesfi（Starknet上运行两年的DeFi收益金库，已发币运营且曾遭攻击，属老项目基础设施。）, @ereborbank（美国全国性持牌银行，资产超80亿美元，属传统金融实体，非加密极早期项目。）, @OrecastNews（澳洲ASX矿业公司财报快讯媒体号，非加密打新，与“挖矿”关键字只是撞名。）, @QuantumCats（2023年上线的Taproot Wizards系比特币NFT合集，早已铸造完毕，非新打新。）, @Bitcoin_Punks_（2023年比特币Ordinals 10k PFP老合集，已全量铭刻并交易，非极早期。）, @bitcoinshroom（2024年早期Ordinals合集，已铸造完毕并挂Magic Eden交易，属老NFT项目。）, @Dog_Planet_ERC（2021年即存在的老项目，DPC/DPS已在Base交易并持续挖矿与游戏活动，非极早期新打新。）, @baltexio（私有跨链兑换产品已上线并持续运营（Personal 账户、Nymis 接入等），非极早期打新，无 mint/预售。）, @perptools（DEXTools 官方永续 DEX，产品已主网上线并接入 LayerZero ATLAS，属成熟项目非极早期打新。）, @MaHaDi71Dm（个人 KOL 搬运号，转发各项目免费 mint/抽奖与行情，不是项目方官方号。）
- 404/失效 (1): @invokebio
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3036)：ufNext=115, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
