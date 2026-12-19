# RESULT R3192

- 时间：2026-12-19 15:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 116（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 129.356 -> 129.235 | spendUsdEst≈0.1140
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1681 -> 1731 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=424, bytes=2948384)

## 新收录 (3 张)

- callbackdot｜callback.｜@callbackdot｜打新｜focus:false｜links.x=https://x.com/callbackdot｜这是 AI 面试陪练产品的官号，有独立官网且 early access 仍开放；仅有 9 条推文、全为视频演示、粉丝 1，属极早期可参与项目。
- gennook｜GenNook AI Platform｜@GenNook｜打新｜focus:false｜links.x=https://x.com/GenNook｜GenNook 官号明确写 launching soon 并开放 waitlist，有独立官网与多条 AI 生成演示视频，属仍在早期、可以参与的项目。
- nyxshield-onlin｜NyxShield｜@NyxShield_Onlin｜台子/Meme｜focus:false｜links.x=https://x.com/NyxShield_Onlin｜官号自建、极早期（2 关注、2 推文、当日新建），自报 19:00 UTC 首发并可参与，符合「官号+极早期仍可参与」两条门槛

## 观察 / 拒绝

- watch (2): @mysterymeat（个人号披露 @0x4Mica x402 按次付费 RPC 关测开放报名，需转查项目官号再定。）, @OrdDropz（Ordinals 发射台/市场平台号，创建一年余、原创仅 4 条且无自家新盘预告，多为转推他人合集，暂列观察。）
- reject (29): @kus_inaa（个人 NFT KOL/Space 主持号，只参与转发他人项目（Nylum、NoodleFi），非项目官号。）, @cruelhandeth（Ink 生态个人从业者号，谈 Kraken Launch/生态基金，非新项目官号。）, @blitzkrieg1999（个人号，原创极少且均为转推/allowlist 参与记录，无项目官号属性。）, @MazeOfGains（已在运行过的链游（Maze of Gains，从原链迁至 Ink），按规则游戏类不收。）, @saprmarks（Anthropic 安全研究员个人号，内容是 AI 安全政策讨论，无加密发行。）, @guillaume_boni（个人创始人号，为儿童 AI 产品 Marble 宣传，非加密打新项目。）, @alecwilcock（ElevenLabs 营销员工个人号，内容为 AI 音频产品推广，非加密项目。）, @srijitiyer（斯坦福 AI 研究学生个人号，讨论模型能力演示，无加密项目。）, @harborframework（开源 AI agent 评测框架官方号，属基础设施且无代币/打新动作。）, @LayerZero_Labs（LayerZero 官方主号只公告用国库增持 ZRO，项目成熟且代币已流通，不是极早期打新。）, @DogiDrc20（DOGI 是 2023 年发行的 Dogecoin 首个 DRC-20 社区代币，持有者上万，属已上线老项目。）, @Amoh_AI（这是医疗与生物 AI 研究公司的官号，只有招聘和 NeurIPS 露面，没有白名单、预约或打新入口。）, @FristResearch（Frist 是 AI 训练环境与评测基础设施公司，官号只发布研究博客，没有预告图、视频或可参与入口。）, @DiscoveryAlert（这是澳洲矿业与 ASX 股票资讯订阅号，预告的是股票提醒和早鸟订阅折扣，属股票行情类，非加密打新。）, @Irregularheadss（Irregular Heads 的 3222 个 NFT 已于 9 月完成 freemint 并全部 reveal，属于已上线、已过的项目。）, @caleb_banister（这是 LayerZero 联合创始人的个人账号，只有零散日常推文，不是项目官方账号。）, @arilitan（Ari Litan 是前 LayerZero COO 的个人生活账号，原创仅 2 条，不是项目官方账号。）, @amiasmg（QED 投资人个人号，非项目官方号，无早期发行或可参与入口）, @QEDInvestors（老牌风投机构官号，非极早期加密打新项目）, @Bakxys（LayerZero CBO 个人号，LayerZero/ATLAS 已上线，非极早期打新）, @blakecduncan（Alchemy 员工个人号，讨论以太坊/ERC 技术，非项目官方发行号）, @LoopScale（Solana 链上信贷协议已成熟运营（3.6 万粉、产品在线、代币已存），非极早期）, @HalseyHuth（PayBox 团队成员个人号，内容为个人观点与投递，非项目官方发行号）, @PayBox（PayBox 产品已在 iOS/Android/Desktop/Web 上线、4.5 万粉，非极早期且无新发行）, @omniriskio（AI 行情风控分析产品号，推文停在 6 月，无发币/预售/发射预告，非打新标的）, @ohalo（农业生物技术公司（杏仁、草莓育种），与加密打新完全无关）, @nairaprop（尼日利亚 CFD/自营盘（prop firm）推广号，成立一年余、非加密打新，无代币/mint 或早期参与窗口。）, @ryanzarick（LayerZero 联合创始人/CTO 个人号，LayerZero/ZRO 已发币上线属老项目，仅路线图发言无 mint 或参与入口。）, @SoftSyncAI（纯 Web2 的 AI CRM SaaS，已在 Product Hunt 正式上线并开卖，无代币/mint，非加密打新标的。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3193)：ufNext=1731, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
