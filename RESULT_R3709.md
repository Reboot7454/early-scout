# RESULT R3709

- 时间：2026-12-30 14:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.309 -> 109.307 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2595 -> 2645 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=453, bytes=3068711)

## 新收录 (3 张)

- pennycatsfun｜Penny Cats｜@PennyCatsfun｜台子/Meme｜focus:false｜links.x=https://x.com/PennyCatsfun｜极早期官号（tw=4，fwing=5），官号多次预告 $PENNY 即将在 Solana 上线，仍可参与。
- umbraprivacy｜Umbra Privacy｜@UmbraPrivacy｜Elysium 生态｜focus:false｜links.x=https://x.com/UmbraPrivacy｜官号宣布 Elysium 存款已开放，可立即参与，属 Elysium 明确部署的极早期私有资产入口
- realfinofficial｜REAL Finance｜@RealFinOfficial｜打新｜focus:false｜links.x=https://x.com/RealFinOfficial｜官号宣布测试网任务上线，含 20 万美元奖池和创世 Passport 铸造，可参与且主网未上线

## 观察 / 拒绝

- watch (5): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号 Season 1 $LCI 空投活动仍在进行、TGE 2027 Q1 未到，属于可参与的早期项目）, @Elyon_Chain（官号空投任务仍可参与，但 $ELN 合约已部署审计、上币推迟至 2027，属已发币且参与量 31.8 万钱包，非极早期，暂不建卡。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上极早期募资/发射台官号，公开测试网仍可参与，官号预告主网临近，符合极早期+仍可参与两条。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上基于 Uniswap v4 的极早期发射台（仅 12 条推文、345 粉），创作者增长计划开放可参与，按发射台归入台子/Meme 收录。）, @0xOmnia（非 Elysium 官方号而是个人/团队号，仅评论 testnet precompile alpha 与 Umbra 接入，无自身开盘预告，列观察不建卡。）
- reject (26): @bloodclientapp（Solana RPC 客户端基础设施项目，非打新/发射台，且无代币或参与入口。）, @ZECCOIN69（$ZEC 已在 Solana 发币上线，属已发币 meme，非极早期打新。）, @gillbatess（机器人硬件公司 Lamport Robotics，已发 $LAMPORT/$INSTAR 代币，非打新。）, @zyang001（个人号，内容为转推与零散 mint 记录，非项目官号。）, @shelleymaeph（KOL/内容号，发布赏金与竞赛信息，非项目官号。）, @SpringFallGame（独立游戏开发号，游戏类明确不收。）, @bombawayio（$BWAY 已于 12-29 上线 Pumpfun，游戏已开放，非极早期。）, @HeorotGroup（工业控股收购公司，非加密打新项目，无代币或参与入口。）, @CreteLabsAI（YC W27 机器人部署 AI 公司，非加密打新项目，无代币或参与入口。）, @swarms_corp（已上线成熟 Solana agent 发射台，自报周榜第 7，用户 88 万，属老项目非极早期）, @Treggs6（个人号/KOL（Seedplex、LucidDrakes 关联），非项目官方推特）, @OnChainGm（已运营近一年的日常任务/水龙头平台，非极早期项目或打新窗口）, @ssheyii（个人 KOL/商务号（任 @hey_its_doodoo 合作经理），非项目官方推特）, @mdadnankabir575（个人推广号，转发 Sible/Zenora 挖矿邀请链接，非项目官方推特）, @clanker_world（已成规模的发表台机器人（37K 粉、5.8 万推），属成熟产品，并非极早期项目）, @ZeroScanNet（第三方区块浏览器/数据播报号，无自有发行或可参与的早期窗口）, @FX100Perp（AladdinDAO 旗下永续合约 DEX，测试网已大规模运行（12.3 万钱包、$23.7B 量），属永续 DEX 类成熟项目，不收。）, @miju_xmr（个人 KOL 内容号，只改写转发 TapeOut 生态科普文章，非项目官号。）, @0xOBSlDlAN（个人号（Ivan），发布宏观与加密新闻综述，无项目发射或可参与入口。）, @zkcodex（多链钱包追踪/任务工具，2021 年起运营的成熟产品，非极早期打新项目。）, @etherfuse（RWA 稳定债项目，2016 年老号，产品已在墨西哥上线并有合作落地，非极早期。）, @Eric0001_ETH（13 粉个人号，反复刷 @clanker_world 发币指令，非项目官号。）, @yanzhimin1987（个人中文内容号，谈 AI、社会与人生话题，非项目官号。）, @AstraCoreGlobal（已运营多年的多链钱包产品，非极早期项目，推文仅为推广第三方 $CALLDOG 白名单销售，无自有开盘可参与。）, @susanryanlin（中文个人生活/时事 KOL 号，无项目官网与打新预告，个人号不收。）, @Goodmantur（乌干达时政经济评论个人号，与加密项目无关，无任何打新线索。）
- 404/失效 (3): @Lift, @giwa, @berkemudi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3710)：ufNext=2645, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
