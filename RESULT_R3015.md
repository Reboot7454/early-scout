# RESULT R3015

- 时间：2026-12-15 22:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 14.321 -> 14.125 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2182 -> 2232 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=52 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=397, bytes=2836645)

## 新收录 (1 张)

- moonlandershq｜Moonlanders｜@moonlandershq｜打新｜focus:false｜links.x=https://x.com/moonlandershq｜官方推特极早期（1 推、23 粉），并且发布带图预告：免费领地、只需连接钱包即可参与，仍处于可参与阶段。

## 观察 / 拒绝

- watch (7): @Grid_Compute（官方已有独立网站，且处于极早期，但官号发帖数为 0，没有可参与入口；项目偏向 DePIN 基础设施，暂只观察。）, @salamorXBT（官号 0 条推文、没有简介也没有官网，只能根据来自 Discord #alpha-1 的捕获记录判断，信息严重不足，暂时观察。）, @QBITradar（简介给出 10,000 件量子生物藏品的定位，但官号 0 推、没有官网，也没有任何可参与说明，暂时观察。）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（12-06 建号）且已公布 Genesis 免费 mint 时间与 WL，Robinhood Chain 首个后量子 NFT 市场，仍可参与。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期可编程发射台，官号 12-15 发布上线预告视频，处于 Chikyū 测试网仍可参与（going online soon）。）, @outrun_market（官号有 6 条动态，但只有转推、没有原创，也没有自身预告，因此暂不建卡。）, @btc_quantum（官号自己公布了测试网升级与主网2027 Q1路线图，但全程无代币发行、mint、白名单或任何公开参与路径，且母公司为纳斯达克上市BTQ，暂列观察。）
- reject (25): @0xZerah（这是 meme 交易 KOL 的个人账号，靠付费拉群，只发布二级市场 call，不是项目官方账号。）, @doohambba（这是韩国 IP 角色插画与周边店的账号，官方已声明没有发行 NFT 或代币，不属于打新项目。）, @PeterRizun（这是比特币研究者 Peter Rizun 的个人账号，内容关于 FPGA 签名硬件与技术讨论，属于已成熟的老个人账号。）, @Mal0www（这是用 pump.fun 做交易 call 的个人 KOL 账号，粉丝仅 7 人，内容全是二级市场喊单。）, @ohansay（这是个人账号，简介只有 C5Ring 相关内容，推特内容以转推为主，没有项目发行内容。）, @wolfxzen（这是个人账号，以 AI 和 Skynet 观点发帖为主，既不是项目官号，也没有发行或参与入口。）, @EkuboProtocol（2023 年成立的 Starknet 成熟 AMM，协议已全面上线运行多时，并非极早期打新项目。）, @crypto_ninjas（加密货币新闻研究频道，非项目官号也无打新活动（CAS20 仅媒体解读）。）, @Use_Strike（合成期权/永续类产品已上线（12-12 发布），属 Elysium 衍生品硬排除范围，非打新。）, @vesuxyz（2024 年成立的 Starknet 借贷协议，已上线且经历多轮事件更新，非早期。）, @plether_fi（美元指数永续合约产品已于主网正式上线并开启手续费分成，非极早期项目。）, @flarememecoins（Flare 生态 meme 币链上数据/信息追踪号，非项目方，无打新或发射活动。）, @trovesfi（2024 年成立的 Starknet BTCFi 收益策略协议，已上线且 10 月遭遇攻击事件，非早期。）, @eadxofficial（2023 年成立的 CeFi 交易所，EXT 公平发射临近结束，属老平台非极早期打新。）, @paprwarriors（项目是纸艺世界 NFT 奇幻 MMORPG，属于游戏类；按现行规则游戏不收录。）, @Keepcaseapp（这是蓝光、4K 实体碟片收藏 iPhone App，与加密无关，也不是打新项目。）, @baltexio（隐私跨链兑换产品已上线并持续运营，有 1.4 万条推文，并非极早期。）, @CryptoWax_NxS（每日行情速报 + 周边 NFT 商店型内容号，已在售卖商品，非极早期打新。）, @PinkBrains_io（这是 DeFi 研究、内容工作室，由 DefiIgnas 等创办，属于媒体号，不收录。）, @glaze_corp（基金发射台已于 11 月正式上线并接入 fomo，属于成熟平台，并非极早期。）, @perptools（DEXTools 官方永续合约 DEX，用户 5.5 万，已成熟运营，非早期。）, @GIWA_by_Upbit（Upbit 自有公链基础设施，目前只有测试网、主网未上线，无代币或打新动作。）, @Re7Labs（这是成熟 DeFi 金库策展团队，长期为 Morpho、Derive 等提供策略，非早期项目。）, @bittensor（Bittensor 已上线多年的成熟项目，代币早已流通，官号20条全为转推、无原创也无任何早期参与入口。）, @TheZooBC（2019年注册的老项目，主网多次延期至2027-02，粉丝仅170、热度极低，Genesis 分阶段高折扣预售属于高风险老盘。）
- 404/失效 (2): @1, @TheBruhers
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3016)：ufNext=2232, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
