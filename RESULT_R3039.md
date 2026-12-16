# RESULT R3039

- 时间：2026-12-16 10:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 152.931 -> 152.762 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 265 -> 315 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=34 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2857192)

## 新收录 (1 张)

- gye-fi｜Gye｜@gye_fi｜GIWA｜focus:false｜links.x=https://x.com/gye_fi｜官号仅3推、创建12-02的极早期项目，自己发布两段预告视频宣布 $GYE 上线 GIWA，符合只看官号预告的收录门槛。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 支持的官方可编程代币发射台，官方账号仅有 23 条推文、处于极早期；已发布多条视频预告，表示即将上线，目前仍在测试网，尚未正式开盘，可以参与。）, @BuildXrp（本轮 BloxBroker 社区 mint 已 sold out 结束，仅模糊提到下一次 NFT 发行（可能更大供应），暂无可参与入口，列观察。）
- reject (29): @getmintmoney（内容全是支付结算与对账营销（12-16 两条同一内容），属支付基础设施，无代币、白名单或铸造线索。）, @yizzle_ev（预测市场体育交易团队招聘与行业社交内容，非代币/铸造类极早期项目。）, @sigdonator（预测市场交易者个人号，仅发播客与聚会社交内容，无项目发行线索。）, @1stprompt（AI 开发者个人号，讨论开源权重模型越狱与监管，无加密项目或发行内容。）, @thisisan_dy（低粉个人号分享 Notties 免费 mint 推荐链接，非项目官号，且 mint 由第三方主导。）, @smolemaru（已有成熟 NFT 与代币（$zaibatsu/$TACHI）并做空投发射台，仅口头说想在 ink 做新东西，无具体打新预告。）, @dumbnamenumbers（0xFacet 联合创始人，内容为 EIP-8182 隐私标准与隐私 AMA，属成熟 Rollup 项目与技术讨论，无打新预告。）, @AndrewSchoen（NEA 投资合伙人宣布 AI 公司 allpurposeai 及 1.8 亿美元融资，与加密打新无关。）, @tax_cuts（AI 药物发现公司 primateria 团队成员个人号，内容为药物分子设计与模拟讨论，非加密打新。）, @perptools（DEXTools 官方永续 DEX，12-14 已上线 LayerZero ATLAS，产品早已跑起来，不是极早期，也不属于可参与的打新。）, @realfi_co（为真实资产提供收益的稳定币已经上线：USDrf、sUSDrf 市值约 320 万美元，已在以太坊部署并开放质押，属于成熟产品，不是极早期打新。）, @vesuxyz（Vesu 是 2024 年就已经上线的 Starknet 借贷协议。近期只是在通报预言机事故的恢复进展，不属于极早期打新。）, @crypto_ninjas（这是新闻和研究媒体账号，发布多条新闻快讯，并不是项目官方号，按规则媒体号和 KOL 号不收录。）, @flarememecoins（这是 Flare 链上数据的第三方分析号和播报号，自己不做发行或打新，只做持仓和铸币数据复盘，按规则不收录。）, @EkuboProtocol（Ekubo 是 Starknet 上 2023 年就已经在运行的开源 AMM 基础设施，当前在推广隐私交易活动和 LP 激励，不属于极早期打新。）, @trovesfi（Troves 是 Starknet 上已上线的 BTC 收益策略协议。10 月 31 日发生约 8.6 BTC 被盗事件后，目前以清退和暂停部分金库为主，不属于极早期打新。）, @ereborbank（Erebor 是在美国获得全国牌照的商业银行，资产规模为 80 亿美元级别，不是加密打新或极早期项目。）, @Dog_Planet_ERC（Dog Planet 是 2021 年就开始的老 NFT、Ordinals 与链游项目，推文主要是已有产品（Colony 游戏、DPC、DPS 挖矿、复刻 NFT），不属于极早期打新，而且游戏类项目按规则不收录。）, @nomorelabs（成立多年的链上艺术团体，本轮官号自行宣布「Comrades of the Hood」推迟到明年，无新开盘可参与，属老项目延期。）, @baltexio（已上线的跨链隐私兑换产品，功能与个人账户持续迭代，属成熟工具非极早期打新。）, @Kinetiq_xyz（Elysium 已于 11-09 宣布 live 而非 testnet/公告部署，且主体为成熟项目并召开投资人电话会，不收。）, @zkcodex（多链钱包追踪/空投工具，功能（MCP、Quests、身份）陆续上线，属基础设施非极早期新项目。）, @MaHaDi71Dm（个人 KOL 聚合号，内容是免费 mint 转播、行情与推广链接，非项目官号。）, @upshift_fi（稳定币收益基础设施，金库已在 30+ 链上线并有 Uphold 合作案例，成熟非极早期。）, @AnchorWatch（比特币托管与保险服务商，已有多家机构客户与产品线，属成熟 BTC 基础设施，不收。）, @Re7Labs（老牌 DeFi 金库策展方，本月只是发布存量金库业绩与新金库列表，非早期项目。）, @bittensor（已上线的主网项目，且该账号 20 条全为转推、0 条原创，非极早期官号预告。）, @btc_quantum（纳斯达克上市公司BTQ背书的比特币后量子分叉链，目前只有测试网、主网目标2027Q1，没有代币/ mint/预售/白名单等可参与动作，属基础设施而非打新。）, @silentguyy66（个人号，内容全为 GPT/Grok 等 AI 工具使用技巧视频刷屏，无项目方官号定位，也无任何 mint/预售/白名单等打新动作。）
- 404/失效 (1): @giwa
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3040)：ufNext=315, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
