# RESULT R3723

- 时间：2026-12-30 21:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.101 -> 109.098 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 178 -> 228 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=450, bytes=3067343)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (7): @alloco_fi（官方号已在 BNB Chain 上线 ETFT 产品（YZiLabs 支持），但未见代币发售/空投参与点，先观察。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期发射台（16 推/370 粉），Uniswap v4 永久锁仓，创作者增长激励仍可参与。）, @HumanBehindArt（极早期 NFT 艺术项目且官号 0 推文，仅创始人号预热，无任何 mint/whitelist 入口，先观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号，Pre-TGE $LCI 空投季与 closed beta 仍可参与，TGE 预计 Q1 2027。）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自建后量子 L1 测试网、浏览器钱包与自动水龙头刚上线，可跑节点，属极早期仍可参与项目。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上的社区募资发射台，官号称主网『closer than you think』且公测进行中，极早期可参与。）, @syntral_（AI Agent 目录站刚上线且极早期，但只有产品路线、无代币或铸造预热，暂无可参与入口。）
- reject (27): @Mzhr_XBT（交易/股票内容KOL，非项目官号，无打新或发射台属性）, @atomictessellat（材料科技公司官号，非加密打新项目，无代币或发射线索）, @johnhenderson（VC合伙人个人号，非项目官号，无打新线索）, @HODLonAnubis（已发币的meme项目($HODL)，非极早期未开盘项目）, @max_iiiiiiii（个人号，仅转发/参与他人空投，非项目官号）, @0xleegenz（NFT/交易内容KOL个人号，非项目官号，无打新线索）, @bugmithresearch（安全研究/漏洞赏金机构，非加密打新项目，无代币或发射线索）, @Spawnixio（AI agent沙盒基础设施产品，非加密打新/发射台，无代币或预售线索）, @Chrwisman（Spawnix创始人个人号，非项目官号，无打新线索）, @Clankrepo（已在GitHub上发币($REPO)并上线，非极早期未开盘项目）, @ApexRisingio（$APEX 已发币并多链运营 DEX/Perps，2024 年老项目且 Base 仅为存量代币换链，非新打新。）, @Treggs6（个人 KOL 账号（Seedplex 宣传），非项目自身官方推特，且无任何 mint/预售。）, @OnChainGm（已运营一年多的 faucet/跨链任务聚合产品（28k 粉、1035 推），属已上线产品非极早期打新。）, @miningunivers3（挖矿资讯/教程类 KOL 媒体号，转发介绍他人项目，非项目自身官号。）, @ocelot_fi（已上线的杠杆代币交易产品（Phoenix 系），V2 为产品升级而非代币发售或 mint。）, @newgodev（个人 Web3 安全研究员账号，发布开源工具与审计内容，非项目官方打新账号。）, @MiningWithVijay（手机挖矿 KOL 转载号，只搬运 Kin/Aivon/Sible 项目动态加返佣链接，非项目官号。）, @deloraprotocol（跨链资金流转 API 基础设施，已上线多链并与多个 dApp 集成，不是极早期打新项目。）, @zksecurityXYZ（密码学安全审计公司号，发布 ZK/MPC 基准评测，无任何打新或发射参与点。）, @0xTugg（个人开发者号，内容为日常调侃（天天问 pear）与硬件玩具，非项目官方发射号。）, @OpportunityDeFi（链上期权协议产品已上线并有 USDG 金库与积分，属运行中的 DeFi 项目，非极早期打新。）, @axxel_ai（AI 量化交易终端已全量上线，推文多为 10% 返佣邀请链接，无 mint/预售参与点。）, @ZeroScanNet（第三方社区自建的 Zero 链浏览器，ZRO 已发行并开放质押，无新项目打新窗口。）, @0xOBSlDlAN（个人 KOL 新闻/宏观剪辑号，只搬运行业资讯与行情回顾，没有任何项目方自身发的 mint/预售/测试网参与预告。）, @noir_wallet（已上线运行的多链隐私钱包（动态费用、多语言等均已 live），只有 post-quantum 升级路线，无代币发行或 mint 参与入口。）, @DannyHongBlog（个人艺术创作者账号，只做自我介绍与创作心得，其关联项目 @HumanBehindArt 官号 0 推文且无任何 mint/预售预告。）, @bitcoin2themars（资深个人 KOL 闲聊号，内容为行情感叹、emoji 与转发互动，未见任何项目方官方的 mint/预售或早期参与预告。）
- 404/失效 (3): @OutLawzrh, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": "err"}
- 下一轮轮换 (R3724)：ufNext=228, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
