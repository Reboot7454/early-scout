# RESULT R2818

- 时间：2026-12-11 18:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 12.732 -> 12.579 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1683 -> 1733 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=425, bytes=3202206)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @unseendotmoney（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 上隐私基础设施官号，极早期仍在测试/构建，可参与）, @DeVinci__Bot（本体为规则化 call/分析机器人而非可参与打新盘，自带 launchpad 仅测试网待审计。）, @Frogtoshi_（为既有Bitcoin Frogs创作者人设号，近发无字视频可疑但无任何新项目/mint官宣，暂列观察。）
- reject (31): @MuseByMonday（艺术家/制作人个人号，非项目官号，无 mint/预售预告，仅发 Pharos 概念图。）, @petertherock（数据研究者个人号，只发 Monad 链上数据分析，无项目发行或参与入口。）, @carolinwend（Pantessa 团队成员个人号，非项目官方号；项目为跨链资产 App 且早于本轮。）, @dawidsnyders（Kamino 成员个人号，几乎全为转推，无项目发行或可参与打新。）, @parkonchain（Cosmostation 联创个人号，发链上话题与工具链接，非项目官号。）, @0xbenito_（前 BNB Chain/Mantle 成员个人号，内容为观点与推荐链接，无打新。）, @kartojal（Polymarket 开发者关系个人号，多为转推与本地 AI 硬件讨论，无打新。）, @nick_pennie（Helius 联创个人号，发产品性能更新，已是成熟基础设施非打新。）, @0xSehaj（Veranta 已公开上线并发币、有持有者回购，属已发行项目，非极早期打新。）, @CreativeJack（个人创意/机器人网红账号，非加密项目官号，无 mint 或预售。）, @LayerZero_Labs（LayerZero 官方机构号，已发币上线，非极早期打新项目）, @Dogepay_DRC20（DRC-20 老项目已发币上线，非极早期）, @crypto_ninjas（加密新闻媒体号，纯资讯解读，非项目方）, @DuneFennec（0 推文空号，无任何项目信息）, @TheMazeOS（DogeOS 上的多人迷宫游戏，游戏类不收）, @SWhale_Kas（Kaspa 上已发币的 meme 代币，已上线非极早期）, @caleb_banister（LayerZero 联创个人号，非项目官号）, @arilitan（前 LayerZero COO 个人号，非项目官号）, @BitcoinPuppets（已上线成熟 BTC NFT 社区号，非极早期打新）, @amiasmg（QED Investors 投资人个人号，非项目官方号。）, @QEDInvestors（风投机构官方号，非打新项目方。）, @lakzonevn（第三方每日 mint 汇总/alpha 日历号，非项目方官方号。）, @Bakxys（LayerZero Labs CBO 个人号，非独立打新项目。）, @blakecduncan（Alchemy/ZeroDev 背景个人技术号，非项目发行。）, @LoopScale（Solana 上已上线成熟 DeFi 借贷协议，非极早期。）, @HalseyHuth（Moonpay/Paybox 员工个人号，非项目方发行。）, @PayBox（AI 钱包产品已上线 iOS/Android，属成熟基础设施非极早期打新。）, @flarememecoins（Flare meme 币查询分析工具号，非可参与项目方。）, @newonpolsia（这是通用SaaS聚合/公告机器人号，多语言转发其平台新建的各种非加密服务，不是任何极早期加密项目官号。）, @omniriskio（这是加密货币风险情报/分析工具号，无代币、无mint、无开盘预告，属基础设施类不收。）, @ryanzarick（这是LayerZero CTO的个人账号，讲Zero/ATLAS与后量子路线，属个人号且项目已上线，不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2819)：ufNext=1733, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
