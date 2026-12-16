# RESULT R3038

- 时间：2026-12-16 10:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 153.105 -> 152.947 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 215 -> 265 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2858788)

## 新收录 (2 张)

- orbeconomy｜Orb (∅)｜@orbeconomy｜打新｜focus:false｜links.x=https://x.com/orbeconomy｜新货币体系∅官号（创建仅数日、fwing=0、有独立官网 orbeconomy.com），连续发布视频/图解与发行储备代码，属极早期官号预热。
- port369pls｜PORT369｜@PORT369PLS｜台子/Meme｜focus:false｜links.x=https://x.com/PORT369PLS｜官号明确「Launchpad — coming soon」，8粉/10 fwing 极早期，Telegram bot 已可用且发射台仍可参与，按新门槛不得因无钟点不收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号仅30粉/23推、2026-11新建的 DogeOS 可编程发射台，处 Chikyū 测试网且官号多次发预告视频，属极早期仍可参与，按新门槛收录）
- reject (31): @pwuille（比特币核心开发者个人号，无项目官号预告或可参与打新动作。）, @yizzle_ev（预测市场体育交易员个人号，内容是招聘交易员与日常闲聊，非项目官号打新。）, @sigdonator（预测市场交易员个人号，仅活动/播客闲聊，无项目官号预告。）, @1stprompt（AI 开发者个人号，讨论开源模型越狱/监管话题，非加密打新项目官号。）, @thisisan_dy（极低关注个人号，主体为转推，仅替他人转发 Notties 免费 mint 推荐链接，自身非项目官号。）, @getmintmoney（Mint 支付公司官号，仅发营销内容，未见代币/mint/白名单等打新动作，属基础设施公司。）, @smolemaru（艺术家个人号，已有 $zaibatsu/$TACHI 等成熟代币资产，仅含糊称想做新东西，无官号级打新预告。）, @0xTangle（Hyperliquid 生态 KOL/BD 个人号，内容为推广与日常，非项目官号打新。）, @dumbnamenumbers（0xFacet 联创个人号，聚焦 EIP-8182 协议隐私，属基础设施/老项目讨论，无代币或 mint 参与入口。）, @perptools（DEXTools 官方永续合约 DEX，已上线 LayerZero ATLAS 多时，属已运营成熟产品，非极早期打新）, @realfi_co（RealFi 稳定币 USDrf/sUSDrf 已上线并跑质押 APY，2024 年建号，属已上线老项目）, @crypto_ninjas（加密新闻/研究媒体站，只做新闻解读，无项目发行或极早期预告）, @LayerZero_Labs（LayerZero 官方机构号，项目与 ZRO 早已上线，推文仅披露增持 ZRO）, @caleb_banister（LayerZero 联合创始人个人号，日常闲聊无项目预告）, @ereborbank（美国国民特许银行机构号，资产超 80 亿，与打新无关）, @baltexio（Baltex 隐私跨链兑换已上线运营，推文是功能更新与科普，非极早期发行）, @arilitan（前 LayerZero COO 个人号，几乎全为转推，无项目预告）, @amiasmg（QED Investors 合伙人个人号，只谈 fintech/AI 观点，无项目官号身份也无任何打新动作。）, @Dog_Planet_ERC（2021 年的老项目，Base 上 DPC/DPS 已流通、NFT 与挖矿玩法长期开放，非极早期可参与窗口。）, @QEDInvestors（老牌 fintech 投资机构官号，内容为行业报告与活动宣传，无项目发行或打新。）, @nomorelabs（2023 年即成立的链上艺术团体，新系列 Comrades of the Hood 官号已宣布推迟至明年，非极早期也无当前参与窗口。）, @Bakxys（LayerZero Labs CBO 的个人号，LayerZero 与 ATLAS 均已上线成熟，非极早期打新。）, @blakecduncan（Alchemy 工程师个人号，内容为 infra/密码学技术讨论，不涉及任何项目发行。）, @LoopScale（已有规模借贷协议（3.6 万粉），11 月遭持续攻击后恢复并暂停 Hylo 金库，绝非极早期项目。）, @HalseyHuth（个人号，内容为 Gulfstream 申请反馈与 PayBox/MoonPay 宣传，非项目官号，也无 mint/预售动作。）, @PayBox（面向 AI Agent 的钱包产品已在 iOS/Android/Desktop 全端上线运营，无代币或极早期发行。）, @flarememecoins（第三方 Flare 链数据/盘点账号，只播报他人资金流与 meme 信息，自身无项目发行。）, @omniriskio（AI 加密风险情报工具号，时间线全是鲸鱼动向或流动性分析的营销贴，无任何 mint、预售、白名单或上线预告，也不满足极早期且可参与。）, @zkcodex（已上线多年的钱包追踪、积分和空投发现工具（1 万粉、674 推），本期只有 MCP、任务和 Score NFT 功能更新，不是极早期项目也没有仍可参与的预售或首发。）, @MaHaDi71Dm（个人 NFT 免费 mint 转发号和 Ave.ai 返佣推广号，内容多为第三方 raffle 播报与行情打卡，既非项目官方号，也没有自身发行或预售。）, @BuildXrp（BloxBroker 社区 mint 已售罄结束（3066 枚已上链），当前无法参与；对「下一次 NFT 发行」只顺口提及，没有正式预告、没有时间、也没有入口；而且这是开发者个人号。）
- 404/失效 (3): @giwa, @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3039)：ufNext=265, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
