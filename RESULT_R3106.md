# RESULT R3106

- 时间：2026-12-17 20:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 140.128 -> 139.961 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 498 -> 548 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=78 nonNft=76 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=2921389)

## 新收录 (2 张)

- pilledoncanton｜Pilled｜@pilledoncanton｜台子/Meme｜focus:false｜links.x=https://x.com/pilledoncanton｜项目官方账号（2026-11-30 新建，极早期）自办公开的 #PillTheWorld 照片活动，免费参与至 12/26，属于官方预告且仍可参与，因此收录。
- saxai-io｜SaxAi｜@SaxAi_io｜挖矿｜focus:false｜links.x=https://x.com/SaxAi_io｜官号预告 SXX 迁移 BNB Chain BEP-20 即将上线，仍处早期可参与阶段。

## 观察 / 拒绝

- watch (2): @ladyzeraone（艺术家官号自述 ZERA On-Chain、官方商店与限量 drop「即将上线」，但主体是实体画作和周边，未确认链上 mint 与参与方式，先列观察。）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 测试网黑客松项目，官号活跃且提供可参与 dApp 与开源代码，属极早期可参与。）
- reject (30): @PiterMOOON（个人持币/喊单号，21 条里只有 2 条原创，内容是「I like it」和 Jupiter 验证截图，不是项目官号的发行预告。）, @HashlessZero（个人 GM/自拍式账号（社区管理员/建设者个人号），时间线无任何项目发射预告，不是项目官方发行推特。）, @blinkers（账号 0 推文、0 关注、无简介和官网，没有任何可判断的项目或参与线索。）, @olayiwolabuilds（个人开发者账号（软件工程师/linux 爱好者），内容为日常与技术闲聊，非项目官方打新推特。）, @rumptycloud（项目官方账号，但业务是云托管与 CLI 工具（基础设施产品），不涉及代币或 NFT 首发，按基础设施不收录。）, @StaxenAI（$STXN 代币已在 Robinhood Chain 上线并每小时派发收益（已到 Round 6），属于已发币上线项目，不收录。）, @vtoxyz（$VETO 已在 Solana 上线并带 CA 在 DEX Screener 推广，属于已发币上线的内容型代币，不收录。）, @coinanalyst（账号 0 推文、无简介，2014 年建立，疑似僵尸或改名号，没有任何项目信息。）, @perptools（已上线运行的 perp DEX，非极早期项目。）, @pandorfsol（个人开发者号，非项目官方号。）, @crypto_ninjas（新闻研究媒体号，非项目官方号。）, @Hansaonelysium（空账号无推文无信息，无法判断项目。）, @extendedapp（已上线 perp DEX 并已发币 XTEN，非极早期。）, @pacifica_fi（已上线 perp DEX 并扩展至 Arbitrum，非极早期。）, @OndoPerps（已上线 perp 交易平台，非极早期项目。）, @dYdX（老牌已上线 DeFi 协议，非极早期。）, @edgeX_exchange（该账号是已上线多时、已完成 $EDGE 空投的成熟 Perp DEX，非极早期可参与项目。）, @tradeparagon（该账号是建立在 Hyperliquid 上的衍生品平台，已上线交易并已发布 Power Perps，不属于极早期项目。）, @popdex_（该账号是已上线三个月、持仓量超 $120M 的成熟 Perp DEX，属于成熟项目，不是极早期项目。）, @risextrade（该账号是 2023 年成立、获 Galaxy 支持的成熟永续交易台，已上线大量股票永续，不属于极早期。）, @PhoenixTrade（该账号是 Solana 上成熟永续交易所，上线多年、支持 100+ 资产，非极早期可参与项目。）, @bulktrade（该账号是 2024 年成立的成熟链上交易平台，目前只预告新商品市场，并非极早期发行。）, @DecibelTrade（该账号是 Aptos 上已成交 $10B 的成熟链上交易所，非极早期且无新发行窗口。）, @Poly_Perps（该账号是 Polymarket 官方永续产品，已上线运行，属于成熟产品线，而非极早期打新。）, @QFEX（该账号是 2025 年成立并已运营的 24/7 永续合约交易所，不属于极早期项目。）, @Canborsa_DEX（该账号是 2021 年成立、Canton 上交易量破亿的成熟 DEX，不属于极早期项目。）, @MonacoTrading（主网已上线并已有1亿美元成交量、官方推特发布多年，属于成熟永续合约台子；缺少任何新mint或新开盘确认，不符合极早期收录门槛。）, @ekidenfi（Canton Network 上的机构级永续合约台子，已上线并接入trUSD抵押，官方推特长期运营；既非极早期，也无mint或开盘参与点。）, @Hertzflow_xyz（主网Arc已上线，测试网219K用户、$4.6B成交量后逐步收尾；属于已上线成熟协议，无新mint或新开盘可参与。）, @LayerZero_Labs（ZRO已发币多年、官方机构号仅两条推文谈国库增持，属于老项目机构号，无任何极早期参与机会。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3107)：ufNext=548, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
