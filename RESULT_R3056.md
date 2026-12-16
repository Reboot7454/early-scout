# RESULT R3056

- 时间：2026-12-16 19:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 149.737 -> 149.579 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 19, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1115 -> 1165 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=3 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2863228)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @tollylabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号极早期，在 Bitcoin RGB 上做原生代币发射台，产品已上 signet 可参与测试，符合两条新收录门槛。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上可编程代币发射台官号，fwing 14/23 推极早期，连续发视频预告且仍在测试网可参与，按极早期官号预告必收。）, @MetaDAOProject（平台成熟且已发币，不建新卡；但当前 Folio curated raise 仍开放至 12/18，列观察跟踪参与窗口。）
- reject (24): @SaxAi_io（2024 年既有手机挖矿平台，SXX 已在应用内产出，主推入金返佣与邀请奖励，属老项目且非打新标的。）, @idea6688（个人 BTC/Ordinals 观察者号，只发观点与安全提醒，无自身项目发行或可参与机会。）, @lilykuma_S2_（韩国 KOL、SynFutures 增长负责人个人号，内容为活动推广与行情科普，非项目官号。）, @linsajiao（天使投资人个人号，多为生活与行业闲谈，无项目官号或参与入口。）, @crypto_ninjas（加密新闻媒体站官号，只做新闻解读与链接导流，按规则媒体号不收。）, @GCMEco（2024 年项目，L1 主网已上线且已完成首轮 GCM 分发（流通约 1493 万），非极早期，另强制 KYC。）, @miningchamp（PoW 矿池聚合与数据统计工具（基础设施），自身无代币发行或打新参与机会。）, @Dog_Planet_ERC（2021年建立的老项目，已发 NFT/代币并在 Base 运营挖矿游戏，非极早期新盘。）, @nomorelabs（成熟链上艺术集体，收藏与社区活动为主，新系列延至明年，非极早期打新。）, @miex_one（已在运营的全能钱包/交易 App，产品成熟，非极早期代币发行。）, @repponet（已发币并有回购销毁与上线产品，非极早期仍可参与的新盘。）, @perptools（DEXTools 官方永续 DEX，已上线 LayerZero ATLAS，成熟产品非新盘。）, @LayerZero_Labs（LayerZero 公司官号，ZRO 早已发币，仅发国库增持声明，非极早期打新。）, @caleb_banister（LayerZero 联合创始人个人号，个人言论为主，非项目官号。）, @arilitan（LayerZero 前 COO 个人号，生活向内容为主，非项目发行。）, @amiasmg（QED 投资合伙人个人号，投资人个人内容，非打新项目。）, @QEDInvestors（传统金融风投机构官号，内容为行业研究，非加密打新项目。）, @Bakxys（LayerZero CBO 个人号，仅谈 ATLAS 与公司合作，非新项目官号也无任何参与入口。）, @blakecduncan（Alchemy 工程师个人号，内容为 Glamsterdam/Hoodi 与后量子签名技术讨论，非项目发行。）, @LoopScale（已上线的 Solana 订单簿借贷协议，3.6 万粉、产品成熟并经历 11 月攻击，非极早期打新。）, @HalseyHuth（PayBox/MoonPay 建设者个人号，内容为 Solana 生态与 AI 标准讨论，无项目发布或参与入口。）, @PayBox（AI Agent 钱包产品已在 iOS/Android/Desktop/Web 上架运营两年，未见 Mint、代币发行或早期参与入口。）, @omniriskio（AI 链上风控资讯号，正文都是通用行情格言，无官网、无产品入口和任何打新动作，最新动态停留在 6 月。）, @RGB_Bitcoin（RGB 协议官方资讯枢纽（教程、社区会、小组讨论），属基础设施与科普，并非新项目发行或可参与打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3057)：ufNext=1165, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
