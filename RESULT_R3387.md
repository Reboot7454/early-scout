# RESULT R3387

- 时间：2026-12-23 17:14 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.031 -> 116.031 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2080 -> 2130 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=363, bytes=2887565)

## 新收录 (2 张)

- matheonai｜Matheon｜@MatheonAI｜打新｜focus:false｜links.x=https://x.com/MatheonAI｜极早期官号（tw=0、fwing=0、有独立官网）被 Discord #alpha-1 捕获，定位为记录工作流供 AI agent 学习的早期项目，符合极早期官号收录。
- rates-exchange｜Rates Exchange｜@Rates_Exchange_｜挖矿｜focus:false｜links.x=https://x.com/Rates_Exchange_｜官号明示 Season 1 积分/返佣/推荐 12/28 当周开始并可提前参与，官方预告且仍可参与，入挖矿。

## 观察 / 拒绝

- watch (2): @Qavvixyz（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Solana 后量子基础设施官号，极早期（fwing=8）且官号发布 Launchpad 上线、无 launch fee 等可参与信息，符合打新收录。）, @HI_0001_（官号有CA与自建meme工具，但内容以研究长文为主，未见明确mint/发射预告）
- reject (30): @Taoniovo（个人号，内容为 Elysium Machines 白名单申请与挖矿心得，非项目官号。）, @Machiz（Lightspeed VC 高管个人号，内容为投资观点与公司网站营销，非打新项目。）, @PlayAstrocade（AI 游戏平台，属游戏类且已上线运营，按规则游戏不收。）, @Chinasuck（个人号，仅转发 shhhhh 铭文/空投领取，非项目官号。）, @PatkaBK（个人号，仅转发 $shhhhh 空投领取，非项目官号。）, @haimian_8（个人号，内容为零散空投领取与互动，非项目官号。）, @MetaBaz7（个人号，内容为 AI agent 日常与生态评论，非项目官号。）, @aaron_jiang（KOL/个人号，内容为免费 mint 与空投实测分享，非项目官号。）, @Auto_Router（AI 模型路由 SaaS 工具，无代币、无 mint 或打新计划，不属于加密打新。）, @Uni_Hexa（BTC 原生资产 DEX 已上线运营（v1.3.0、挂单系统），非极早期打新。）, @repponet（代币 $EVALBM 已在 Base 上线并持续回购，属已发币项目，非极早期。）, @ZKGraph（跨链发射台已在 Solana/Starknet 上线并已有代币地址，属已发币，非未开盘。）, @tudum（个人空账号，0 推文、无官网无简介，无任何项目信息。）, @heypcbai（AI 硬件/PCB 设计 SaaS 平台，无代币或打新计划，非加密项目。）, @mamo（个人理财/代币化股票 App，属运营中金融产品，非极早期打新。）, @Testnetly（测试网攻略聚合媒体账号（每日 Testnet of the day），非自身项目打新。）, @OndoPerps（Ondo 旗下已上线运营的永续合约平台，有稳定交易与奖励活动，非极早期打新。）, @Qgg1688（个人KOL/开发者分享号，非项目官号，无打新或发射台属性）, @ProprXYZ（已上线运营的prop firm平台，有营收与提现记录，非极早期）, @ethy_agent（AI交易产品已V3上线并收费运营，非极早期打新）, @0xhyperbet（已上线运营的博彩/游戏平台，持续抽奖活动，非极早期）, @Peplord（PulseChain生态内容/资讯号，非项目官号，无打新线索）, @xmaquina（已上线RCM Series 01募资的DAO，非极早期打新）, @CrusherHODL（PulseChain生态个人分析号，非项目官号）, @KrwqCash（韩元稳定币项目已上线GIWA测试网并有多方合作，非极早期打新）, @QRLedger（2017年成立的老项目，非极早期）, @hydra_ai_base（已发币($HYDRA)并上线交易、有FOMO团队标签，属已上线项目非极早期打新。）, @Super_Seeder（已发币($SEED)并持续回购、产品已运营，属已上线老项目。）, @bittensor（老牌已上线项目，官号仅转推无原创，非极早期。）, @clidotcloud（已发币($CLI)并上线staking、产品已生产发布，属已上线项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3388)：ufNext=2130, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
