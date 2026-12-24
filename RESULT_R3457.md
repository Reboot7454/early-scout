# RESULT R3457

- 时间：2026-12-25 07:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 114.88 -> 114.878 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2463 -> 2513 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=32 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=420, bytes=2984886)

## 新收录 (1 张)

- stackupfun｜stackup.fun｜@stackupfun｜台子/Meme｜focus:false｜links.x=https://x.com/stackupfun｜官号自建 Solana memecoin 发射台首日上线、零创建费+池深自适应费率，仍可参与发币

## 观察 / 拒绝

- watch (2): @SUPERQURVE（2026-12-24 新建的极早期账号，但 0 推文、无 bio、无官网、粉丝 4，官号尚未发出任何预告，暂无可确认信息，列观察待其发声后重判。）, @mefta_（TapeMind 网关电路验证原型已上线且更新密集，但目前没有代币、mint 或开放参与入口，先列入观察。）
- reject (30): @adamcandoit（MIT AI 安全研究者个人号，推文全为 AI 安全研究、活动与招募，无任何代币、mint 或打新预告。）, @deepenfi（$DEEPEN 已发币并上线交易（46 小时成交 100 万美元、758 持有者），已过极早期参与窗口，按规则已发币上线项目不收。）, @glu_sol（Meteora DLMM 个人 LP 盈亏日志号（印尼语），晒个人收益与自创歌曲，非项目官方号、无发行或打新预告。）, @Kurtaku21（NFT 艺术家个人号，作品 mint 已在 OpenSea 发生且结构出问题，属已铸造 NFT 艺术家内容，不是极早期仍可参与的官方打新。）, @a_barman_（AI 推理市场 AskSurplus 联创个人号，内容为推理路由产品与工程细节，属 AI 基础设施，无代币发行或打新预告。）, @tomsheffie（Looply CTO 个人号，推文是 AI 冷邮件 SaaS 产品试用推广，与加密打新完全无关。）, @favejohn_（个人生活类推文账号（仅有 Telegram 链接），无项目定位、无官网、无任何加密发行或打新预告。）, @goldsmols（原创推文 0 条、全部为转推，bio 仅「NoChillio」，无官网无项目信息，无法确认任何项目官方属性。）, @FalcoDuDee（个人体育迷账号（bio 为「Jets owner」），仅有 1 条原创推文，与加密打新无关。）, @EtchytheAlpaca（Etchy 发射台的吉祥物 meme 币，10 月已上线运行两个月，非未开盘新项目）, @ApexRisingio（$APEX 已上线多链 DEX/借贷老项目，产品已 live，不属极早期打新）, @zodl_app（Zcash 官方系成熟钱包客户端，非打新/发射项目）, @WAPO_Dogekiller（$WAPO 2026-07 已在 PancakeSwap 公平发射、LP 已烧，属已上线老 meme）, @kaepora（密码学家个人账号，内容为研究评论与个人解谜游戏，非项目官号）, @commonwarexyz（共识/密码学基础库工程账号，仅发链接，属基础设施且无发行）, @Dialectic_Group（加密基金/研究机构账号，内容为 DeFi Bench 与投资组合展示，非打新）, @hryhorii77（个人账号，主要为转推与随感，仅侧带提及 afterbook 项目）, @PairSync（股票/加密配对交易数据 API 服务，非打新项目，且属行情数据类）, @Etch（英国 Web 设计开发公司官号，推文都是 CSS 会议和硬件周边的内容，与加密打新无关。）, @Rocket_Swap_（多链 DEX 已于 2023 年上线，V2/V3 池、限价单、Activity 视图均已运行，属成熟老项目，不是极早期项目。）, @CNSpaceflight（这是中国航天发射资讯号，没有代币、发射台或任何加密参与入口。）, @Cokobar（这是伦敦活动票务与推广公司官号，与加密打新无关。）, @ai2humannetwork（Base 上 $A2H 已发币流通四个多月并有真实链上支付，产品早已上线，不属于极早期仍可参与的项目。）, @AstroForge（这是小行星采矿航天公司，推文为 DeepSpace-2 任务进展，无代币或任何打新活动。）, @Avimanyutwt（这是个人 KOL 账号，内容为 AI 话题与梗图日常，没有项目官号预告或任何 mint 信息。）, @HODLonAnubis（$HODL 已在 Anubis 链上线交易，并获得其安全评分，没有任何新的 mint 或预售事件，因此不是极早期参与窗口。）, @EMPEROR158519（这是 TapeOut 生态的 KOL 或社区成员账号，不是项目官方账号，也没有首发或 mint 预告。）, @EShoreSpaceflt（这是航天爱好者个人号，只发布 Wallops 3D 模型和浏览器小游戏，内容与加密打新没有关系。）, @xing8047（这是个人号或 KOL，近期主推「烈日王城」游戏充值拉人头返 40u，不是项目官号，也不存在可参与的早期打新。）, @sendmoodz（这是个人号，内容为 Ekubo 的 LP 策略与 propAMM 讨论；Ekubo 已是上线老协议，不是早期打新项目。）
- 404/失效 (1): @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3458)：ufNext=2513, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
