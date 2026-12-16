# RESULT R3050

- 时间：2026-12-16 16:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 150.881 -> 150.721 | spendUsdEst≈0.1380
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 815 -> 865 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2861982)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @metastreamsio（极早期链上金融官号（有官网、1874关注），但零推文无任何预告/参与入口，需观察首个公告。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期可编程代币发射台，官号仅23推连发多条预告视频，仍在测试网可参与）, @outrun_market（官号仅有6条转推、零原创发言，无任何官方预告或参与方式，暂列观察）, @nomorelabs（官号明确把 Comrades of the Hood 推迟到明年，当前无可参与入口，暂列观察）
- reject (30): @1stprompt（个人AI开发者账号，推文仅讨论开源模型/越狱/GPU，非项目官号也无任何打新或发行信息。）, @thisisan_dy（个人号，仅通过返佣邀请链接参与第三方 Notties 免费mint，非项目官方推特。）, @getmintmoney（支付类初创官号，仅发年底对账/支付内容，无代币、mint、白名单或等待名单等可参与打新入口。）, @smolemaru（已成名的Web3艺术家，已有$zaibatsu/$TACHI代币，提及@inkonchain仅随性想法无正式预告或发行。）, @riverbci（无声语音/神经接口硬件公司，非加密打新，官号原创为0仅转发。）, @mostrobotic（YC S26机器人公司，仅一条直播预告，非加密打新项目。）, @sososazesh（VC投资人个人号，宣布发起15M早期基金Substance，非项目官号无打新入口。）, @TobyLevy1014（Alumni Ventures投资人个人号，仅创投观点与投资推文，非打新项目官号。）, @taoroalin（AI安全/政策评论个人号，非加密打新项目，无任何发行或参与入口。）, @perptools（已上线并接入 LayerZero ATLAS 的成熟永续 DEX，非极早期，也不是新卡候选）, @plether_fi（Arbitrum 主网已上线、费用分润已开启并完成多轮审计的永续 DEX，非极早期）, @crypto_ninjas（加密新闻研究媒体号，纯资讯解读，非项目官号）, @LayerZero_Labs（LayerZero 官方团队号，ZRO 已发行多年，属基础设施老项目）, @EvoLinkAi（AI 模型 API 聚合平台，属基础设施，无代币发行或打新动作）, @hellotradeapp（已上线的链上券商 App，waitlist 为产品内测名额，非代币打新）, @caleb_banister（LayerZero 联创个人号，非项目官方账号）, @Dog_Planet_ERC（2021 年起运营的老 NFT/链游项目，DPC/DPS 挖矿与 mint 长期开放，非极早期）, @arilitan（LayerZero 前 COO 的个人号，官号原创仅 2 条且无任何项目预告或发行入口，属个人号不收）, @amiasmg（QED 合伙人个人号，内容为 fintech 观点与播客，无任何发行或参与入口）, @QEDInvestors（风险投资机构官号，内容为行业报告与 fintech 观点，无打新或参与入口）, @Bakxys（LayerZero CBO 个人号，仅转发与感慨，无项目发行或参与入口）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊/后量子技术讨论，无发行入口）, @LoopScale（已上线并运行一年多的 Solana 借贷协议，近期为安全事故运维帖，非极早期发行）, @HalseyHuth（PayBox/Moonpay 成员个人号，内容为求职与合作闲聊，非项目官号且无参与入口）, @PayBox（已上线 iOS/Android/Web 的成熟钱包产品官号，仅有文章与情绪帖，无早期发行或参与入口）, @omniriskio（已上线运行的加密风险数据产品，时间线仅有格言式内容营销，无发行或参与入口）, @JackieWupimc（个人玄学/信仰类账号，无官网、无合约、无任何可核实的项目定位或 mint/上线预告，「十年后送108枚」只是口头承诺，不符合极早期官号预告收录条件。）, @ryanzarick（LayerZero Labs 联创兼 CTO 个人号，ATLAS/Zero 已官宣上线，非极早期可参与项目；个人账号且已上线，按规则不收。）, @OrdDropz（已运营的 Ordinals 发射台/市场（官网在跑、万级推文），非新开项目也无官号 mint/预售预告，主要是转推第三方拍卖，不符合极早期收录。）, @bittensor（Bittensor 是早已上主线的成熟项目（TAO 已流通），该号仅转推、无自发布预告，既非极早期也无新 mint/可参与入口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3051)：ufNext=865, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
