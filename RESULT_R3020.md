# RESULT R3020

- 时间：2026-12-16 01:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 130（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 3、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 13.175 -> 13.038 | spendUsdEst≈0.1280
- smartFollow: {"calls": 18, "newHits": 12, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2432 -> 2482 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=9 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=396, bytes=2838717)

## 新收录 (3 张)

- tinylegendsfun｜Tiny Legends｜@tinylegendsfun｜打新｜focus:false｜links.x=https://x.com/tinylegendsfun｜官号极早期，WL 检查器已上线、Legend Pass 供应 3000 且白名单/候补仍可参与，属可参与打新。
- thebufos｜THE BUFOS｜@THEBUFOS｜打新｜focus:false｜links.x=https://x.com/THEBUFOS｜官号 NFT 早期项目，官网在线，官方已发 ‘Almost time’ 预告且仍在分批放码，仍可参与。
- projpharos｜Project Phäros｜@projpharos｜打新｜focus:false｜links.x=https://x.com/projpharos｜五部族叙事早期项目，官号以谜题发放 application access codes，仍可参与且官网+Discord 齐全。

## 观察 / 拒绝

- watch (3): @ohansay（bio 指向 C5Ring/@c5rcorp，但仅有 1 条实验室自动化见闻，未见任何官方铸造或发行预告，先列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台官号（tw=16 新号），官号已发预告视频称即将上线，测试网可参与。）, @keepitKrocco（鳄鱼角色 Meme 号日更图文但无 mint、代币、官网等任何发射线索，仅列观察待官号出预告。）
- reject (27): @attilablenesi（个人号，聚焦 X 平台产品反馈，非项目官号，无任何打新或铸造预告。）, @brechio（个人号为 @FomiesNFT 发图文宣传，OMB 仅为 bio 自述的「运动」，无自有发行或参与入口。）, @hedoescrypto（memecoin 互动农场式 KOL，带交易所邀请返佣链接，非项目官号。）, @ZUBENzetss（内容/分析号，发布的是 Fableborne、HandlesLink、perptools 等他人项目动态，无自有发行。）, @Grid_Compute（去中心化算力产品，按任务付 ETH 结算，属基础设施且无代币发行或铸造动作，按规则不收。）, @wolfxzen（个人号，发布 AI/Skynet 叙事观点，无项目发行或参与入口。）, @explabsai（YC S26 的 AI 网关产品，已上线售卖额度并发放 exp-code 优惠，属已运营基础设施，非极早期打新。）, @0xpips_（个人号，41 条推全是转推，无任何原创内容或项目信息。）, @QuantumCats（Taproot Wizards 生态既有 NFT 合集，已在 Wizard Portal 长期交易，属已上线老项目。）, @EkuboProtocol（Starknet 上已上线并成熟运行的 DEX 基础设施，非极早期、无新开盘可参与。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号。）, @Bitcoin_Punks_（2023 年已完成的比特币 10k PFP 老项目，NFT 已上链流通，非早期。）, @arilitan（前 LayerZero COO 个人号，日常闲聊推文，非项目官号。）, @bitcoinshroom（2023–2024 年已铭刻完成的 Ordinals 老系列，仅剩交易无新开盘。）, @hollows_nft（2023 年老项目，mint 阶段已结束（FCFS 超募），无新开盘可参与。）, @OranguNation（2022 年已发行的艺术/藏品项目，仅视频创作与赠送，无新铸造或候补入口。）, @amiasmg（QED Investors 合伙人个人号，非项目官号，无打新预告。）, @QEDInvestors（传统 fintech 风投机构号，只发行业研究与活动预告，非项目发行方。）, @Bakxys（LayerZero CBO 个人号，只谈 ATLAS/合作观点，非项目发行官号。）, @LayerZero_Labs（LayerZero Labs 公司号，ZRO 已上线流通，属成熟已发币项目，非极早期打新。）, @hamieverse（TCG 链游 IP 已上线并持续办赛事发奖，属游戏类成熟项目，非极早期打新。）, @blakecduncan（Alchemy 工程师个人号，讨论加密基础设施与后量子签名，非项目发行方。）, @TomatooKingdom（BTC/Fractal/XRPL 多链 NFT 已 mint 完成并在二级市场流通，属老项目。）, @LoopScale（Solana 借贷/收益协议已上线运营并经历攻击与恢复，属成熟 DeFi 项目，非极早期打新。）, @HalseyHuth（创始人个人号，内容为观点/行业评论与团队招募，非项目官方号，也无线下或线上打新参与路径。）, @PayBox（AI 代理钱包/加密卡产品已上线（iOS/Android/桌面/Web 全平台），4.5 万关注，无代币、无 mint 或预售，属已上线基础设施。）, @Keepcaseapp（蓝光/4K 实体碟收藏管理 iPhone 应用，虽极早期且 waitlist 开放，但非加密项目，无代币、mint 或链上参与路径。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3021)：ufNext=2482, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
