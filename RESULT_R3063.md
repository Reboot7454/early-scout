# RESULT R3063

- 时间：2026-12-16 22:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 148.408 -> 148.249 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1465 -> 1515 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=80 nonNft=65 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2883572)

## 新收录 (5 张)

- delphi-fyi｜Delphi (delphi.fyi)｜@Delphi_fyi｜台子/Meme｜focus:false｜links.x=https://x.com/Delphi_fyi｜官方推特为 2026-04 建号的极早期预测市场平台 delphi.fyi，自建竞赛站且仍可就市场参与，非老项目/个人号/基础设施。
- pokenfthood｜PokeHood｜@pokenfthood｜打新｜focus:false｜links.x=https://x.com/pokenfthood｜官号仅 4 条推文即预告 4,444 个 PokeHood 在 Robinhood Chain 免费 mint，仍可通过互动/猜色锁 GTD，极早期且可参与。
- stonkbox-sf｜Stonkbox｜@stonkbox_sf｜台子/Meme｜focus:false｜links.x=https://x.com/stonkbox_sf｜12-10 新建、63 粉的极早期 Solana 股票抽盒平台,产品已上线且 4 亿 $BOX 激励早期抽取者与存款人,仍可参与,予以收录。
- faironbnb｜Fair｜@FairOnBNB｜台子/Meme｜focus:false｜links.x=https://x.com/FairOnBNB｜BNB Chain 上由 @flapdotsh 支撑的极早期发射台（Fair pad），账号 12-11 才创建，官号刚宣布 Fair v2 上线，并提供池预售自动开盘模式，现在仍可参与
- lightbulldata｜LIGHT BULL｜@LightBullData｜打新｜focus:false｜links.x=https://x.com/LightBullData｜BNB Chain 极早期项目：$BLIQ 于 12-16 13:30 GMT 在 four.meme 公平开盘（Antisniper，无 VC 预售），官号 2025-11 才创建，以只读 AI 终端为核心；目前仍处于首日极早期阶段，可以参与

## 观察 / 拒绝

- watch (4): @Ai18zFDN（12-07 新建的 AI Agent 定制平台官号(276 粉),仍极早期,但至今无代币/mint/白名单等加密参与入口,先列观察待出现发行线索。）, @MetaDAOProject（成熟 Solana 募资平台(4.5 万粉、2023 年建号)不属极早期,但 Folio 募资正开放至 12-18 11am PT,列观察不建新卡。）, @EtchyIndex（12-15 新建、194 粉极新,已用交易费持续回购 10 种 Rune 分红,但 $ENDEX 已于 12-14 上线交易,非纯打新阶段,先列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 仅 26 推/40 粉的极早期 DogeOS 发射台官号,已发布预告视频并开放 TG 社区,由 @DogeOS 背书,仍处测试网可参与阶段,符合两条收录门槛予以收录。）
- reject (25): @ric0seq（pointninecap 投资人个人 VC 号，只是行业评论与转发，并非任何早期打新项目官号。）, @mak1111222（个人号做「马赛克私钥 1 BNB 悬赏」社会实验和被盗维权，不是项目官号。）, @yfazar22（印尼个人号，内容为 Facebook/YouTube 短视频创作与小额空投体验，与打新无关。）, @smolemaru（艺术家/AI Agent 运营者个人号，仅有「想在 ink 上做点新东西」的泛谈，无具体项目与预告。）, @aakj_g（NFT 打新清单/抽奖类 KOL 个人号，内容为转发他人 mint 与资格查询，非项目官号。）, @TheEzperiment（尼日利亚拉各斯线下音乐/派对活动号，与加密打新无关。）, @jonnabutija（韩国个人 KOL 号，内容为育儿日常、期权体验与零散空投分享，非项目官号。）, @ross_dallbricht（CryptoWiener 创始人个人号，运营既有 NFT/虚拟电视台，非早期新打新项目。）, @MynerBtcMining（MBTC 代币已在 Solana/Raydium 上线交易,属已发币项目,且宣传话术高度同质、持币与挖矿产出不可核验,不收录。）, @SpiderPool_com（2014 年成立的老牌全球 BTC 矿池(约 8% 算力),正推进美股合并,无任何打新或可参与窗口。）, @UnityLabs_Tech（区块链外包与 SaaS 服务商,近期主推沙龙 CRM(GlowFlow),$YIN 计划指向 2027 Q1,无近期可参与发行。）, @crypto_ninjas（加密新闻媒体号(5.7 万粉、7.7 万推),仅发布新闻解读,无自身发行或参与入口。）, @OctoPeepsNFTs（2022 年老 NFT 项目,已完成发行并转向工具(Bocto、Octopin)与二级销售,无新发行窗口。）, @NftNoss（2022 年旧 NFT 号，最后一条停在 9 月且为盗号提醒；已长期停更，且没有可参与的新动作）, @baltexio（隐私跨链兑换已正式运营（个人账户已上线，并有合作伙伴路由），属于基础设施类，没有新开盘或打新机会）, @ZombabieZ_nft（2022 年 NFT 早已 mint 完毕，当前推文卖周边并介绍扑克、街机小游戏，不是极早期项目）, @Companeons（2024 年 NFT 项目，Phase1 已完成约 2000 个，Phase2 预售自 9 月起循环发帖，官号最新动态停在 9-30，不属于极早期且当前无新进展）, @solskypilots（2024 年的 Solana NFT 集合，mint 与 MystiKeys 体系早已运行，近期推特只是每天发两条 GM/GN 互动文案，不属于极早期）, @repponet（代币已上线，并有真实收入（Eval API 年化约 $381K，持续回购销毁），属于成熟已发币项目，不符合极早期）, @OnchainBridges（2022 年的 NFT 互操作基础设施账号，推特主要是主持 Twitter Space 和行业评论，没有发行、预售或可参与的新开盘）, @UniFy_io（2023 年的电商建站平台；官号原创极少（最近两条分别在 8 月和 4 月），以转推为主，定位是电商基础设施，不属于极早期打新）, @GoatzNFT_（2022年老NFT项目，已运行4年并做多链迁移，非极早期，无新开盘。）, @perptools（DEXTools官方永续DEX，产品早已上线并进入 Season 2 积分，非极早期打新。）, @ShiniRealms（2023年老NFT项目，官网mint已开放，近期内容全是 giveaway，无新开盘。）, @TheChillBugs（自家NFT已发行并发放版税分红，无自身新开盘，仅帮他方mint送GTD。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3064)：ufNext=1515, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
