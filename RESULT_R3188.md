# RESULT R3188

- 时间：2026-12-19 13:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 127（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 129.77 -> 129.632 | spendUsdEst≈0.1250
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1481 -> 1531 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=31 nonNft=29 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=422, bytes=2943974)

## 新收录 (2 张)

- deustrdng｜Genera｜@DeusTrdng｜挖矿｜focus:false｜links.x=https://x.com/DeusTrdng｜Genera 项目官号（bio：giving life to @GeneraNetwork），全程用项目口吻发布 AI 代理小镇与 GEN 挖矿经济模型，并预告「soon you will be able to join the village」。
- ownpermanent｜Permanent｜@ownpermanent｜打新｜focus:false｜links.x=https://x.com/ownpermanent｜Permanent 项目官号（independent 官网 permanent.com、仅 12 推、12-18 起连续预热视频），官号明说「first in get first access」，早期仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (31): @MisterMilard（个人 NFT 收藏/KOL 号（#MIGGLES GANG），只晒 GTD/FCFS mint 战绩，非任何项目官方推特。）, @KurtG（Ink 团队成员个人号（bio「growing @inkonchain」、ex-pro 选手），非新项目官号，Ink 亦非新开盘项目。）, @nft_mint_speed（NFT mint 追踪机器人/媒体号，只播报他人 mint 数据，非项目官号、无自身可参与资产。）, @kus_inaa（NFT 收藏者/space host 个人号，仅转述 Nylum 免费领取与 NoodleFi 白名单，非项目官号。）, @cruelhandeth（Ink Foundation 相关个人号（inkfnd.com），推文是 Kraken Launch 分析与生态基金说明，非新项目官号。）, @blitzkrieg1999（土耳其 NFT 玩家个人号，几乎全为转推和 allowlist 晒单，无任何项目官方身份或自身预告。）, @MazeOfGains（链游 Maze of Gains 项目官号，属于游戏类按规则不收；且已在 Ink 上线运营迁移，非极早期新开盘。）, @DenisLabelle（个人账号，95 推且多为转推与闲聊（Grok bot、影视分享），无项目官方身份与自身预告。）, @LayerZero_Labs（LayerZero 官方号，ZRO 早已发币上线，仅 2 条推文为二级市场增持公告，非极早期可参与标的。）, @DogiDrc20（$DOGI 是 2023 年 3 月首发的 Dogecoin DRC-20 社区币，已发币上线且处于下跌行情，无新预售/铸造窗口。）, @caleb_banister（LayerZero 联创个人号，推文为零散闲聊与图片，无任何项目预告或可参与窗口。）, @arilitan（LayerZero 前 COO 的个人生活号，简介自述保姆/遛狗，仅转推与生活内容。）, @amiasmg（QED Investors 合伙投资人个人号，内容为 fintech/AI 行业评论，非项目方无发行窗口。）, @QEDInvestors（QED 风投机构官号，内容为 fintech 投研与 IPO 报告，非加密发射/代币项目。）, @Bakxys（LayerZero CBO 个人号，ATLAS 官方已宣布上线，属成熟项目公告，个人号内容为合作感谢。）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊/EIP/抗量子技术讨论，基础设施从业者非项目方。）, @LoopScale（Loopscale 为已上线运行的 Solana 链上信贷/金库协议，多产品有实际 TVL，非极早期仅可参与的预售项目。）, @HalseyHuth（个人号，内容为 AI/代理产品点评与 Gulfstream 推荐码，PayBox 产品已上线，无项目发行窗口。）, @PayBox（已上线成熟产品（iOS/Android/桌面），非极早期打新项目）, @omniriskio（AI 风险情报分析工具，非打新/发射类项目）, @ryanzarick（LayerZero 联合创始人个人号，非项目官号）, @OrdDropz（Ordinals 发射/市场平台，已运营且无新发射窗口）, @ohalo（农业生物科技公司，与加密打新无关）, @nairaprop（尼日利亚 CFD 自营交易公司，非加密打新）, @SoftSyncAI（AI CRM SaaS 产品，非加密打新项目）, @SteakhouseFi（成熟 DeFi 金库/顾问机构，非极早期打新）, @reservoir_xyz（已上线金库产品，TVL 千万级，非极早期）, @hypecasinocc（$HYPEC 已发币上线，属已上线项目）, @speeddialtv（科技新闻播客/媒体号（@atlasberry008主持、De'Longhi赞助），非加密项目官号，无发行或参与入口。）, @celinehaverstad（SoftSyncAI联合创始人个人号，推广Web2 AI CRM SaaS，非加密打新项目。）, @spinor_（个人KOL评论号，点评Hyperliquid/Elysium/MontraXYZ，非项目官号，无具体部署或mint入口。）
- 404/失效 (2): @marygooneratne, @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3189)：ufNext=1531, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
