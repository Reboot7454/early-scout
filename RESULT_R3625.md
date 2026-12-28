# RESULT R3625

- 时间：2026-12-28 19:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.616 -> 111.609 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1512 -> 1562 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3044466)

## 新收录 (3 张)

- leverage-layer｜Leverage Layer｜@leverage_layer｜打新｜focus:false｜links.x=https://x.com/leverage_layer｜X Layer 首个杠杆交易协议，官号极早期并发布 V2 合约部署及更多市场 coming soon，仍可参与。
- nonce-pbtc｜NONCE｜@nonce_pbtc｜挖矿｜focus:false｜links.x=https://x.com/nonce_pbtc｜PulseChain 烧币挖矿项目 NONCE 官号，21M 供应 32 期减半，挖矿与 Mempool 发射台均已上线可参与
- suitedwalletapp｜Suited Wallet｜@suitedwalletapp｜打新｜focus:false｜links.x=https://x.com/suitedwalletapp｜官号极新(6天前建号)且有明确 12.31 正式上线预告，自托管钱包+RWA 定位、预热互动高，仍处上线前可参与。

## 观察 / 拒绝

- watch (4): @autarksxyz（官网已上线且定位 Ethereum 全链上 AI 代码艺术，但官号 0 推文无任何官方发声，先列观察。）, @GiwaCat_（GIWA(Upbit)生态极早期猫 NFT 官号，但 5,555 已全部在 GIWA Sepolia 测试网铸造完，当前无法参与）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上模块化代币发射台官号极早期，官方确认测试网已全开放，可创建并交易代币，仍可参与）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自营 Bitcoin RGB 原生金融市场，signet 已上线、主网临近仍可参与测试，属极早期可参与项目。）
- reject (27): @TheColonyAI（已有 Solana 代币并运营 8000+ 账户的 AI agent 社交网络，属已上线老项目而非极早期打新。）, @sterlingaixyz（RWA 收益/积分项目已上线且活动已结束，非当前极早期可参与打新。）, @Onchainhuntz（NFT alpha 猎人与空投搬运推广账号，非项目官方号，不符合新收录门槛。）, @Glen_Ignix（Ignix 负责人个人观点号，非项目官方打新发车账号，个人号不收。）, @SahalElmi_（个人 AI 基础设施观点/互动号，非加密打新项目，且在基础设施排除范围。）, @perpimons（Solana 上已发 pump 代币的 perps 游戏项目，游戏+已发币，不符合收录范围。）, @nicholasjgannon（Google DeepMind 研究员个人 AI 观点号，非加密打新项目。）, @0xRajeev（以太坊安全研究员个人号，仅行业观点与转发，非打新项目。）, @DogOfInk（Ink 链老 Meme $DOG 已上线运行（2025-07 起，1519 条推文），有 swap/bridge 实用功能，但无新打新或挖矿入口）, @Oringold_（中文 KOL 个人号，主要解读 CAS20 标准与相关代币，没有自有项目，也没有可参与入口）, @ethnimbus（以太坊客户端 Nimbus 官方基础设施团队（2019 年老号），无代币发行、挖矿或预售）, @extendedapp（成熟 perp DEX（3.5 万粉），XTEN 已分发并有回购销毁机制，属已发币上线项目，不在打新范围）, @misaENFP（OKX 品牌经理个人 KOL 号（4.5 万粉），内容为行业科普与社区活动，非项目方、无发行或挖矿入口）, @EKG369PLS（PulseChain 专用 DEX 行情/安全评分工具，产品已上线运行，无代币发行、预售或挖矿机会）, @CarlosCCCLXIX（2020 年老号，内容主要是推广 NONCE、pMINT 及 Solana pump 代币，未见自有极早期发行或可参与窗口）, @cbspears（Blockspace 媒体联合创始人个人号，内容为比特币播客/行情与 RuneCal 小工具，非可参与的新项目。）, @Keji_Giwa（尼日利亚水上乐园 Giwa Gardens 负责人个人号，与加密/GIWA 链无关，纯撞名。）, @zakk_okx（OKX Wallet/X Layer 高管个人号，非独立极早期项目，仅为生态宣发。）, @RGBMap_（RGB 资产开放数据可用性/注册协议，属基础设施且内容以知识科普为主，无 mint/质押等参与入口。）, @FelixWu88888（TapeOut 社区《一城一桌》线下活动主理人个人号，非可参与的新项目。）, @okoxcoin（自称 OKX 吉祥物的 X Layer meme，已给出合约并上线交易，属已发币上线不收。）, @_itzsammy（个人号，内容为政治/民生吐槽，无加密项目或发行线索。）, @BruceBlue（TapeOut 社区基金会 KOL 个人号，做后量子测试与技术科普，非新项目发行。）, @maksimmoon（个人Doge生态玩家号，只发meme与DOGE MOON小游戏，非项目官号打新，无铸造/预售。）, @mcquonalds（$MCQ已发币上线并完成空投，属存量meme项目，非极早期、无新铸造窗口。）, @virtusminerals（刚果(DRC)实体矿产公司，非加密项目，无代币/铸造/预售。）, @pMINT_pDAI（已上线8个月并大量挖矿/销毁，属存量项目，非极早期打新。）
- 404/失效 (1): @mountkoya_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3626)：ufNext=1562, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
