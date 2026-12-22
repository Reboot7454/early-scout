# RESULT R3355

- 时间：2026-12-23 01:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.626 -> 116.622 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 480 -> 530 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=364, bytes=2886409)

## 新收录 (4 张)

- flipdotmoney｜Flip｜@flipdotmoney｜台子/Meme｜focus:false｜links.x=https://x.com/flipdotmoney｜项目官号只有 22 条推文、5 个互关，正开放 early access 早期访问，极早期且仍可参与，符合收录两条要求。
- packedcc｜PACKED (PACKD)｜@packedcc｜Elysium 生态｜focus:false｜links.x=https://x.com/packedcc｜项目官方账号仍处早期且可参与，官号公布下一批功能（含 Skyline on Elysium）正在测试，符合新收录门槛。
- tycoonsgo｜Tycoons GO｜@TycoonsGo｜GO盘｜focus:false｜links.x=https://x.com/TycoonsGo｜极早期（tw=10、fwing=6）官号自述 whitelist 已开放、预启动，仍可留邮箱参与，按新收录门槛收录。
- bitcoinsantach｜Bitcoin Santa ($SBTC)｜@bitcoinSantaCH｜打新｜focus:false｜links.x=https://x.com/bitcoinSantaCH｜项目官号连续在 12-16 起公告 $SBTC 预售进行中、仍可参与，属于极早期、可参与代币首发。

## 观察 / 拒绝

- watch (3): @boroboro_roboto（账号仅创建于 2026-12-14，零推文、无 bio，也没有官网；Discord 将其归入 #alpha-1，疑似极早期 meme，但缺少任何项目内容证据，因此先列入观察。）, @RollAMate（EVVM 为 EVM 上层虚拟区块链开发基础设施，只有技术进展，没有代币、mint 或白名单信号。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 由项目官号发布，项目于 12-08 创建的 Starknet 无许可 NFT 发射台仍处极早期，正在主网运行并提供付款 mint，仍可参与。）
- reject (27): @YuXiang_IRVL（这是大学机器人研究者的个人学术号；它不是项目官号，也没有任何发币或参与线索。）, @DynaRobotics（这是实体机器人公司官号，不是加密打新项目，无 mint 或预售类可参与动作。）, @0xkrisv（这是个人言论号，仅讨论开源 AI 与加密话题，没有自有项目预告或可参与动作。）, @chris_j_paxton（这是机器人从业者的个人号，主旨是技术评论；它不是项目官方推特，也没有造币线索。）, @Maaxximmus（这是个人 KOL 兼社区 mod 号，正在为他人项目 $ODALL 做推广；它不是项目官号，该币也已经发行。）, @GuapFC（这是个人足球内容创作者号，3 天前才开号；它不是加密项目官号，也没有代币或 mint 线索。）, @MikeAhams（这是个人 collab 经理号，只为他人项目 @bonkiezINK 做合作对接；它不是项目官方推特。）, @glz916（这是低量个人号，推文多为带邀请码的空投或 referral 推广，以及零浏览的测试帖；它不是项目官方推特。）, @perptools（DEXTools 官方永续合约 DEX，$TOOLS 已发币上线并申请上 CMC，属于老项目且非极早期。）, @100（推文多为营销、AI 随笔与观点，未见任何打新或其明确的上线预告。）, @CubaneSpace（面向企业的加密计算基础设施 L1，推文为科普长文与新官网发布，没有 mint/白名单参与入口。）, @Testnetly（测试网教程与任务聚合媒体账号，每日推荐他人测试网，非自身打新项目。）, @jimrisner（个人号，主体为多年 SaaS 创业者与 HEYO（Instagram、TikTok 自动私信营销工具），与加密打新无关。）, @mintmeproject（2018 年成立的免费发币与交易所平台，属于老项目，其代币与业务均已运行多年。）, @hackhackai（Solana 合约审计/安全服务，属基础设施且无 mint、空投或预售，不属打新。）, @usebido（采购流程上链的企业 SaaS，Colosseum 支持，但无代币发行或可参与额度。）, @QRLedger（2017 年上线老项目，QRL 主网币已流通，仅圣诞抽奖赠币，无新发行。）, @bittensor（已成熟上线项目，官号时间线全为转推无原创，无任何极早期线索。）, @PQabelian（Abelian 主网与 $ABEL 已上线运行，内容为钱包教程与观点，无新发行。）, @QANplatform（2019 年起步的老牌抗量子 L1，代币早已存在，当前仅主网代码审计与 TestNet 维护。）, @cellframenet（2018 年老项目，网络与代币已运行，当前推文仅节点 5.8 版本更新。）, @quranium_org（已上线发币的抗量子 L1，推文多为口号与 emoji 营销，无新发行。）, @conduitxyz（企业级 RaaS 链部署基础设施公司，无代币与 mint 线索。）, @heyo（Instagram/TikTok 自动私信与 Link-in-Bio 的 SaaS，非加密项目，无代币和参与机制。）, @anza_xyz（Solana 核心客户端开发团队，属已成熟的基础设施老项目，不是早期可参与的打新机会。）, @multisig（Solana 头部多签基础设施 Squads 已成熟运营，并与 Coinbase 合作，不是极早期项目。）, @blueshift（Solana 开发者培训与课程平台，属于教育类基础设施，不是早期打新或发射台项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3356)：ufNext=530, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
