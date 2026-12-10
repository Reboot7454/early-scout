# RESULT R2795

- 时间：2026-12-11 07:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 16.191 -> 16.043 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 533 -> 583 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=410, bytes=3305817)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @hapecorp（零推文但已有独立官网与 Discord 且被 alpha-1 捕获，尚无官号预告内容可建卡）, @studwud（创始人人号官宣链游 The Crypt，无 mint/代币信息，且游戏类默认不收）, @netnetcap（Net Forge 已于 Robinhood Chain 上线，$NET 也已发币，不再是可参与的极早期打新窗口，只能继续观察后续。）
- reject (31): @jessicawu（企业 AI 自动化创始人个人号，非加密打新，无 mint 或代币线索）, @Tomooze_（全为转推、无原创内容与项目信息，无法判定为打新官号）, @longwoodlabs（2022 年起的老牌 GameFi 工作室，已发多个项目，不符合极早期门槛）, @YabThem（个人 KOL 号、接广告推广，非项目官号）, @wyattlonergan（VanEck Ventures 投资人个人号，投研观点为主）, @alexmatthews95（BH Digital 投资合伙人个人号，仅为被投项目站台）, @llamaintern（Yield Basis 项目成员个人号，项目已上线运行，非极早期）, @coingecko_api（CoinGecko 产品官号，做黑客松与数据推广，属基础设施大厂）, @wearejpegfrens（NFT系列已上线并在OpenSea交易、正做Grail销毁拍卖，属已发售老项目，非极早期新盘。）, @TheMazeOS（DogeOS上的迷宫竞速游戏，属游戏类不收；代币尚未上线，无打新参与入口。）, @FireblocksHQ（成熟托管基础设施公司(2019年起,4万粉)，非极早期项目，基础设施不收。）, @HollowedNFT（已官宣售罄并在OpenSea二级交易，属已上线藏品，错过极早期。）, @AFSAFETY（美国空军安全中心的官方账号，与加密/打新完全无关。）, @Quotrons404（ERC-404藏品已上线并大量二级成交、在跑流动性活动，属已发售项目，非极早期。）, @flarememecoins（Flare上的meme币信息核查/数据工具号，非发射台或代币首发，无打新参与入口。）, @NoosProtocol（NOOS主网与代币已上线并持续排放/销毁，属已发币成熟项目，非极早期。）, @EtchytheAlpaca（Etchy发射台吉祥物，代币已在Etchy/Runes上线并推广持币，属已发币项目。）, @medialane_io（Starknet上的NFT市场/创作者发行台已上线运营一年，属成熟台子，非极早期新盘。）, @baltexio（2025年老项目、产品已上线运营的隐私跨链Swap基础设施，非极早期打新。）, @xmaquina（2024年老DAO、已有代币与产品，RCM Protocol属面向合格投资者的证券型产品，非加密打新。）, @artificiallyinu（$AI已发币上线，Robinhood Chain上的meme币，非未开盘极早期项目。）, @RamsesExchange（2022年老DEX已发币，Elysium上属成熟部署，非极早期可参与项目。）, @perpsiumspace（$PERPSIUM已live发币，属perp类且非testnet新部署，按Elysium硬排除。）, @Etchy（香港视频娱乐企业家个人号，与Etchy launchpad无关，个人号不收。）, @SKY_UPz（游戏内容创作者个人号，非项目官号。）, @stabledash（稳定币主题播客/媒体节目号，非项目官号且无打新。）, @DX_VAI_（KOL个人号，为TapeOut做叙事推广，非项目官号。）, @perptools（DEXTools旗下成熟perp DEX，已上线运营多年，非极早期。）, @EMPEROR158519（KOL 推广号，只转发宣传 @TapeOutWorld、$BEM，不是项目方官号，也没有新打新入口。）, @blmario669（中文加密 KOL 和资讯解读号，只讨论 Four/Flap、401(k)、抗量子等话题，不是项目官号，也没有打新入口。）, @cryptolution101（Ordinals 和 Runes 的喊单媒体号与 YouTuber，只发布行情观点，不是项目官号，也没有打新窗口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2796)：ufNext=583, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
