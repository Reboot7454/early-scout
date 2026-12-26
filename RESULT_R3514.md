# RESULT R3514

- 时间：2026-12-26 11:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.154 -> 114.152 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2196 -> 2246 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2994569)

## 新收录 (1 张)

- use-tapp｜TAPP｜@use_tapp｜台子/Meme｜focus:false｜links.x=https://x.com/use_tapp｜TAPP 官方账号 12-25 新建（1 天 96 推），$TAPP 刚上线并启动自动回购销毁，产品迭代中且面向主播开放合作，属极早期且仍可参与

## 观察 / 拒绝

- watch (1): @kerlve（第三方 KOL 披露 itia genesis 12/29 13:00 UTC 在 OpenSea 铸造详情并放 mint 链接，需等项目官方账号说话再判断）
- reject (32): @Mahoragapolymat（个人开发者、KOL 号，只发哲学感慨、推广 OpenSea 邀请码，没有自有项目发行，也没有打新窗口）, @wslhca（个人刷白单、撸空投的账号，只是批量参与第三方免费 mint 或等待名单，并非任何项目的官方账号）, @astra_hood（Robinhood Chain 上的 PFP 合集已于 7 月 mint 上线，现在只做抽奖，不属于极早期，也不能新参与）, @offixialOlawale（个人 NFT 玩家号（3.9 万条推多为互动晒图），只是参与他人项目，没有自有发行）, @dilgsy（只聊 BAYC、Chimpers 等蓝筹 NFT 的个人收藏号，没有自有项目或打新预告）, @skizdidlyidler（个人账号（Gecoveau founder），主体是政治闲聊，孤立「Coming soon!」无上下文无实体）, @bercankilic（是 AI 数据公司 micro-agi 创始人账号，收购第一人称视频数据（仅邮箱），非加密打新或发行项目）, @Dev_Astral_（个人研究账号为 four.meme 上已发行的 #4ZKORE 辩护并喊单，非项目官方账号，代币已上线）, @MEMEMILLIO（$MEMIL 已上线 Solana 并持续喊单，属已发币老项目，非极早期可参与。）, @amiasmg（QED 投资人个人号，讨论 fintech/AI，非项目官号也无打新动作。）, @TheCryptoPills（CryptoPills NFT 为 2021 年老项目，已上线 OpenSea，非极早期。）, @deadpouule（Hookit 发射台已上线运营并已发币，属老项目/基础设施，非极早期。）, @QEDInvestors（QED 风投机构官号，内容为 fintech 报告，非打新项目。）, @Zibitechfun（Solana 后量子安全基础设施，属基础设施类，按规则不收。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号，无打新动作。）, @Rafacampos271（$DOG 社区粉丝号，已发币老项目，非极早期。）, @LayerZero_Labs（LayerZero Labs 官方号，已发币 ZRO，属老项目/基础设施。）, @blakecduncan（Alchemy 工程师个人号，讨论 infra/AI，非项目官号无打新动作。）, @LoopScale（Solana 上已上线运营的订单簿借贷协议，非极早期、无新代币或 mint 预告，属既有 DeFi 基础设施。）, @HalseyHuth（个人账号（Moonpay AI / PayBox 建设者），属建设者/KOL 个人号，无独立新项目打新。）, @PayBox（面向 AI Agent 的成熟钱包产品，已上架 iOS/Android/桌面/网页，非极早期，也无新代币发行或 mint 预告。）, @kleffew94（个人账号（x402 合著者、前 Coinbase），内容为行业观点与转推，无新项目发行动作。）, @caleb_banister（LayerZero 联创的个人账号，非独立新项目官号，无打新或 mint 预告。）, @arilitan（前 LayerZero COO 个人账号，推文极少且无新项目发行信息。）, @AnubisLayer1（EVM 兼容 L1，主网已于 4 月上线，覆盖 2M 账户、280M 交易并接入 LayerZero/Stargate，属已上线老项目，无新 mint 或早期参与窗口。）, @omniriskio（AI 加密风险情报分析产品，最新推文停留在 6 月，无代币发行、mint 或早期参与线索。）, @MichaKlein1（数字艺术家个人账号，CryptoPills 为既有 NFT 项目，仅面向老持有者活动，无新 mint 或早期名额。）, @Jova_Beta（$DOG 已上线 meme 的社区宣传号，内容为持币喊单与音乐视频宣传，非早期新发行。）, @ThaCryptoSaiyan（该账号是加密说唱歌手或 $DOG 社区内容创作者的个人账号，发布音乐视频和纪录片预告，不是项目官方账号，没有 mint 或预售，也不是可参与的打新项目。）, @J72MeDia（该账号是足球集锦剪辑媒体账号，内容全是球赛与球员视频，与加密货币、链上项目完全无关。）, @ryanzarick（该账号是 LayerZero Labs 联合创始人兼 CTO 的个人账号，讨论 ATLAS/Zero 与后量子升级；这些是已发币上线老项目的技术动态，且属于个人号，按规则不收录。）, @SteakhouseFi（该账号是 Steakhouse Financial 的官方账号，专注机构级金库和借贷信贷基础设施，是 2022 年成立的成熟 DeFi 项目；当前信息属于产品上线与集成更新，不属于极早期打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3515)：ufNext=2246, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
