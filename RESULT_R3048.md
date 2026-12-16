# RESULT R3048

- 时间：2026-12-16 15:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 151.257 -> 151.1 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 715 -> 765 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2862944)

## 新收录 (2 张)

- letstrace｜Trace｜@letstrace｜打新｜focus:false｜links.x=https://x.com/letstrace｜官号极早期，Trace Beta 已上 iOS TestFlight 仍可参与，并预告 100 粉释出 V2 内容。
- wrongway-walker｜WrongWayWalker｜@wrongway_walker｜Elysium 生态｜focus:false｜links.x=https://x.com/wrongway_walker｜极早期官号（tw=2、fwing=0），官号发视频预告 $WWW coming soon on Elysium 且明确尚无合约，符合收录。

## 观察 / 拒绝

- watch (4): @riverbci（官方脑机接口公司号但 0 原创仅转推，无发行或参与信号，暂列观察。）, @mostrobotic（YC S26 机器人公司官号，仅线下晚宴直播预告，无代币或参与入口，列观察。）, @outrun_market（官号无任何原创推文（仅转推），无官号预告，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号视频预告并处于测试网可参与阶段，符合发射台收录。）
- reject (28): @sigdonator（个人预测市场交易员/KOL，无独立项目发行或可参与预告。）, @1stprompt（AI 开发者个人号，内容为模型与政策吐槽，无项目发行线索。）, @thisisan_dy（个人账号，仅转发他人 Notties 免费 mint 推荐，非项目官号。）, @getmintmoney（支付公司官号，仅常规支付内容营销，无代币或早期参与入口。）, @smolemaru（个人艺术家/KOL，已有 $zaibatsu 老项目，仅闲聊提及 ink，无新发行。）, @sososazesh（个人 VC 基金创始人账号，发布新基金成立新闻，非打新项目。）, @TobyLevy1014（Alumni Ventures 投资人个人号，内容为行业观点，无项目发行线索。）, @plether_fi（主网已上线、费用分成已开启，属已发币上线项目，非极早期打新。）, @yappdotrun（已发币（$YAPP CA 已公布）并锁定供应，属已上线项目。）, @perptools（已上线并接入 LayerZero ATLAS 的成熟永续DEX，非极早期。）, @crypto_ninjas（新闻科普类媒体号，非项目官号，按规则不收。）, @LayerZero_Labs（LayerZero 官方机构号，非极早期打新项目。）, @EvoLinkAi（AI 模型 API 平台，非加密打新项目，属基础设施类不收。）, @hellotradeapp（已上线交易应用（private alpha 已实盘交易），非极早期打新。）, @caleb_banister（LayerZero 联合创始人个人号，时间线无任何新项目打新或官号预告，属个人号不收。）, @Dog_Planet_ERC（2021 年成立的老项目，DPC/DPS 代币已在 Base 流通，现推 NFT mint pass，属老项目运营而非极早期可参与打新。）, @arilitan（LayerZero 前高管个人号，仅生活与投资感悟推文，无项目官号预告。）, @nomorelabs（2023 年成立的 Ordinals 艺术集体，已有多期藏品销售，本轮仅公告将新发售推迟至明年，属老项目延期而非极早期可参与。）, @amiasmg（QED Investors 合伙人个人号，内容为 fintech 观点与播客，无早期项目预告。）, @QEDInvestors（全球 fintech 风投机构官号，内容为行业报告与播客，非打新项目。）, @Bakxys（LayerZero 首席商务官个人号，内容为 ATLAS 上线庆祝与行业观点，非独立可打新项目。）, @blakecduncan（Alchemy 工程师个人号，讨论钱包签名与以太坊升级等技术话题，无项目预告。）, @LoopScale（Solana 链上借贷协议已上线运营多年，本轮仅发布黑客攻击与金库暂停公告，属成熟项目非极早期打新。）, @HalseyHuth（MoonPay/PayBox 团队成员个人号，仅个人观点与他方项目（Gulfstream）讨论，非项目官号且无自身打新预告。）, @PayBox（PayBox已是成熟AI钱包/支付产品，近期仅有文章与互动内容，无新mint、预售或极早期参与信号。）, @flarememecoins（第三方Flare meme币数据/科普账号，非项目官号，无自身mint或发射台预告。）, @omniriskio（AI加密风险情报/分析账号，时间线为市场风险语录，无代币发行、mint或极早期参与入口。）, @Kinetiq_xyz（Kinetiq为成熟项目且Elysium已上线，官号近期是投资者电话会与视频，非极早期可参与标的。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3049)：ufNext=765, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
