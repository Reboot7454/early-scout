# RESULT R3371

- 时间：2026-12-23 09:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.275 -> 116.272 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1280 -> 1330 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2884831)

## 新收录 (3 张)

- moonxfi｜MOONX.FI｜@moonxfi｜打新｜focus:false｜links.x=https://x.com/moonxfi｜官号为 MOONX.FI 项目主体，$MNX 于 12-23 刚在 @bankrbot 上线第 1 天，仍可参与（Polymarket 下注攒 $MNX，1/21 首次发放、持币分 $SPCX），符合新收录两条。
- null403protocol｜NULL403｜@null403protocol｜打新｜focus:false｜links.x=https://x.com/null403protocol｜官号+极早期（12-18 创建，6 天），仍可参与：npm 包已上线、Solana 主网锚定、bio 内有 pump CA，符合新收录两条。
- halopad-fun｜HALOPAD｜@Halopad_fun｜台子/Meme｜focus:false｜links.x=https://x.com/Halopad_fun｜Solana极早期launchpad，官号预告$HALO持有者分成与回购销毁，仍可参与

## 观察 / 拒绝

- watch (2): @ZKGraph（量子抗性launchpad在Starknet，但官号仅3条推文且已发币，需观察是否仍可参与）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 无许可 NFT 发射台官号，12-08 才上线 Mainnet、fol=32/tw=39 极早期，Genesis 仍可铸造，符合『极早期+仍可参与』两条。）
- reject (29): @rushb_game（RushB 是浏览器小游戏（CS 类皮肤箱、内测服务器），规则明确游戏类不收，虽极早期但不建卡。）, @DRPC777（个人号（医生/KOL），转发居多，无自有项目或可参与打新入口，不收录。）, @neham_jain（MeshyAI 员工个人号，内容为 AI/机器人研究开源（Soccer Arena），非加密打新项目官号。）, @quackle_io（AI 助手互联工具，无链、无代币、无打新参与入口，属非加密基础设施类，不收录。）, @antonzoi（个人号（quackle 创始人），内容为 AI 与个人项目日常，非项目官号且无链上打新入口。）, @0xAlee_9（个人号（STXMAPS_NFT 联创）自发个人 memecoin $LEO，且已开盘上线，非项目官号，不收录。）, @SoliXBT（个人开发者 KOL，内容为推广他人协议（teneo_protocol、Velvet_Capital），非项目官号，不收录。）, @briancheong（个人号，正在做的 AEP 无独立官号、无代币与可参与入口，属个人观点号，不收录。）, @TruePrintSeal（链上研究/情报平台，产品2027年才上线，非打新发射或可参与早期项目）, @perptools（DEXTools官方perp DEX，已上线成熟产品，非极早期打新）, @Testnetly（测试网任务聚合/教程媒体号，非项目方打新）, @CrowLabai（Solana meme分析终端工具，非打新发射或可参与早期项目）, @SoloFuryPool（多币种SHA-256 solo挖矿池，已运营成熟，非打新）, @rugshield_app（代币安全检测/反诈科普号，非打新发射项目）, @Peplord（PulseChain生态KOL/行情号，非项目方打新）, @CrusherHODL（PulseChain生态KOL/分析师，非项目方打新）, @QRLedger（2017 年上线的抗量子老链 QRL 官号，已发币多年，本轮仅为圣诞活动与社区运营，非极早期可参与项目。）, @bittensor（Bittensor 已发币上线多年的老项目，本轮官号 0 条原创、仅转推，无任何新发行或参与入口。）, @PQabelian（Abelian 为 2022 年抗量子隐私 L1，$ABEL 已上线多年，推文均为科普与竞品对比，无新发行可参与。）, @QANplatform（2019 年老项目，本轮为 TestNet 只读维护与 Hacken 主网代码审计，属存量进展，无新代币或预售参与点。）, @cellframenet（2018 年老项目，本轮为 Node 5.8 稳定版与网络共识升级公告，属节点运维更新，无新发行或参与钟点。）, @quranium_org（Quranium 为已建成主网、面向金融机构的抗量子 L1，本轮推文多为口号与 emoji 营销，无任何新发行或参与入口。）, @dr_pegger（个人 PulseChain 分析 KOL 号，非项目官方，内容为宏观观点与生态安利，无任何发行或参与信息。）, @VexicanHexican（HEX/PulseChain 社区个人号，情绪化站台与 #FreeRH 话题为主，非官方项目账号，无新发行可参与。）, @DeFiTriggs（PulseChain 生态个人 KOL，内容为对 pDai、LibertySwap 等存量资产的喊单点评，非项目官号也无新发行。）, @yourfriendSOMMI（个人 YouTube 加密新闻号（36k 订阅），纯行情与新闻播报，非项目官方，无任何发行/参与线索。）, @anza_xyz（Solana 核心开发公司官号，属成熟基础设施，非极早期打新项目。）, @multisig（Squads 是 Solana 头部多签基础设施平台，体量与资历均非极早期打新。）, @blueshift（Solana 开发者培训教育平台，2021 年成立的老项目，与打新无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3372)：ufNext=1330, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
