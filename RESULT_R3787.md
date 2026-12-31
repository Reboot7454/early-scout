# RESULT R3787

- 时间：2027-01-01 06:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.061 -> 108.058 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 261 -> 311 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=30 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=397, bytes=3006764)

## 新收录 (4 张)

- 0xmiuchu｜Miu Chu ($MICU)｜@0xMiuChu｜台子/Meme｜focus:false｜links.x=https://x.com/0xMiuChu｜项目自有官号，仅 10 粉、9 推，极早期且仍在可参与阶段，deployer 钱包已销毁且持续产出链上内容，符合极早期官号收录条件。
- ethsimoflife｜ETH Simulation of Life｜@ethsimoflife｜打新｜focus:false｜links.x=https://x.com/ethsimoflife｜项目自有官号，仅 21 推、252 粉且 fwing 仅 18，已发布全链上合约世界预览，并公开问何时 mint，属极早期且仍可参与的预告，按新收录门槛收录。
- ammpool｜Automated Money Maker (AMM++ / $AMM)｜@ammpool｜台子/Meme｜focus:false｜links.x=https://x.com/ammpool｜$AMM 自循环做市引擎开盘不到半小时，官号实时披露链上数据，链上仍可参与
- thequancat｜量子猫 Quantum Cat｜@thequancat｜台子/Meme｜focus:false｜links.x=https://x.com/thequancat｜X Layer 上极早期量子猫官方号（created 2026-12-23、fwing=7、tw=53），刚被 fomo 验证并被 CAISSON 选为首个 meme 配对资产，社区奖励与共建仍在进行、仍可参与，按极早期官号规则收录。

## 观察 / 拒绝

- watch (4): @Treggs6（Seedplex/Launch to Seed 负责人个人号，非项目官号，仅观点与转述，无具体参与钟点）, @Kivotrade（$KIVO 已完成 memekodotfun 曲线毕业并上所，已发币上线，官号混发资讯）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Pre-TGE 空投 Season 1 已开启至 1 月中，封闭测试可加入，TGE 定于 2027 Q1）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上官号自建的极早期发射台（2026-11 建号、31 条推文），仍可参与创建并首发新币，符合极早期官方项目收录标准。）
- reject (26): @coleJJ3（韩国 AI 影像创作类个人 KOL，内容为 Newtake 创作经验分享，非加密打新项目官号。）, @SassaFlow（中文 AI、Agent 内容型 KOL，推文为 Flovaai、OP_CAT Layer 等第三方推广或分析，不是项目官号。）, @alexandrafted（个人生活方式或达人号，内容为生日、身高、新年等碎碎念，无任何打新项目动作。）, @dougen_btc（已有 Ordinals 工具 OrdsBot 创始人的个人号，内容为收藏、吐槽与推荐码，不是极早期新项目官号。）, @Phil_Holland（SpaceX 相关 AI 从业者个人号，推文围绕 Grok 5 等 AI 议题，非加密项目官号。）, @yalamega（社区或 Collab 抽奖型 KOL，发 GTD/FCFS 名额，非项目官号；其提及的 @g00z_NFT、@AlienatedRH 属第三方线索需另找官号核实。）, @xiaosu998（中文一级信息分享 KOL 个人号，虽提到 X Layer 免费量子 NFT，但非项目官号，按规则不作为建卡对象。）, @BearGrizzzy（OpenSea 大使型个人号，反复刷 Mint、Earn、Token、airdrop 等推荐链接，属刷量或返利型内容，非项目官号。）, @cuboplus（萨尔瓦多 CUBO+ 比特币/闪电教育公益项目，非发币打新，无参与入口）, @StarknetBro（仅发布无文字梗图/早安图，无项目定位、官网与任何发币或参与信息）, @GrinSightWallet（Grin 轻钱包工具（0.6.8 迭代中），属基础设施/工具，无代币与打新）, @cubo_ai（萨尔瓦多国家背景 AI 教育项目，非发币/打新，无参与机制）, @bestinslotxyz（BRC20 主要维护方与 BISDEX 成熟平台，非极早期打新项目）, @StarkMoustache（$STACHE 已上线约 82 天并持续交易，属已发币上线 meme，非极早期）, @Ducatstable（主网已于 12-16 上线并运行奖励计划，属已上线运行的 DeFi 协议，非极早期可参与打新。）, @EKG369PLS（PulseChain 的 DEX 看板/安全分工具，已上线可直接使用，不是可参与的新币或发射机会。）, @MynerBtcMine（代币 MBTC 已在 Solana/Raydium 流通交易，属已发币推广盘，文案多为拉盘话术。）, @sonsofsatoshi0（Bitcoin Ordinals 老项目，2026 年 6 月后基本停更，不属极早期、仍可参与。）, @bitcoin2themars（中文个人 KOL 号，仅有个人观点与跨年感慨，无项目官号属性。）, @EudemoniaCC（OKX 员工个人号，内容为任职平台宣传与个人随笔，不是独立项目官方。）, @Astraluna66（占卜/投资感悟类中文 KOL 个人号，无项目或可参与的一级机会。）, @liuxiaolin（仅 1 条推文、2 个关注者的空壳账号，无任何项目信息。）, @theaiagencysv（萨尔瓦多国家 AI 机构官方号，非加密打新或发射类项目。）, @bitcoinofficesv（萨尔瓦多国家比特币办公室官方政府号，仅发布国家 BTC 持仓与 CUBO+ 教育动态，非打新项目、无任何发射或参与机会。）, @StarknetDegenz（Starknet 上已上线 $DEGENZ 社区 meme 币的社区/情绪号，本轮只是旧币回温与价格感叹，非新发项目、不属极早期可参与。）, @RGBAssociation（RGB 协议协会的机构公告号，内容为漏洞赏金政策更新与峰会圆桌，属行业标准组织、无代币发射或可参与机会。）
- 404/失效 (1): @Santa999
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3788)：ufNext=311, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
