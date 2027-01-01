# RESULT R3812

- 时间：2027-01-01 18:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 106.785 -> 106.761 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 18, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1511 -> 1561 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=8 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=391, bytes=3002939)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @Treggs6（CAS20 相关 Seedplex/Launch-to-Seed 发射台负责人个人号，有首发项目推介但无官号确认的 mint 或开盘公告，先列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号且极早期：AI代理营销协议已开闭测、Season 1 与 Pre-TGE 空投进行中，TGE 定在 2027Q1，仍可参与。）, @InkBoundsNft（新注册的 NFT 项目官号（bio 称 1,000 件 Inkbound）但 0 推文、无官网，官号尚未发布任何预告或参与方式，先列观察，本轮不建卡。）
- reject (29): @pravijn（个人艺术/收藏类 KOL 号，只分享 Shape 生态观点与 NFT 收藏展示，没有项目官号 mint 或预售预告。）, @0xDesigner（个人设计师号，只讨论 AI/设计话题与 Codex 使用体验，没有项目或代币发行预告。）, @Flynnjamm（MeckaAI 员工个人号，以招聘设计和 metaverse/物理 AI 观点为主，既不是代币发行官号，也不是加密项目。）, @RiceFarmer0x（个人交易/行情 KOL，虽然简介写着 minting @RojakNFT，但本人不是项目官号，也没有官方 mint 或预售公告。）, @derekedws（Collab Currency 管理合伙人个人号，几乎全是转推与宏观长文，没有可参与发行信息。）, @ZidanCassim（PantheonInc 员工个人号，讨论机器人行业与自身工作感想，不是项目官号，也没有代币发行。）, @PantheonInc（机器人公司的官方账号，发布《The Robot Explosion》行业研究长文，没有代币、mint 或预售，不是加密打新标的。）, @FredTurnerBio（Curative 医保公司 CEO 个人号，内容为医疗健康与保险业务，与加密打新完全不相关。）, @sonsofsatoshi0（比特币 Ordinals 合集 Sons of Satoshi 账号长期重复宣传文案，最新更新停在 2026-06，无仍在进行的 mint/预售，属于老项目。）, @BitcoinMinerPak（巴基斯坦矿机经销/科普号，「COMING SOON」指矿机评测与教育直播，非代币或NFT首发项目，不收。）, @amiasmg（QED 投资人个人号，推文为 fintech/AI 观点转发，无项目首发或以个人身份发布，不收。）, @Tokenized99（Pi 生态 KOL/个人号，发手机挖矿邀请码拉新（AIVON、Parallax、Zoi 等），非任一项目官方账号，不收。）, @QEDInvestors（fintech 风投机构官号，发布行业报告与播客，非打新项目发行方，不收。）, @TheAntAcademy（运营多年的 NFT 教育社区/School of NFT，属成熟社区日常运营，非极早期新发项目，不收。）, @Bakxys（LayerZero 高管 Simon Baksys 个人号，内容为 ATLAS 上线与合作宣传，非独立新项目首发，不收。）, @LayerZero_Labs（LayerZero 官方实体号，已发币 ZRO 并存量的老项目，公告为财库增持，不符新收录门槛。）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊/智能账户技术讨论，无项目首发，不收。）, @LoopScale（Solana 上 SMB/Hylo 金库等产品已上线并持续运营，属成熟协议，无早期 mint/预售可参与。）, @HalseyHuth（个人号（PayBox 团队成员、Moonpay AI），非项目官号，不收录。）, @PayBox（产品已在 Claude/ChatGPT 等上线并有 57.5 万用户，成熟运营，无早期 mint 可参与。）, @kleffew94（个人号（x402 共同作者、前 Coinbase），非项目官号，不收录。）, @caleb_banister（LayerZero Labs 联创个人号，仅零散言论，无新项目/早期参与入口。）, @arilitan（个人号（前 LayerZero COO），无新项目发行信息，不收录。）, @omniriskio（AI 风控分析内容号，推文均为行情/鲸鱼行为解读，官号未发布任何 mint、预售或产品参与入口。）, @AirdropKor_eth（个人空投撸毛 KOL，发帖为 Flop Labs/Arcus 挖矿与积分记录，非项目官号。）, @mboilyETH（个人艺术家号，DMT-CENT 拍卖已结束，属既有艺术项目，无早期可参与发行。）, @Arietoshi（个人艺术家号，Ordskul/DigiGolds 为既有 Ordinals 艺术项目，仅公布制作进度，无早期 mint 入口。）, @ryanzarick（这是 LayerZero Labs 联合创始人兼 CTO 的个人号；Zero、ATLAS 已上线，ZRO 也早已发币，属于老项目中的个人号，不符合新收录两条门槛。）, @SteakhouseFi（这是成熟的机构级 DeFi 金库和收益协议；产品已在 Ethereum、Base 上运行，并接入 Morpho、FalconX 等，并非极早期仍可参与的打新项目。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3813)：ufNext=1561, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
