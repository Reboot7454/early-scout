# RESULT R3667

- 时间：2026-12-29 17:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.073 -> 110.058 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 495 -> 545 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3051998)

## 新收录 (1 张)

- julnweber｜DarkHorse / RGBHorse｜@julnweber｜打新｜focus:false｜links.x=https://x.com/julnweber｜本人即 DarkHorse/@RGBHorse 主导者，12-28 比特币主网 RGB 发射台刚上线，首轮 42M 票刚跑完，后续发射仍可参与。

## 观察 / 拒绝

- watch (3): @HumanBehindArt（官号零推文，仅有官网与简介，无任何预告或可参与信息。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上的编程式代币发射台，测试网已开放可创建和交易代币，极早期仍可参与。）, @johnlilic（个人创始人账号而非项目官号，但连续为刚上线一周的 PoW 隐私链 @hegemonprotocol 背书，可作信号跟踪。）
- reject (30): @666xgems（KOL/交易员账号，内容为代币推荐与发射台点评，非项目官号。）, @nearballfun（$NEARBALL 已发币上线并公布CA，非极早期未开盘项目。）, @NoTomorrowLeft（独立游戏项目，游戏类不收。）, @PlayBroodxyz（AI 世界模拟游戏，游戏类不收。）, @mimcoinbtc（2021年老项目，$MIM 已发币上线，非极早期。）, @iDosGamesEngine（2022年老项目，游戏引擎/平台，游戏类不收。）, @nikoIaisinclair（个人艺术家/开发者账号，非项目官号。）, @castellafun（CAS20 发射台但代币 CASTELLA 已上线交易并质押，非未开盘极早期。）, @run_terreva（$TERREVA 已公布合约并上线交易，非极早期未开盘。）, @HODLonAnubis（已发币上线且市值达2000万美元，属成熟Meme币，非极早期新项目。）, @RGB_Pioneers（RGB生态资讯聚合号，汇总第三方项目动态，非项目官方推特且无自身打新可参与。）, @OnChainGm（已运营的Web3每日签到/跨链工具平台，非极早期且属基础设施。）, @Oringold_（个人中文KOL账号，仅提供MEME叙事与角度，非项目官方推特。）, @AstraCoreGlobal（已上线多链钱包/DeFi基础设施，非极早期打新项目。）, @Anubis_Labs（AnubisChain生态孵化器与资本机构，非极早期可参与打新项目。）, @bittensor（Bittensor为成熟AI网络大项目，非极早期打新；该账号以转推为主。）, @Rocket_Swap_（已上线多年的DEX，属DeFi基础设施，非极早期打新项目。）, @AuraLayer（AI收件箱工具且$AURA已通过Montra在Elysium上发币上线，非极早期可参与打新。）, @briann1312（个人开发者号持续喊单已上 pump.fun 并在付费 DEX 的币，属已发币上线项目。）, @spinor_（个人 KOL 号，讨论的 $cashcat / Montra 均已完成上线与做市，非新项目官号。）, @EMPEROR158519（TapeOut 社区个人成员/KOL，仅发社区视频与提案，非项目官号。）, @moovexyz（已成熟上线的支付/钱包 App，无代币发售或极早期参与入口。）, @PoolzPad（老牌发射台，$POOLZ 已上线 Robinhood Chain，非极早期新项目。）, @MCGlive（访谈/节目类媒体号，聚焦他人项目，非项目官号亦非极早期发行方。）, @xing8047（个人号零原创、全转推，仅喊 TapeOut 信仰，非项目官方或发行方。）, @maksimmoon（个人 Doge 玩家号，作品 DOGE MOON 为已在 DogeOS 测试网运行的游戏，游戏与个人号均不收。）, @LayerZWallet（该钱包是已上线运营的自托管 Bitcoin 钱包（v1.6.1），只是集成 Utexo USDT，且官号表示无上线日期；没有新币、预售或早期可参与环节，属于基础设施老项目。）, @0x_in4nn（该账号是围绕 @TapeOutWorld、$BEM 做人物叙事和图文的个人或社区内容号，既不是项目官方号，也不处于极早期，且没有可参与的新开盘。）, @liminalmoney（该账号是 Hyperliquid 生态的收益层项目，limUSD 已稳定运行，并与 Morpho 借贷市场接入，已有 500 万美元存款和 APY 数据；属于成熟运行中的 DeFi 产品，没有新开盘，不属于 Elysium 的 testnet 部署。）, @asxn_r（该账号是 Hyperliquid 生态的研究与验证者机构号，发布 2026 Wrapped、协议收入等数据研报，属于媒体研究性质，不构成可参与的打新标的。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3668)：ufNext=545, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
