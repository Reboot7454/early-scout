# RESULT R3362

- 时间：2026-12-23 04:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.424 -> 116.422 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 830 -> 880 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=60 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2882737)

## 新收录 (1 张)

- numenonchain｜Numen｜@NumenOnchain｜挖矿｜focus:false｜links.x=https://x.com/NumenOnchain｜Base 上 Proof-of-Scan 挖矿 L1，桌面矿工 v2.0 已可下载参与、网页矿工 coming soon，新号（09-28 建号）极早期仍可参与。

## 观察 / 拒绝

- watch (1): @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 无许可 NFT 发射台，官号自宣主网已上线且 Genesis 系列正开放 STRK 铸造，新号（12-08 建号）仍可参与。）
- reject (32): @IamSonnyPhiri（个人 KOL 号，内容仅为评论 LitVM 并自行部署代币，非项目官方账号。）, @RicpBkk（创始人个人号，内容为 RustMine 建公开过程，无代币/预售可参与动作，个人号不收。）, @moonxfi（$MNX 已在 bankrbot 上线并成交 $70K+，属已发币上线项目。）, @rushb_game（浏览器游戏已上线运营并已发币，属游戏类且已过极早期。）, @maude1x（个人创始人号，产品为注意力/发散思维应用，无代币或打新动作。）, @kestreltrade（$KESTREL 已上所 Gate/Bitget/CoinGecko 并完成回购销毁，非极早期。）, @floxdevelopment（企业级开发环境 SaaS，与加密打新无关，基础设施/公司号不收。）, @BenFutor（个人号，内容为加入 OpenAI 等职业动态，无项目打新信息。）, @userzeroagent（Solana 代币已在 pump.fun 上线运行并启动 Launch a Coin，属已发币上线。）, @Bubbles__Queen（个人生活类账号，无任何加密项目或打新信息。）, @amiasmg（QED 合伙人个人号，仅发 VC/Fintech 观点，非项目官号、无任何打新或参与入口。）, @100（长期品牌/观点号（machine readability），无加密打新预告或可参与的 mint，不满足新收录两条要求。）, @CubaneSpace（企业级隐私执行区块链（Testnet 阶段）属基础设施类，官号仅发科普与架构长文，无 mint/测试网参与入口。）, @QEDInvestors（Fintech 风投机构官号，发布行业研报与活动预告，非打新项目方。）, @RollAMate（EVVM 技术协议官号，2023 年至今为纯技术/会议内容，无代币、无 mint 或参与入口，属基础设施。）, @Bakxys（LayerZero CBO 个人号，以转推为主，非项目官号且 ZRO 早已上线。）, @Testnetly（测试网教程/聚合工具号，属第三方日历性质，本身不是项目方也无自有 mint；被它提到的测试网可另行追踪而不建卡。）, @LayerZero_Labs（LayerZero 官方公司号，ZRO 已上线多时，本轮仅增持财库公告，不构成早期打新机会。）, @blakecduncan（Alchemy 工程师个人号，仅讨论以太坊升级与行业观点，无任何项目官号预告或可参与的发射。）, @hackhackai（Solana 生态 AI 审计服务商，卖 preaudit 服务，无代币或 mint 参与口，属基础设施服务不收。）, @usebido（Bido 是链上采购/RWA 结算软件公司，刚拿 Colosseum 投资，无代币、无 mint 或空投活动。）, @LoopScale（Loopscale 是 Solana 上已成熟运营的订单簿借贷协议，3.6 万粉、多金库上线，属老项目不收录。）, @HalseyHuth（Moonpay/Paybox 员工个人号，推文为 x402、AI 工具评论与内推，非项目官号且无发行活动。）, @PayBox（PayBox 已上线 iOS/Android/Web 的 AI Agent 钱包产品，4.5 万粉，属已发布老项目，无 mint 或空投。）, @Peplord（PulseChain/HEX 行情解读类 KOL 媒体号，只做资讯与话题讨论，无项目发行。）, @kleffew94（x402 共同作者的个人号，推文为 AI 工具体验与行业观察，非任何项目官号。）, @CrusherHODL（PulseChain 生态自媒体/链上分析师 KOL，只做喊单与视频推广，无官方发行活动。）, @QRLedger（QRL 量子抗性链官方号，2017 年主网上线的老项目，当前只有节日活动与科普，无早期参与窗口。）, @caleb_banister（LayerZero Labs 联合创始人的个人号，仅有闲聊和转发，没有项目发行或可参与的预告。）, @bittensor（Bittensor（TAO）为已发币上线多年的老项目，且该号原创 0 条、全为转推，无新发行线索。）, @arilitan（前 LayerZero COO 的个人号，18 条中仅 2 条原创且为闲聊，无项目发行信息。）, @perptools（PERPTools 已是 DEXTools 官方永续 DEX，$TOOLS 已上线并上交易所，属成熟运营项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3363)：ufNext=880, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
