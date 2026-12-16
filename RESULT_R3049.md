# RESULT R3049

- 时间：2026-12-16 15:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 151.077 -> 150.906 | spendUsdEst≈0.1540
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 765 -> 815 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2861829)

## 新收录 (1 张)

- plum-protocol｜Plum Protocol｜@plum_protocol｜台子/Meme｜focus:false｜links.x=https://x.com/plum_protocol｜BNB Chain 早期发射台，部署即用 bonding curve 交易并带 Floor Pool，官号预告即将开盘，仍可参与。

## 观察 / 拒绝

- watch (7): @metastreamsio（极早期合规官号（fwing=0、tw=0、11 月新号、有官网，被 #alpha-1 捕获），但本轮重判：零推文、既无参与入口也无官号预告，暂列观察而非建卡（非因无钟点）。）, @outrun_market（这是极早期账号（2026-11 创建、6 条推文全为转推），但官号没有发布任何原创预告，因此列入观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号是极早期账号（33 粉、11 月创建），并自发布局视频与预告：它是 DogeOS 上可编程发射台，运行在 Chikyu 测试网，仍可参与。）, @Izero_313（TapeOut 生态社区个人号（非项目官号），仅推广 TapeAI 创作者计划等社区信息，不建卡）, @EMPEROR158519（TapeOut 社区个人分析师号，仅提及 BEM 吸收实验且明确无 launch 日期，不建卡）, @Mr0x_01（TapeOut 生态创作者个人号，提及 Nylum 2,222 Genesis 免费领取但未经官号确认，仅列 watch）, @HandlesLink（官号极早期且产品可用，但属支付基础设施，无代币、积分或白名单等打新入口，暂列观察。）
- reject (26): @1stprompt（AI 开发者个人号，内容为开源模型越狱/去审查技术讨论，无项目官号、无 mint/白名单等任何可参与入口。）, @thisisan_dy（仅 19 粉的个人号，唯一实质帖是转发他人 @thenottiesworld 的免费 mint 推荐链接，非项目自己的官号。）, @getmintmoney（支付服务公司官号，内容为商户结算与对账营销，未见任何代币发行、mint、白名单或等待名单，无可参与动作。）, @smolemaru（已发币老项目（$zaibatsu、$TACHI）的艺术家个人号，35k 推文、2024 年建号，不属于极早期未开盘项目。）, @riverbci（脑机/无声语音硬件公司（rivercomputer.co），20 条全为转推、零原创，无加密代币与任何可参与动作。）, @mostrobotic（YC S26 机器人公司官号，唯一推文是机器人晚宴直播邀请，属非加密硬件/基础设施，无代币与参与入口。）, @sososazesh（Substance 风投基金创始人的个人号，发布首笔支票基金上线，属一级投资机构，非代币/打新项目官号。）, @TobyLevy1014（Alumni Ventures 投资人的个人号，内容为创业/融资/安全赛道评论，无任何加密项目或参与入口。）, @taoroalin（AI 安全研究者个人号（2015 建号），内容为 AI 监管与模型生成图片讨论，无任何加密发射或可参与动作。）, @plether_fi（美元指数永续 DEX 已主网上线，并已开始手续费分成和主网审计，不属于极早期打新项目。）, @perptools（由 DEXTools 支持的老牌永续 DEX，已上线并接入 LayerZero Atlas，不是打新标的。）, @realfi_co（USDrf/sUSDrf 已发币并上线质押和收益，属于已上线老项目。）, @crypto_ninjas（这是新闻资讯媒体账号，通过报道文章和链接推送内容，并非项目方官号。）, @EvoLinkAi（这是已商用的 AI 模型 API 聚合平台，持续售卖模型调用，并没有代币或打新动作。）, @hellotradeapp（这是已上线的链上券商 App（现货和永续都在真实交易），处于私募 alpha 阶段，1.2 万粉，并非极早期打新。）, @mintmeproject（这是 2018 年起运营的发币/交易所平台，推文全是代币上架推广，属于老项目。）, @flarememecoins（这是 Flare 生态的第三方数据/分析频道，只做链上数据播报，并非项目方官号，也没有打新动作。）, @ereborbank（已运营的美国全国性特许银行（资产超80亿美元），非加密打新项目，无发行可参与）, @Dog_Planet_ERC（2021年起长期运营的 Ordinals/NFT 老项目，DPC/DPS 等代币早已流通，非极早期）, @nomorelabs（2023年起的 Ordinals 艺术老团队，新合集 Comrades of the Hood 已宣布推迟到明年，无 mint 窗口）, @Kinetiq_xyz（Elysium 已于 11-09 正式上线，Kinetiq 为成熟项目，不满足「仅 testnet 或公布具体部署」条件）, @AnchorWatch（2022年起运营的比特币托管与保险服务商，企业级金融基础设施，非打新项目）, @bittensor（TAO 早已上线流通的老项目，且该号仅转推、疑似非官方账号）, @upshift_fi（已上线的稳定币收益/金库基础设施，30+链与 Uphold 合作，成熟 DeFi 非打新）, @silentguyy66（个人 AI 内容号，靠 Grok/GPT 教程视频引流，无项目实体，也无代币、mint 或白名单，属个人号不收。）, @stanleywu84（Ankr 联创个人号，仅宣传自家与新公司信息，非项目官方推特，按规则个人号不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3050)：ufNext=815, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
