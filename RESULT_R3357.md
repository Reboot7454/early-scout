# RESULT R3357

- 时间：2026-12-23 02:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.588 -> 116.585 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 580 -> 630 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=33 nonNft=32 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=363, bytes=2884574)

## 新收录 (3 张)

- ainkonink｜Aink｜@Ainkonink｜打新｜focus:false｜links.x=https://x.com/Ainkonink｜账号在 2026-12-22 刚创建，只有 100 关注、5 个关注者；官号持续发布「Next feature incoming」「Oracle」等预告图，并向钱包发放 $ANT 与 Ink 积分，仍可参与
- bongsuxyz｜Bongsu｜@bongsuxyz｜GIWA｜focus:false｜links.x=https://x.com/bongsuxyz｜账号在 2026-12-22 刚创建，只有 1 个关注者；bio 明确写到「On testnet for now」，属于 GIWA 生态极早期且仍可参与
- sharesink｜Shares.ink｜@sharesink｜打新｜focus:false｜links.x=https://x.com/sharesink｜官号 bio 明确写到「A new primitive is coming to Ink」，且关注者中只有 7 个正在关注，说明是极早期官号预告，仍可参与

## 观察 / 拒绝

- watch (2): @PRH_Labs（官网和「Tokenized culture online」定位已存在，但官号 0 推文、无任何预告或参与入口，等官号发声再判断）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 无许可 NFT 发射台官号，极早期（12-08 建号、31 粉），Genesis 仍可付费 STRK mint，符合两条门槛。）
- reject (29): @kestreltrade（$KESTREL 已上线并在 OKX 钱包交易，还完成了回购销毁；这属于已发币上线，不是极早期项目）, @floxdevelopment（Flox 是 2021 年就成立的开发环境与软件供应链基础设施公司，这不是加密项目，也不是打新）, @BenFutor（这是个人号，账号主人刚加入 OpenAI 创业团队，内容里没有加密项目的打新信息）, @Trhaven_nft（这是个人艺术家账号，内容为个人 NFT 系列 mint 在 12-24 14:00 UTC 的开售，属于个人号收藏品发售，不是项目打新）, @0xkrisv（这是个人号，账号主人仅 bio 写「building @joinvdao」，推文均为 AI 与开源观点，无打新信息）, @Bruhbears985（这是 KOL 或个人号，内容多为对 Variational、Phoenix 等第三方项目的行情讨论，不是项目官号预告）, @perptools（已上线运营且有 $TOOLS 代币与回购销毁、钱包迁移，属已发币成熟项目，非极早期。）, @100（营销/AI 内容号，无链上项目、无 mint 或可参与入口，仅发观点推文。）, @CubaneSpace（FHE 机密执行基础设施，属基础设施类，且仅有博客与官网更新，无 mint/早期参与。）, @jimrisner（个人创始人账号，推广 SaaS @heyo（IG/TT 自动私信），非加密链上项目。）, @Testnetly（测试网指南聚合资讯平台，仅第三方每日推荐，非项目方自身打新。）, @RollAMate（EVVM 为 EVM 之上的虚拟链智能合约基础设施，2023 年起长期开发，无 mint/早期参与。）, @xyz_pingan（中文 KOL 个人号，聊 #tapeout/#BEM 与行情段子，非项目官方号。）, @hackhackai（Solana AI 审计服务/工具，属基础设施与服务类，无代币或 mint 发行。）, @usebido（链上采购/贸易结算应用，已完成 25 万美元融资，无代币发行或 mint 参与。）, @QRLedger（2017年成立的老牌量子抗性主链，已上线多年并流通，非极早期新项目。）, @bittensor（成熟AI子网生态，TAO已主网流通多年，仅转推无原创预告。）, @PQabelian（Abelian量子抗性隐私链已主网运行并流通$ABEL，属成熟老项目。）, @QANplatform（2019年老项目，主网代码审计与测试网维护阶段，非极早期新发射。）, @cellframenet（2018年老项目，节点5.8版本迭代，非早期新发行或可参与打新。）, @quranium_org（2024年起的量子安全L1，已属成熟主网项目且代币已发，非极早期。）, @conduitxyz（RaaS基础设施服务商，属基础设施类，按规则不收。）, @heyo（Instagram/TikTok自动私信SaaS工具，非加密项目。）, @YokaiCapital（个人量化KOL账号，吹票Solana Classic生态币，非官方项目号。）, @bitcoin2themars（中文个人KOL号，推广BEM/tapeout已有项目，非官方极早期项目号。）, @anza_xyz（Anza 是 Solana 官方核心开发团队，属于成熟基础设施；它不满足极早期且仍可参与的要求，官方也没有发布任何打新或 mint 预告。）, @multisig（Squads 是 Solana 头部多签与资金管理基础设施；它已经成熟，并与 Coinbase 合作，不属于极早期打新，官方也没有 mint 预告。）, @blueshift（Blueshift 是 Solana 开发者培训机构，只做课程和 SDK 内容，属于教育或基础设施；它没有可参与的极早期开盘。）, @ACinPhilly（该账号是费城摄影师个人的体育、天气、摄影账号，与加密打新完全无关，属于撞名或无关个人号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3358)：ufNext=630, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
