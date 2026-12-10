# RESULT R2780

- 时间：2026-12-11 00:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 17.97 -> 17.826 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 9, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2900 -> 2950 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=34 | keywordSentToDs=24 | nonKwSentToDs=8 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=452, bytes=3510181)

## 新收录 (2 张)

- buisb-ai｜BUISB｜@buisb_ai｜台子/Meme｜focus:false｜links.x=https://x.com/buisb_ai｜官号明示 CAS20 标准上线首日即发射合规代币并将公布官方合约，极早期且仍可参与
- fateondotfun｜Fateon｜@Fateondotfun｜台子/Meme｜focus:false｜links.x=https://x.com/Fateondotfun｜RISE 链上新出现的打新台子官方账号，2026-12-08 才创建、tw仅51，官方账号自己宣布 Perps 数小时内开放，处于极早期且仍可参与，符合新收录的两项要求。

## 观察 / 拒绝

- watch (2): @geeduppppp（疑似 Hood Vandalz 关联号，仅发「Reveal incoming」与日期 20.12.26，无 mint/白名单入口且已上二级，暂列观察）, @OrdDropz（Ordinals 打新/拍卖台子已运营，官号本轮只推第三方 BTC LAND 拍卖，无自家新铸窗口。）
- reject (28): @hhhuuunnn333yyy（个人号（Livepeer 的 Agent 建设者、AI 视频创作者），无任何项目打新或白名单预告）, @jonaasw1（个人创始人号，内容是 demo day 与商务合作，没有代币发行或参与入口）, @covacut（OpenAI 创作者个人号，讲硬件 tinkering 与活动，无项目发行）, @TollyLabs（$TOLLY 早已发币并持续回购销毁，定位为 Arc 上 agent 交易终端与基建，不属于极早期打新）, @ditto_anc（个人求职号，发布自我介绍与岗位需求，与项目发行无关）, @azsantosk（个人号，讨论 futarchy 与 AI 对齐，无新项目发行或参与入口）, @wearejpegfrens（JPEG Frens 合集早已上线并上 OpenSea 二级，完成多轮 Grail 燃烧拍卖，非极早期）, @instinct_xyz（Instinct 永续合约交易产品已上线运行（YC 投资），属已发布交易台，不是极早期打新）, @Sizemet（空账号，0 推文、0 关注、无简介，没有任何项目信息或官宣，不满足新收录条件。）, @caleb_banister（LayerZero 联合创始人个人号，并非新项目官号；ZRO 早已上线流通，不符合极早期、仍可参与这两条收录要求。）, @HollowedNFT（2,222 枚已官方售罄并进入 OpenSea 二级交易，属已发行完成项目，非仍可参与的极早期。）, @arilitan（个人账号，以转推为主，仅一条泛泛的投资感慨，非项目官号，也无任何打新或预售线索。）, @Quotrons404（ERC-404 系列已在 Ink 上线，OpenSea 持续有成交记录，属已发行上线项目，非极早期仍可参与。）, @Nodemonkes（2023 年发行的 Ordinals 万枚老项目，早已完成发行，属老项目，不符合极早期收录条件。）, @amiasmg（QED Investors 合伙人的个人账号，属投资人个人号，非项目官号，全无打新或预售线索。）, @QEDInvestors（风投机构官号，内容为行业报告与市场观察，本身不是可参与发行的项目，也无 mint 或预售预告。）, @Bakxys（LayerZero CBO 个人账号，ATLAS 已官宣上线，项目早已发行 ZRO，不符合极早期、仍可参与这两条收录要求。）, @LayerZero_Labs（LayerZero 官方号，但 ZRO 早已发行流通，ATLAS 也已上线，属成熟项目，不是极早期仍可参与的新标的。）, @blakecduncan（Alchemy 基础设施工程师个人号，只聊密码学与政策，不发任何新项目预告。）, @LoopScale（Solana 上已上线运营的订单簿借贷协议，非极早期，无新发行窗口。）, @HalseyHuth（MoonPay/PayBox 团队成员个人号，非项目官号且无发行预告。）, @PayBox（AI Agent 钱包已上线多端运营，属成熟产品/基础设施，无早期发行。）, @ryanzarick（LayerZero 联创个人号，项目已成熟上线，无早期可参与发行。）, @SteakhouseFi（机构级稳定币资管/金库服务商，已成熟运营，无早期打新内容。）, @reservoir_xyz（收益金库产品 8 月已上线并持续运营，非极早期发行。）, @UraniumEnergy（NYSE 上市铀矿公司，属股票与传统矿业，绝非加密打新。）, @Duskfallheroes（Solana 像素游戏，$RISE 已在 pump.fun 发币上线，按规则游戏与已发币项目不收。）, @JunFengHuang5（个人号，主要是回帖和转发 Ordinals NFT 截图、发表行情感慨，没有自建项目或官方账号的预告，不符合官方账号首发的收录要求。）
- 404/失效 (2): @marygooneratne, @SizemetApp
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2781)：ufNext=2950, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
