# RESULT R3354

- 时间：2026-12-23 00:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.649 -> 116.647 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 430 -> 480 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2881821)

## 新收录 (2 张)

- moneyness-xyz｜Moneyness｜@moneyness_xyz｜打新｜focus:false｜links.x=https://x.com/moneyness_xyz｜项目官号刚建（2026-11）粉丝仅 114，官号自己连发预告『we made something else…coming to your phone soon』，极早期且仍可参与。
- credslive｜Creds.live｜@credslive｜台子/Meme｜focus:false｜links.x=https://x.com/credslive｜官号预告 Solana meme 发射台 launchpad #1 soon 且仍在预热，符合极早期官号预告收录。

## 观察 / 拒绝

- watch (5): @CryptoUncleMem（Discord #alpha-1 捞到的空号：0 推文、无简介、无官网，无任何项目定位或预告媒体，暂列观察待下一轮重判。）, @boroboro_roboto（2026-12-14 新建、186 粉/45 fwing，属极早期，但无官网、无简介、本轮未抓到任何原创推文或预告媒体，信息不足列观察。）, @MikeAhams（本人是个人 collab manager 非项目官号；其提及 @bonkiezINK 3333 freemint（INK 链，WL 锁定 soon）属第三方提及，须待项目官号自己发声再评估，先列观察。）, @packedcc（创作者发币终端已上线并周更，无新 mint/预售，Skyline 在 Elysium 仅测试，暂列观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 上无需许可 NFT 发射台，官网/官号自 12-08 起自述上线，Genesis 付费 STRK mint 仍可参与，属官号极早期且可参与项目，符合收录两条门槛）
- reject (27): @emperor1014545（个人 Web3 Mod/推广接单号，非项目官号，无任何代币或发行计划。）, @muir_eth（个人号，内容为 @derivexyz/期权市场评论，非新项目官号。）, @Mehdi96_（个人创始人号，内容为 @moneyness_xyz 预热与个人随笔，收录其项目官号即可。）, @saori_xbt（个人开发者自建的空间 MMO 游戏项目，属游戏/个人身份，不在收录范围。）, @MartKAD（NFT 数据分析/媒体型个人号，非项目官号，且无发行或参与机会。）, @GuapFC（足球搞笑短片/社交内容创作者，与加密打新无关。）, @amiasmg（QED Investors 合伙人个人号，仅风投/AI 观点，无项目发行。）, @100（营销/AI 观点品牌号，无代币发行或 mint 预告。）, @CubaneSpace（加密执行/数据库基础设施链，属基础设施且无代币发行，不收录。）, @TycoonsGo（Web3 社交游戏平台属游戏类不收，仅邮箱 whitelist，无代币 mint 或销售。）, @QEDInvestors（老牌 fintech 风投机构官号，仅行业报告与播客，无项目发行。）, @RollAMate（EVVM 为 EVM 虚拟区块链基础设施，无代币发行或打新节点。）, @Bakxys（LayerZero Labs CBO 个人号，宣传自家 ATLAS，无独立打新主体。）, @Testnetly（测试网聚合与教程工具号，非项目自身发行，属工具/媒体类不收。）, @LayerZero_Labs（LayerZero 主体现已发币（ZRO）且为老项目，官号仅 2 条推文谈资产负债表增持，不属极早期打新）, @blakecduncan（个人号（Alchemy 工程师），非项目官号，无打新/预售行为）, @hackhackai（Solana AI 审计安全服务（基础设施/工具），无代币或 mint 入口，按规则基础设施类不收）, @usebido（Bido 为 Solana 采购/供应链 SaaS 类基础设施偏应用号，已获融资、无代币或 mint 参与入口）, @LoopScale（Loopscale 为已上线成熟 Solana 借贷协议（3.6 万粉、多金库运营），非极早期、无新 mint/预售）, @HalseyHuth（个人号（MoonPay/PayBox 团队成员、投资人），非项目官号）, @PayBox（PayBox 产品已在 iOS/Android/Desktop/Web 全面上线、4.5 万粉，非极早期且无 mint/预售/白名单等参与入口）, @QRLedger（量子抗性链 QRL 老项目（2017 年起）且已发币 ABEL，非极早期打新）, @kleffew94（个人号（x402 合著者、前 Coinbase），非项目官号，且 x402 已归 Linux 基金会成熟运营）, @bittensor（非项目官方原创号（时间线 0 条原创、仅 20 条转推），且 Bittensor/TAO 早已上线发币，属成熟老项目，非极早期可参与标的。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官方推特；LayerZero/ZRO 早已上线发币，不属极早期新项目。）, @PQabelian（Abelian 主网与 $ABEL 代币早已上线、账号创建于 2022 年，属已发币老项目，非极早期可参与打新。）, @arilitan（LayerZero 前 COO 个人号，仅 2 条原创且无项目预告，非官方账号，也不属极早期新项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3355)：ufNext=480, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
