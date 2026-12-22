# RESULT R3353

- 时间：2026-12-23 00:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.668 -> 116.665 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 380 -> 430 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2881846)

## 新收录 (1 张)

- otomate-trade｜Otomate｜@otomate_trade｜台子/Meme｜focus:false｜links.x=https://x.com/otomate_trade｜Ink 上的代币+NFT 发射台，官号预告 Ink Season 与下周新动作，仍可参与

## 观察 / 拒绝

- watch (4): @CryptoUncleMem（2026-12-22 新建账号，0 推文、无简介无官网，仅被 Discord alpha-1 收录，信息不足暂列观察。）, @packedcc（Packed 为已上线多链 creator terminal，属工具/基础设施，非极早期打新。）, @voutwallet（VOUT 为已上线比特币 RGB 钱包，含 Launchpad 但属成熟钱包工具，非极早期。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 上极早期无许可 NFT 发射台，官号已宣布 Mainnet 上线并开放 STRK mint，仍可参与。）
- reject (29): @menloresearch（人形机器人硬件公司的官方号，内容为开源机器人与社区讲座，非加密打新项目。）, @asimovinc（开源人形机器人项目官号，属硬件领域，无任何加密发射线索。）, @MartKAD（NFT 数据研究型个人 KOL 号，非项目方官号，无自有发行。）, @its_phobia（个人 KOL 与内容创作者，主推 Fomo 社交交易与返佣，非自有代币项目。）, @xfilesboy（个人交易 KOL 号，内容为闲聊与 Fomo 推广，无项目方身份。）, @VickyQi17（Kraken 与 Ink 生态增长负责人个人号，做 KOL 招募与活动推广，非项目官号。）, @Washedupke3d（个人交易日记账号，无项目方身份，无打新或 mint 线索。）, @Axilo（个人投资人账号，12-21 仅宣传其自建模拟盘自营交易（prop trading）平台创世白名单，非加密打新项目官号。）, @recmo（密码学研究者个人号（2π.com 与 ProveKit），非项目发射官号。）, @CanaryFunds（Canary Capital 为已上线多只 ETF 的机构资管号，非极早期可参与项目。）, @perptools（PERPTools 为 DEXTools 旗下已上线永续 DEX，非极早期项目。）, @CubaneSpace（Cubane 为加密企业区块链基础设施，非打新/发射台项目。）, @TycoonsGo（TycoonsGo 为 Web3 社交游戏平台，游戏类按规则不收。）, @Testnetly（Testnetly 为测试网聚合导航媒体号，非项目方打新。）, @RollAMate（EVVM 为 EVM 虚拟区块链基础设施，非打新/发射台。）, @hashdex（Hashdex 为老牌加密 ETF 资管机构，非极早期项目。）, @hackhackai（AI 安全审计服务商，无代币/mint 或发射入口，属基础设施服务，不收）, @usebido（企业采购 SaaS 软件，无代币、mint 或打新入口，非加密发射项目）, @QRLedger（2017 年量子抗性老链，主网早已运行，不符极早期）, @bittensor（已上线成熟项目，官号仅转推无新发射，非极早期）, @PQabelian（Abelian 老链已发币 $ABEL，主网运行，非极早期）, @QANplatform（2019 年老项目，主网与审计进行中，非极早期可参与打新）, @cellframenet（2018 年节点项目，版本迭代维护，无打新或 mint 入口）, @quranium_org（量子安全 L1 已建链运行，非极早期且无新发射入口）, @bitcoin2themars（个人 KOL 号，谈 BEM/挖矿观点，非项目官方发射号）, @anza_xyz（Solana 核心开发团队（Agave、Codama），是成熟基础设施和研究账号，不是可参与的早期打新项目。）, @multisig（Squads 是 Solana 已上线成熟的多签基础设施，粉丝 3.8 万，不是极早期项目。）, @blueshift（Solana 开发者培训教育项目，是课程型 KOL 或教育号，不是打新发射。）, @clanker_world（Clanker 已是成熟的 Base 代币发射台，粉丝 3.7 万、5.6 万推文，不是极早期新台子，也没有新开盘可参与。）
- 404/失效 (0): 无
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3354)：ufNext=430, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
