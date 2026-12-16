# RESULT R3041

- 时间：2026-12-16 11:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 152.543 -> 152.378 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 365 -> 415 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=32 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2858718)

## 新收录 (2 张)

- ammoraeco｜Ammora Ecosystem｜@AmmoraEco｜GIWA｜focus:false｜links.x=https://x.com/AmmoraEco｜GIWA 测试网上的流动性/发射台 SDK 项目，账号极早期（2026-10 建、33 推），仍在 Sepolia 测试网可参与集成。
- tashx-flap｜Tashx｜@Tashx_Flap｜挖矿｜focus:false｜links.x=https://x.com/Tashx_Flap｜在 FLAP 发射台推出的挖矿矿机 NFT+代币项目，0.5 BNB 认购矿机、代币以挖矿产出，账号极早期且仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 测试网上的可编程代币发射台，DogeOS 支持，账号极早期（tw=23、fwing=14）且即将上线。）
- reject (30): @LyberAI（AI 模型路由/推理服务商，产品已上线，非加密打新项目且无任何代币或发射预告。）, @corralai（企业云部署 AI SaaS，官号 0 条原创推文，无任何加密或发射线索。）, @allpurposeai（刚宣布 1.8 亿美元融资的 AI 研究公司，属传统科技公司，无代币或加密发射。）, @johnfelix123（个人 VC 合伙人账号，只发投资观点与 Substack 内容，非项目官号。）, @yizzle_ev（个人预测市场交易员账号，近期仅为自家交易团队招聘，无项目发射。）, @sigdonator（个人预测市场交易员账号，仅发播客与聚会活动内容，无项目或发射。）, @1stprompt（AI 开发者个人号，只做模型越狱/开源模型评论，无项目或发行。）, @thisisan_dy（个人账号，仅转述自己参与了第三方 Notties 免费 mint，非项目官号。）, @getmintmoney（企业支付/对账 SaaS 公司官号，属支付基础设施，无代币或任何发射预告。）, @smolemaru（艺术家个人号，已有 $zaibatsu 老项目，仅泛泛提到想在 ink 上做新东西，无官号预告与参与入口。）, @perptools（DEXTools 官方永续 DEX，已上线运营多年、非极早期，无新发行或预售可参与。）, @realfi_co（RealFi 稳定币/质押协议已在主网运行（USDrf/sUSDrf），属老项目且无新开盘。）, @vesuxyz（Vesu 为 Starknet 借贷协议，已长期运营且经历预言机事故，非极早期。）, @crypto_ninjas（新闻媒体号（7.6 万推文、纯行情科普解读），属媒体/KOL 类，不收录。）, @flarememecoins（Flare 链上 meme/数据追踪工具号，仅做数据播报，非发行或可参与打新项目。）, @EkuboProtocol（Ekubo 为 Starknet 老牌 AMM/DEX，已上线多年，仅 LP 激励活动，非极早期。）, @trovesfi（Troves 为 Starknet 收益策略协议，已上线且曾遭攻击后恢复，属老项目非极早期。）, @ereborbank（美国持牌传统银行，资产超80亿美元，无代币发行或打新活动，非极早期加密项目。）, @Dog_Planet_ERC（2021年老项目，NFT/链游/挖矿已长期运行并有代币在Base流通，非极早期打新。）, @nomorelabs（链上艺术NFT集体，项目已长期运行，新系列Comrades of the Hood推迟至明年，非打新发射台。）, @baltexio（私密跨链兑换工具，产品已上线并推出个人账户，属成熟DeFi应用非极早期打新。）, @zkcodex（链上钱包追踪/任务工具，产品已上线多个功能，非早期发射或代币首发项目。）, @MaHaDi71Dm（个人KOL/推广聚合号，分发第三方免费mint与空投信息，非项目官方账号。）, @upshift_fi（稳定币收益基础设施，获Dragonfly等机构投资，金库已多链上线，非极早期打新。）, @AnchorWatch（2022年老牌比特币托管与保险服务商，产品成熟，无代币发行或打新活动。）, @Re7Labs（成熟DeFi风险研究与金库策展方，多链金库已上线运行，非极早期打新项目。）, @bittensor（已成熟的去中心化AI网络，账号仅有转推无原创，无早期打新或预售活动。）, @btc_quantum（上市公司 BTQ 旗下的后量子比特币测试网/基础设施，没有代币、mint 或预售参与入口，不符合极早期可参与打新项目的收录要求，因此拒收。）, @silentguyy66（该账号是个人账号，长期搬运 Grok Bot/GPT 工具演示视频；它并非项目官号，也没有代币或可参与入口，因此拒收。）, @siamdxn（该账号是个人社区贡献者号，自述不是官方 TapeOut，仅发布 TapeOut 生态的二次内容与个人感言，没有自有项目或发行，因此拒收。）
- 404/失效 (2): @giwa, @TapeOutW
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3042)：ufNext=415, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
