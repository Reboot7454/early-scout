# RESULT R3668

- 时间：2026-12-29 18:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.032 -> 110.012 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 545 -> 595 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3052785)

## 新收录 (2 张)

- ordforge｜ordforge｜@ordforge｜打新｜focus:false｜links.x=https://x.com/ordforge｜官方账号于极早期宣布 whitelist 开放，其中包含关注官方账号、引用推文和提交地址；目前仍可参与，首次 forge 免费。
- cachalotink｜Cachalot｜@cachalotink｜打新｜focus:false｜links.x=https://x.com/cachalotink｜官方账号自己发布了『Coming soon』预告，并已在 Ink 主网进行真实交易演练（试买，并明确说明这不是正式开盘），符合极早期官方账号预告的收录条件。

## 观察 / 拒绝

- watch (6): @HumanBehindArt（账号很新，但没有发过推文，也没有任何预告或参与入口，因此先放入观察名单，等待官方账号发声。）, @nikoIaisinclair（这是个人号在推广新项目 @BlockBondETH，也就是 10,000 份由链上代码绘制的债券；项目极早期，但这里不是项目官方账号，而且没有 mint 信息，先观察。）, @run_terreva（账号极早期（22 个粉丝，12-21 创建），但简介里已经挂了 pump.fun 合约地址，推文是射频知识科普，没有发行环节，因此先列入观察。）, @wiuwiu1189（这是个人艺术家账号，暂时代替 $BULLY 官方账号，官网和官方账号仍在建设中；代币已经可以交易，缺少独立官方账号，先列观察。）, @mcquonalds（Meme项目已发币$MCQ，allowlist细节未公布，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台，官号宣布testnet开放，仍可参与。）
- reject (26): @baobab_ventures（这是 deep-tech VC 基金官号，没有推文，也没有任何代币或发行计划，因此不属于极早期打新。）, @mimcoinbtc（这是 2021 年的老项目：$MIM 和 Ordinals 已经上线并发币，不属于极早期新发行。）, @iDosGamesEngine（这是从 2022 年就开始运营的游戏平台，共有 588 条推文；游戏类项目不收录，而且它也不在打新环节。）, @jabbar2078907（这是个人号，原创推文只有 1 条，转推 19 条；互关数 2413 远超粉丝数 294，疑似互动农场，不是项目官方账号。）, @OGAudit（加密审计/评测媒体号，非项目方，非打新标的。）, @UmbraPrivacy（已上线运行的隐私协议，非极早期可参与项目。）, @amiasmg（QED投资人个人号，非项目官号。）, @RGB_Pioneers（RGB生态资讯聚合媒体号，非项目方。）, @OnChainGm（已上线多链签到/水龙头平台，非极早期。）, @Oringold_（中文Meme喊单KOL个人号，非项目官号。）, @QEDInvestors（传统VC机构号，非打新项目。）, @Bakxys（LayerZero高管个人号，非项目官号。）, @LayerZero_Labs（LayerZero 官方机构号，已发币 ZRO，非极早期打新项目）, @AuraLayer（AI 收件箱产品，仅借 Montra 发币，非打新/发射台项目）, @blakecduncan（Alchemy 工程师个人号，非项目官号）, @LoopScale（已上线借贷协议，老项目，非极早期）, @HalseyHuth（Moonpay 员工个人号，非项目官号）, @PayBox（已上线 AI agent 钱包产品，非极早期打新）, @kleffew94（个人号，讨论 agent 界面，非项目官号）, @HODLonAnubis（$HODL 已上线并达 20M 市值，老 meme 项目）, @AstraCoreGlobal（已上线钱包产品，非极早期打新）, @Anubis_Labs（Anubis 生态孵化机构号，非极早期打新项目）, @caleb_banister（LayerZero 联合创始人的个人号，只有闲聊和转推，没有新项目，也没有任何可参与的开盘或 mint。）, @Rocket_Swap_（Anubis Chain 上早于 2023 年就上线的成熟 DEX，V2/V3 交易和流动性功能都已在运行，没有新开盘或预售可参与。）, @arilitan（前 LayerZero COO 的个人账号，几乎全是转推，讨论了公开上线的项目但没有代币发行或参与入口。）, @omniriskio（AI 链上风险情报和行情解读类账号，只有观点推文，没有代币发行、mint 或预售预告，也长期没有更新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3669)：ufNext=595, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
