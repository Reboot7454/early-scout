# RESULT R3823

- 时间：2027-01-02 00:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 105.39 -> 105.368 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2061 -> 2111 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=30 nonNft=29 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=389, bytes=3003891)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (5): @VarFND（Variational 生态基金会官号、fwing 仅 2 属极早期，但 0 条推文、无任何预告或参与入口，先列观察。）, @ZKProofport（GIWA生态ZK隐私基建官号极早期，但只有技术/审计进展，无代币、空投、白名单或开盘预告，暂不可参与。）, @turretobelisk（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 极早期发射台官号（81粉、新建号），TURRET 刚开盘并在持续接收新代币发射与持有人分红，平台仍可参与。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号在做 PRE-TGE 空投季（$LCI，TGE 2027 Q1）且 Closed Beta 开放可报名，极早期仍可参与。）, @kaleidoswap（比特币层RGB自托管兑换官号，插件1.0已上主网，但无代币、空投或白名单入口，仅2027路线图预告。）
- reject (29): @playCozyville（MMO 游戏项目，且官号时间线 0 条原创、仅 2 条转推，无官号预告可依，按「游戏类不收录」排除。）, @networkingking0（个人 AI 变现 KOL 号（Faceless AI creator），非项目官方号，不收录。）, @GeneralAnalysis（AI 网络安全评测研究机构（DeepCVE/ExploitBench），属研究基础设施而非极早期打新，不收录。）, @satstatsapp（$STATS 已在 Solana 发币并执行了链上回购销毁，属已上线代币，非极早期可参与，不收录。）, @FredTurnerBio（Curative CEO 个人号，属医疗健康保险公司高管个人账号，不收录。）, @ZidanCassim（个人号（哈佛 cs+econ，任职 Pantheon 机器人），非项目官号，不收录。）, @perkinscr97（Franklin Crypto 负责人个人号，机构高管观点号，不收录。）, @139141853j（个人生活随笔号（bio 仅 @67fnf），无项目与产品线索，不收录。）, @jshinny12（Pantera Capital 投资团队成员个人号，属投资人个人账号，不收录。）, @Treggs6（个人KOL号（Austin个人简介、大量观点贴），非项目官号，无新项目预售或开盘入口。）, @DogiDrc20（2023年3月已公平铸造上线的老DRC20社区币，1.1万+持仓、有价格与行情讨论，非极早期新发行。）, @RogueInfra（成熟币种ZEC的矿池服务号，无新币发行或新挖矿机会，主贴为行情与挖矿科普。）, @LiquidiumFi（已运行多年并有583万美元借贷额的成熟借贷产品，无新发行或极早期参与机会。）, @TheAntAcademy（NFT教育/个人IP号（14.5万推文），非项目官号，无新代币或发射计划。）, @ApeChainHUB（ApeChain 生态资讯聚合号（大量转推），近期仅转述 BoredApeYC 第三方卡片分发预告，非新项目官号。）, @apechurch（ApeChain 上已上线运营的博彩/扑克游戏平台，属老项目且为游戏类，无新发行可参与。）, @iruletrenches（48K 关注交易员个人 KOL 号，喊单 $BATON 与 X Layer 行情，非项目官号。）, @kamin（0 推文、空简介的 2009 年个人号，无任何项目线索。）, @credibly360（美国中小企业贷款公司旧官号，2021-2022 年停更，与加密打新无关。）, @khrachvik（个人政治评论账号，内容为政治话题，与加密项目发行无关。）, @monosmc（2022 年起的 ApeChain 艺术 NFT 老项目，$MONO 已发行、Arcade Pass 已售，非极早期新发行。）, @EMPEROR158519（个人创作者/大使号，宣传已上线的 TapeTape、Fusebox 等 TapeOut 生态产品，非项目官号也无早期可参与发行。）, @OnecoinPangea27（$ONECOIN 已在 5 条链 DEX 上线，属已发币上线，且账号 2026-12-31 才新建、无预售/白名单。）, @DennisFurrer（个人构建者号推 Arena PvP perps（面向 Elysium），perp 方向按规则硬排除，且仅有概念演示无参与入口。）, @xing8047（个人 TapeOut 信徒式 KOL，原创仅 2 条短链、无项目官号属性与参与入口。）, @Cxntury7（个人KOL/交易号，非项目官号，无 mint 或早期参与窗口）, @0x_in4nn（个人/KOL 宣传号，非 $BEM 或 TapeOut 官方账号，无参与窗口）, @ORE（Solana 上已发币上线老项目，非极早期新盘，无 mint 窗口）, @scout_sensei（非加密 AI 产品目录/榜单，属基础设施类且无代币与打新窗口）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3824)：ufNext=2111, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
