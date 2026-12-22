# RESULT R3367

- 时间：2026-12-23 07:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.343 -> 116.342 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1080 -> 1130 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=362, bytes=2885421)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号仅32粉/5关注/39推、12-08新建的Starknet无许可NFT发射台，非可升级ERC-721一键部署，Genesis 3,333枚STRK付费mint仍可参与，符合极早期官号+仍可参与两条。）
- reject (33): @RicpBkk（个人开发者账号，RustMine 为公开构建的软件业务，非可参与打新项目。）, @moonxfi（$MNX 已在 bankrbot 上线交易，属已发币项目，非极早期。）, @rushb_game（浏览器游戏项目，规则明确游戏类不收。）, @DRPC777（个人 KOL/医生账号，非项目官号。）, @deepenfi（$DEEPEN 已在 Ink 上线并交易，属已发币项目。）, @abdullababakre（个人创始人账号，Jarvis 为实体 AI 硬件，非加密打新。）, @neham_jain（个人工程师账号，无项目发行或打新线索。）, @quackle_io（AI 助手互联产品，无代币/mint 线索，非打新项目。）, @antonzoi（个人创始人账号，仅推广 Quackle，非项目官号。）, @null403protocol（AI agent 授权基础设施，规则明确基础设施类不收。）, @TruePrintSeal（链上研究/情报平台，产品2027年Q1才上线，非打新发射或可参与早期项目，属基础设施研究号）, @perptools（DEXTools官方perp DEX，已上线运营且有代币$TOOLS，属老项目非极早期）, @100（个人/品牌号，内容为营销与AI观点，无项目打新或可参与早期机制）, @Testnetly（测试网任务聚合媒体/工具号，非项目方官号，属基础设施/媒体）, @SoloFuryPool（多币种SHA-256 solo矿池，已运营成熟，属挖矿基础设施非打新）, @Peplord（PulseChain/HEX社区KOL分析号，非项目官号，无打新机制）, @CrusherHODL（PulseChain社区KOL/分析师个人号，非项目官号）, @QRLedger（2017年成立的量子抗性老链，已发币$QRL，非极早期）, @bittensor（Bittensor官方号，已发币成熟项目，且时间线全为转推无原创）, @PQabelian（2022年成立的量子抗性隐私链，已发币$ABEL，非极早期）, @QANplatform（2019年老牌量子抗性L1，46k粉、主网审计进行中、代币已上线，属已发币老项目，非早期打新。）, @cellframenet（2018年老项目，38k粉，仅发节点5.8版本更新，非早期未上线项目。）, @quranium_org（2024年成立的量子安全L1，32k粉、代币已运行，仅做叙事宣传，属老项目。）, @dr_pegger（个人KOL，PulseChain宏观分析，非项目官号。）, @VexicanHexican（HEX/PulseChain社区个人KOL，内容为喊单与声援，非项目官号。）, @DeFiTriggs（个人交易KOL，主要在推PulseChain旧资产，非官号无新发行。）, @yourfriendSOMMI（42k粉YouTube行情/快讯KOL，个人媒体号，非项目官号。）, @anza_xyz（Anza为Solana核心开发公司，27k粉老牌基础设施团队，发布客户端版本，非早期打新项目。）, @multisig（Squads为Solana多签基础设施，38k粉、代币与产品已成熟，非极早期新项目。）, @blueshift（Solana 开发者培训老号（2021 年），无代币/mint/预售与发射动作，不属极早期可参与标的）, @heeshilio（个人 KOL 分析号，仅评论 @glaze_corp/$GLAZE 等他人项目，非项目官号且无自建打新）, @bitcoin2themars（TapeOut 中文社区 KOL 个人号，宣传与矿机话题为主，无 mint/预售/白名单动作）, @EMPEROR158519（个人 Crypto Analyst 号，21 条中 17 条为转推，仅转发 Stamp/TapeOut 内容，无自有项目）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3368)：ufNext=1130, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
