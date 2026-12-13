# RESULT R2927

- 时间：2026-12-14 02:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 33.598 -> 33.447 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 899 -> 949 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=21 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2846717)

## 新收录 (3 张)

- hodlfi-fun｜HODLFI｜@hodlfi_fun｜台子/Meme｜focus:false｜links.x=https://x.com/hodlfi_fun｜官号极早期发布持币即赚发射台并今日上线，仍可参与。
- echo-dapp｜Echo｜@echo_dapp｜挖矿｜focus:false｜links.x=https://x.com/echo_dapp｜Algorand上PoE挖矿项目极早期，$ECHO激活在即仍可参与。
- frontieronchain｜Frontier Finance｜@FrontierOnchain｜Elysium 生态｜focus:false｜links.x=https://x.com/FrontierOnchain｜部署Elysium的Balancer V3分叉AMM，官号宣布$FRNT明日发行，极早期。

## 观察 / 拒绝

- watch (1): @meconemarkets（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方号处于极早期，已发「Very soon」并开放 VIP list，仍可参与，按新门槛收录。）
- reject (30): @HoodRichies（个人 NFT/KOL 号，非项目官方推特，且所推 perpsonx 已售罄，不符合极早期可参与门槛。）, @TelcoinTAO（老牌 Telcoin 协会官方号，非极早期打新，近期无 mint/预售参与入口。）, @lanceyyan（个人 AI 研究者账号，非加密项目官方，无代币/预售参与入口。）, @Temi_eo（个人摄影师/KOL 号，非项目官方推特，所推 perpsonx 已售罄且无自身打新。）, @edeyow（个人开发者/KOL 号，主要展示 Zyper 等 NFT mint，非项目官方且非极早期打新。）, @lockstep_eth（DeFi 收益策略产品已上线，无代币发行/预售，属基础设施而非极早期打新。）, @quotemarkets（交易平台已上线并服务 alpha 用户，非极早期代币发行或可参与打新。）, @nazarius_amb（个人 DeFi/期权研究者与 KOL，非项目官方推特，无打新参与入口。）, @artemisai_erc（$ATAI 已发币并长期运营，非极早期可参与项目，不符合打新门槛。）, @crypto_ninjas（研究型加密新闻媒体号，非项目官方，纯新闻科普不收。）, @ajey_eth（个人KOL账号推广自家perp交易应用Nyraa，个人号且属perp类不收。）, @drjingle（讲师个人KOL，讨论BTC与Canton研究，非项目官方且不早期。）, @NoosProtocol（AI Agent结算层已发币上线、有主网与销毁数据，基础设施类不收。）, @EkuboProtocol（Starknet上已上线的AMM基础设施，非极早期且无打新机会。）, @Frogtoshi_（BitcoinFrogs创作者个人号，项目已老且无新发射，不收。）, @perptools（已成熟运营的perp DEX，非极早期且perp类不收。）, @rgXser（个人创作者账号，仅讨论 Ordinals 钱包被盗与铭文托管观点，非项目官号也无任何发行预告）, @Zun2025（个人 DeFi 研究/安全分析号，仅转述他人 Legion 项目，自身 antidrain.dev 为工具非打新标的）, @naimulislam（个人 KOL/大使号，内容为 TapeOut 生态宣传与视频，非项目官号且无新发行）, @FiLnice8（个人号，围绕已上线运行的 $ORE 挖矿与 oredojo 工具，非极早期新发行）, @Hammadbtc（个人艺术家号，Pressmarks 免费 mint 已 10000/10000 售罄，不再可参与）, @TheMazeOS（DogeOS 上的迷宫竞速游戏，处 testnet 且按规则游戏类不建卡）, @xing8047（个人推广号，拉人充值进游戏联盟返佣，属推广盘非项目官号）, @DX_VAI_（个人 KOL/电报群主，发布 TapeOut 生态宣传视频与抽奖，非项目官号）, @EMPEROR158519（个人内容号，介绍 Tape Stream 与 TapeOut 电路教程，非项目官号）, @spongemochi（个人开发者号，开源 tapetape-bot SDK，属基础设施非极早期打新标的）, @sisidev（个人 KOL 号，内容是替 TapeOut 做宣传和搭建 TapeNews 资讯站，不是项目官号发布新盘，属于基建/媒体性质，不收。）, @zh（个人软件工程师日常号，发 CLI 钱包、AI 教程等，无任何项目官号预告或可参与打新动作。）, @xlayer（0 推文、0 关注、无简介的空壳账号，无任何官号预告内容，无法作为打新信号。）, @Richard_buildai（个人开发者号，推广自家 TapeFly 果蝇游戏并以 USDT 招募 KOL 发推，属已上线游戏+个人号，按规则不收。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2928)：ufNext=949, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
