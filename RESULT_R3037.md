# RESULT R3037

- 时间：2026-12-16 09:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 153.28 -> 153.119 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 165 -> 215 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=32 nonNft=29 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2858269)

## 新收录 (1 张)

- animemakersol｜AnimeMaker｜@animemakersol｜台子/Meme｜focus:false｜links.x=https://x.com/animemakersol｜12-15新建极早期官号，动漫代币发射台概念，连发带视频/图片预告，仍处极早期可参与。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS测试网上可编程代币发射台，官号仅30粉5推、带视频预告即将上线，极早期可参与。）, @btc_quantum（抗量子比特币测试网项目，官号活跃并已完成审计，但由纳斯达克公司BTQ主导、主网目标2027Q1，暂无公开的 mint、空投或申请入口，暂列观察。）
- reject (31): @bmeryong（个人开发者账号，仅1条自我介绍原创推文，无任何项目、代币或发行预告。）, @yizzle_ev（预测市场自营交易团队招人，属个人/交易团队号，无代币发行或打新入口。）, @sigdonator（预测市场小交易公司创始人个人号，无项目官网、代币或任何发行/白名单动作。）, @1stprompt（AI 开发者个人号，内容为开源模型越狱与政策评论，非项目官号且无发行信息。）, @thisisan_dy（个人号（19粉），仅转发第三方 Notties 免费 mint 的 whitelist 邀请链接，非项目官号。）, @getmintmoney（支付公司 Mint 官号，10条推文均为支付清算宣传，无 mint/预售或代币发行信息。）, @smolemaru（成熟 NFT 艺术项目方个人号（ZaibatsuWagies/$zaibatsu），仅闲聊提及想在 Ink 上做新东西，无发行或白名单预告。）, @CryptoNataNata（Kraken 增长负责人个人 KOL 号，发 AI 生成 3D 场景等日常内容，无项目发行动作。）, @0xTangle（Hyperliquid 生态 BD/增长个人 KOL 号，内容为播客与生态日常，无项目发行或打新入口。）, @dumbnamenumbers（已上线 Rollup 项目 Facet 联创个人号，围绕 EIP-8182 隐私与 BN254 安全发声，属基础设施且无打新/发行入口。）, @perptools（DEXTools官方永续DEX，已上线并接入LayerZero Atlas运行，非极早期打新。）, @realfi_co（RealFi稳定币项目已上线运行（USDrf市值3百万、已接EVM），属老项目DeFi收益产品。）, @crypto_ninjas（加密新闻研究媒体号（7.6万推文），纯新闻解读，无自营可参与打新项目。）, @flarememecoins（Flare链数据/铭文链上播报分析号，仅做meme核查与FXRP流向统计，无可参与项目。）, @ereborbank（美国持牌传统商业银行（资产超80亿），并非加密打新项目。）, @Dog_Planet_ERC（2021年老NFT/Ordinals项目，DP/DPC/DPS已发币并含链游，非极早期新开盘。）, @baltexio（隐私跨链兑换台子已上线Personal账户与多路由，属成熟基础设施，非极早期打新。）, @nomorelabs（2023年老链上艺术团体，新系列已宣布推迟到明年，当前仅做空投补偿，无新开盘可参与。）, @miex_one（MIEX 是已上线 App Store、Google Play 和桌面端的成熟加密钱包与支付应用，并非极早期项目，也没有 mint 或代币发售等可参与入口。）, @zkcodex（zkCodex 是 2021 年起运营的多链钱包追踪与任务工具，属于成熟基础设施，本轮仅做功能更新，不是极早期打新标的。）, @MaHaDi71Dm（个人KOL号，主要转发第三方 NFT 免费mint/GTD抽奖与行情内容，并非项目自己的官方推特。）, @upshift_fi（Upshift 是稳定币收益金库基础设施，产品已在30+链上线，并与 Uphold 落地合作，属已运营项目而非极早期打新。）, @BuildXrp（个人开发者号；其 BloxBroker 社区免费mint 已于 12-16 售罄结束，不再可参与，且非项目官方账号。）, @AnchorWatch（AnchorWatch 是2022年成立的比特币冷存储托管与保险服务公司，产品成熟，无代币或打新计划。）, @bittensor（Bittensor 官方账号，属早已上线发币的老牌AI公链；本轮20条全部为转推，无任何新发行或早期参与机会。）, @silentguyy66（个人账号，推文均为 Grok Bot、GPT 等 AI 工具使用演示，无项目实体、无代币或打新动作。）, @lloyd_survives（个人KOL视频号，持续做 TapeOut 生态（TapeFly、TUDA、TAPEOUT: DOOMSDAY）的第三方解读，并非项目自己的官方账号。）, @HandlesLink（支付基础设施产品已多链上线，无代币/mint 或预售预告，属已上线基础设施非极早期打新。）, @IhejirikaS48939（个人生活/足球播客号，推文为足球评论与日常回复，无任何加密项目或打新预告。）, @xing8047（个人 KOL/链游推广号，发烈日王城拉新返利与经销商招募，非项目官号且游戏类不收。）, @BurakEth33（个人 KOL/社区建设者账号，内容为土耳其语个人言论与项目点评，非项目官方号。）
- 404/失效 (1): @giwa
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3038)：ufNext=215, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
