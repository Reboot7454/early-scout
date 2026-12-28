# RESULT R3624

- 时间：2026-12-28 18:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.646 -> 111.633 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1462 -> 1512 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=443, bytes=3042561)

## 新收录 (1 张)

- showrunnerhq｜ShowRunner｜@ShowRunnerhq｜台子/Meme｜focus:false｜links.x=https://x.com/ShowRunnerhq｜官号12-27新建、仅有5条推文，是面向AI视频创作者的代币发射台，并已开放$50K创作者基金申请，属于极早期且仍可参与的项目，符合收录的两条门槛。

## 观察 / 拒绝

- watch (3): @Onchainhuntz（这是一个以 NFT 白名单抽奖和自家 Hijabi Lady 免费 mint 为主的 NFT 社区与 alpha 类账号，不是代币层面的极早期打新标的，所以先列入观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布 DogeOS 测试网全面开放、可发币交易，属极早期发射台且仍可参与）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方账号，核心产品 Tolly RGB 已在比特币 signet 上线并明确预告主网临近，仍处极早期且可参与。）
- reject (30): @leverage_layer（这是 X Layer 上的永续杠杆协议，V2 合约已经部署，$Leverage 已经发币并销毁，多个标的也可以进行杠杆交易，因此它属于已发币上线的项目，而不是极早期打新项目。）, @sterlingaixyz（这是 X Layer 上的 RWA 收益层，已经有 STERLING 代币，积分计划于 9/30 结束，官号从 9 月底起没有更新，因此不属于极早期的新发行项目。）, @Glen_Ignix（这是 Ignix 负责人的个人账号，内容以观点评论为主，Ignix 代币与产品已经上线，因此它属于个人账号，并不是极早期发行号。）, @SahalElmi_（这是个人账号，其简介称在做 AI 基础设施 Galatica，推文内容都是社交性质或招聘性质的提问，没有代币发行或可参与的入口。）, @perpimons（这是 Solana 上的宠物化 perps 应用，12-10 已经发币，简介中附有合约地址 CA；近期功能密集上线，因此它属于已经发币并且偏游戏化的项目，不予收录。）, @nicholasjgannon（这是个人账号，账号主是 Google DeepMind 研究员，内容为 AI 研究评论与 Substack 文章，没有任何加密资产发行线索。）, @0xRajeev（这是以太坊安全领域知名的个人账号，推文是安全与去中心化方面的观点和转发，不是项目发行账号。）, @tD_0101（这是个人链上分析师账号，内容是拆解开发者的捆绑持仓与刷量推广，不是项目方或发射台。）, @Oringold_（中文 MEME KOL 个人号，只发 CAS20 叙事与短评，非项目官号）, @amiasmg（QED 投资人个人号，只转发 fintech 观点，无任何打新预告）, @ethnimbus（以太坊客户端基础设施团队官号，2019 年至今成熟项目，非极早期打新）, @QEDInvestors（老牌 fintech 风投机构官号，只发行业报告与投资观点）, @Bakxys（LayerZero CBO 个人号，非独立新项目官号，ATLAS 为公司既有产物）, @LayerZero_Labs（LayerZero 官方机构号，ZRO 已上线，仅发回购公告，非极早期）, @blakecduncan（Alchemy 工程师个人号，只谈智能账户与 AI 观察，无项目预告）, @LoopScale（Solana 借贷协议官号，成立已久、多个金库在运营，非极早期）, @HalseyHuth（PayBox 创始人个人号，项目已上线运营，非极早期打新）, @PayBox（AI Agent 钱包产品已成熟上线（45K 粉、iOS/Android/桌面端齐全），非极早期且无任何打新、铸造或可参与事件。）, @kleffew94（个人号：x402 白皮书作者、前 Coinbase，发的是个人观点与转发，无自有项目打新事件。）, @caleb_banister（LayerZero 联创个人号，推文多为表情与玩笑，非项目官方发行账号。）, @arilitan（个人号，前 LayerZero COO，仅 2 条原创且为转推与生活内容，无项目打新信息。）, @extendedapp（已发币上线：XTEN 空投签署、销毁与买回进行中，属老项目/已上线阶段，不再符合极早期门槛。）, @omniriskio（AI 风控数据产品，3565 条推文全为观点式营销，无官方公告的发行、铸造或早期参与入口。）, @Keji_Giwa（非加密项目：尼日利亚水上乐园主理人，推文为票务与治安声明，与打新无关。）, @misaENFP（OKX 品牌经理个人 KOL 号，内容为行业科普与社区抽奖，无自有项目或打新事件。）, @RGBMap_（RGB 资产注册/数据可用性基础设施，推文全为知识科普与验证指南，属基础设施且无发行或可参与事件。）, @boros_fi（Pendle 旗下的资金费率交易产品已正式运营（2026 年交易量 187 亿美元、OI 高点 4.37 亿），属于成熟产品，并非极早期且仍可参与的打新机会。）, @cbspears（个人 KOL 或媒体账号（Blockspace 联合创始人），RuneCal 是其个人业余项目日历，并非极早期打新项目的官方账号。）, @FelixWu88888（个人账号（TapeOut《一城一桌》线下活动主理人），内容全为线下饭局运营与流程说明，并非 TapeOut 项目官方账号，也无任何早期发行或参与窗口。）, @D2_Finance（这是一个链上多策略衍生品基金，2023 年就已开始运行（本轮推进至 Epoch 34），属于成熟基金产品，并非极早期项目；本轮只有旧 epoch 在 1 月 15 日结算，没有新的 mint 或预售窗口。）
- 404/失效 (4): @mountkoya_, @https, @marygooneratne, @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3625)：ufNext=1512, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
