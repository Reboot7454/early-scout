# RESULT R3358

- 时间：2026-12-23 02:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.561 -> 116.558 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 630 -> 680 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=364, bytes=2886088)

## 新收录 (3 张)

- prh-labs｜PRH Labs｜@PRH_Labs｜打新｜focus:false｜links.x=https://x.com/PRH_Labs｜项目自己的官号，fwing=3、tw=0 且进 #alpha-1，极早期尚未开放任何公开轮次，符合两条门槛，先建卡跟踪。
- trhaven-nft｜Tropical.Haven (UNBOTHERED)｜@Trhaven_nft｜打新｜focus:false｜links.x=https://x.com/Trhaven_nft｜官号自行公布 UNBOTHERED NFT 完整 mint 细节，WL 可参与、12-24 22:00 CST 开盘，符合早期可参与。
- burnmas｜Burnmas｜@_burnmas｜台子/Meme｜focus:false｜links.x=https://x.com/_burnmas｜Solana 发射台官号极早期（tw=6），官号明确预告 launching soon 且仍可参与

## 观察 / 拒绝

- watch (1): @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（fo31/tw35，2026-12建号），Starknet 免许可 NFT 发射台已上主网且可直接参与 mint，符合极早期仍可参与门槛）
- reject (30): @charlieholtz（个人号，产品 Conductor 为 AI 编程工具，非加密早期打新项目。）, @Bruhbears985（个人 KOL 账号，只讨论 Variational 等他人项目，非项目官号。）, @00GabrieI（个人号，内容为足球吐槽与旧项目空投测算，非官号且久未更新。）, @nevershamimg（个人「build in public」号，仅推荐 @vistaralabs 拿角色，非项目官号。）, @mino_147（个人 Web3 教学/KOL 号，非任何项目官方账号。）, @maude1x（个人号，做的是 AI/发散思维的社交站点 goDiverge，与加密打新无关。）, @kestreltrade（$KESTREL 已发币上线并进入买卖/销毁阶段，属已上线项目。）, @floxdevelopment（企业级软件供应链/开发环境基础设施，非加密项目且已成熟运营。）, @amiasmg（QED 合伙人个人号，仅转推与投资观点，无项目官号预告）, @100（营销/内容类账号，无加密打新或发射台预告）, @xyz_pingan（中文 KOL 讨论已上线项目 #tapeout/#bem，非极早期官号）, @CubaneSpace（加密企业链基础设施项目，非打新/发射台，且无 mint 预告）, @jimrisner（SaaS 营销工具创始人个人号，与加密打新无关）, @QEDInvestors（传统 fintech VC 机构号，无加密打新预告）, @RollAMate（EVVM 为 EVM 虚拟链基础设施，非打新/发射台，无 mint 预告）, @Bakxys（LayerZero CBO 个人号，仅转推与观点，非项目官号）, @Testnetly（测试网聚合/教程媒体号，非项目官号，无 mint 预告）, @LayerZero_Labs（LayerZero Labs 官方号，ZRO 早已上线，仅发布自购披露公告，属老项目/已发币，非极早期打新）, @blakecduncan（Alchemy 工程师个人号，运营者日常发言，非项目官号也无打新线索）, @hackhackai（Solana 智能合约 AI 审计服务商，属 B2B 安全基础设施，无代币/mint/预售线索）, @usebido（企业采购/验收结算软件，获 Colosseum 投资，属实体应用非打新，无代币或 mint 线索）, @LoopScale（Solana 成熟借贷协议官方号（3.6万粉），产品上线已久且曾发生安全事件，非极早期）, @HalseyHuth（Moonpay/PayBox 从业者个人号，内容为观点与推荐码分享，非项目官号）, @PayBox（AI 代理钱包产品已上线 iOS/Android/桌面端，4.5万粉，属成熟产品非极早期）, @QRLedger（2017 年成立的抗量子公链 QRL，代币早已上线，属老项目）, @kleffew94（x402 共同作者个人号，内容为产品体验与技术转发，非项目官方账号）, @bittensor（Bittensor 是已有大型 AI 公链与 $TAO 存量代币的老项目，非极早期，且本轮时间线 0 条原创全为转推。）, @caleb_banister（LayerZero 联合创始人个人号，发帖为日常闲聊表情，非项目官号、无新盘或参与入口。）, @PQabelian（Abelian 是已主网运行、$ABEL 已流通的老牌抗量子隐私 Layer1，非极早期、无新 mint 或可参与窗口。）, @arilitan（Ari Litan 为前 LayerZero COO 个人号，原创极少且为生活闲聊，非项目官号也无新盘预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3359)：ufNext=680, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
