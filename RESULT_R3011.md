# RESULT R3011

- 时间：2026-12-15 20:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 15.212 -> 15.02 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1982 -> 2032 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=45 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=380, bytes=2814817)

## 新收录 (6 张)

- 1timecash｜One-Time Cash｜@1timecash｜打新｜focus:false｜links.x=https://x.com/1timecash｜极早期官号，有独立官网与项目定位（后量子支付轨道），Discord alpha-1捕获，仍可参与
- regents-sh｜Regents｜@regents_sh｜打新｜focus:false｜links.x=https://x.com/regents_sh｜极早期agent-native产品实验室官号，有官网与多产品发布，含coming soon预告，仍可参与
- meatmarkrh｜Meatmarkrh｜@Meatmarkrh｜打新｜focus:false｜links.x=https://x.com/Meatmarkrh｜极早期官号，3,333 FREE NFT免费mint预告，有官网与视频，仍可参与
- launchfog｜fog｜@launchfog｜打新｜focus:false｜links.x=https://x.com/launchfog｜极早期官号，有项目定位（Solana onion routing隐私）与官网，Discord alpha-1捕获，仍可参与
- honoprotocol｜HONO Protocol｜@honoprotocol｜台子/Meme｜focus:false｜links.x=https://x.com/honoprotocol｜v3 协议已上 Sepolia 公测且主网未发，用户可领取测试 USDC 参与启动代币并在测试中赚取排名，属仍可参与的极早期阶段。
- trypilotlight｜Pilotlight｜@trypilotlight｜打新｜focus:false｜links.x=https://x.com/trypilotlight｜官方推特刚公布 $PILOT 在 Montra 曲线公平发射及合约地址，仍在早期交易阶段并可参与，属极早期打新。

## 观察 / 拒绝

- watch (3): @salamorXBT（仅推广第三方Elysium launchpad邀请链接与发地址活动，非自有项目官号，无独立官网）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 官方支持的可编程代币发射台官号，推特极早期，官网和视频已发，即将上线，仍可参与。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 旗下 GIWA 官号，主网尚未上线、处于 Sepolia 测试网阶段，极早期且可参与。）
- reject (20): @kalameet28（个人医学生日常号，无项目、无官网、无任何打新预告）, @cookerbruski（老KOL交易员号，仅讨论已上线meme，非极早期项目官号）, @1bihbih（个人号，仅转推与喊单已上线Skynet，无项目官号属性）, @MarcNovicoff（大西洋月刊记者个人号，政治评论，与加密无关）, @0xZerah（个人meme交易KOL，收费群推广，非项目官号）, @CanaryFunds（已有现货 ETF（INJC/HBR/XRPC）上线的老牌机构，非极早期打新。）, @EkuboProtocol（Starknet 上已长期运行的成熟 AMM，正在发放 LP 激励，非极早期。）, @crypto_ninjas（加密媒体号，只发新闻解读，不是项目方官号。）, @vesuxyz（已上线 Starknet 借贷协议，近期只有事故恢复与激励公告，非极早期。）, @trovesfi（2024 年即上线的 Starknet BTC 收益协议，且 10 月遭漏洞损失约 8.6 BTC，属老项目。）, @TomatooKingdom（2022 年起运营的多链 NFT 藏品品牌，作品已在 Ordbit/OpenSea/Unisat 在售，非新发射。）, @CryptoWax_NxS（推特以行情和区块科普日报为主，同时售卖街区 NFT 纪念品，不是 Token 打新方，也不属 Tape 产业。）, @PinkBrains_io（DeFi 研究型媒体/创作者工作室，发周报与文章，非项目官号、无任何新发行。）, @perptools（DEXTools 旗下永续 DEX 已在运行，接入 LayerZero Atlas 属常规上线更新，非新打新。）, @Re7Labs（老牌 DeFi 金库管理方，多链金库已上线运营，属成熟基础设施非打新。）, @xing8047（个人号，转发为主并带 Tape 游戏返佣链接招募充值玩家，非官方项目号。）, @elenalin01（越南语内容创作者/KOL，8.8 万推文纯资讯与行情解说，非项目官号。）, @DX_VAI_（KOL 个人号，大量发布 TapeOut 生态推文赚 $BEM，非项目官方。）, @Frogtoshi_（Bitcoin Frogs 创作者个人号，2023 年老 NFT 项目，无新发行或早期额度。）, @EMPEROR158519（TapeOut 生态内容搬运/分析个人号，无官方身份与新发射确认。）
- 404/失效 (1): @1
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3012)：ufNext=2032, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
