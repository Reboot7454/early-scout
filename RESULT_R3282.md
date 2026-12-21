# RESULT R3282

- 时间：2026-12-21 12:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 117（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 3、Mentions 2 + 候选复核 68）
- GetXAPI: balance_total 122.669 -> 122.544 | spendUsdEst≈0.1150
- smartFollow: {"calls": 17, "newHits": 10, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3064 -> 3114 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=41 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2905052)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @instarbuilds（这是极早期的 AI 机器人自建账号，12-20 才创建并有官网与图片更新，但未出现代币、mint 或可参与入口，因此先列入观察。）, @undertextapp（该项目极早期且有官网，但官方账号 0 条原创、只有 2 条转发，没有看到任何预告或参与方式，因此先列入观察。）, @omniriskio（小体量早期风险情报项目，官号目前只有行情风险科普帖，未发布任何上线、mint 或等待名单信号，先列观察。）
- reject (31): @PlaySixM（GTA VI 多人服务器项目已上线并已发 $SixM 币，内置 pooop.fun 发射台已可用，属于已发币的游戏项目，不再属于早期打新。）, @leosanelli（a16z 投资合伙人个人账号，属于个人号或投资机构人员，并非项目官方号。）, @Sofi_Shvets（创业者个人账号，发 AI 产品与招生内容，属于个人号。）, @galileilabsFV（该项目是形式化验证与验证式代码生成 AI 研究公司，属于基础设施或 AI 实验室，没有代币和参与入口。）, @VerticalxAI（该公司是 AI 初创项目，目前只有招聘内容，没有代币与参与机制。）, @PersimLabs（该项目是机器人灵巧智能公司，刚宣布 1200 万美元种子轮，与加密打新无关。）, @BOMaterials（传统塑料与复合材料加工供应商，内容为材料科普与报价，与加密完全无关。）, @migo5468（个人 NFT 玩家/KOL 账号，只是在推广别人的 Pixelateids 项目，非项目自己的官方账号。）, @perptools（这是 DEXTools 的官方永续合约 DEX，项目从 2024 年就已上线，$TOOLS 已经发币，并正在申请被 CMC 收录；它不是极早期项目，不符合新收录门槛。）, @tudum（该账号有 0 条推文、8 个粉丝，没有简介和官网，也没有任何项目主体信息，因此无法确认它是项目官号。）, @Forma_Robotics（这是 Solana 上的机器人 RaaS 基础设施项目，不属于打新或发射台；而且它在 3 月公告称内部遇阻、进度停滞，近期也没有新预告，因此不在收录品类。）, @AdamWeitsman（这是个人号（实业家、NFT 收藏家），推文内容是节日抽奖和收藏晒图，不是项目官号。）, @OxSimpleFarmer（这是个人 KOL 兼创始人号，$stonkbroker 等代币早已存在；SOLO Vaults 属于既有产品的审计迭代，而且没有项目官号的 mint 预告，因此不是极早期新收录。）, @caleb_banister（这是 LayerZero 联合创始人的个人号，推文稀疏且内容是闲聊，不是项目官号。）, @MrBlack4384（这是个人艺术家兼收藏者号，The Eyes 属于已有的 BTC Ordinals 作品，没有新的发行预告。）, @arilitan（这是前 LayerZero COO 的个人号，推文只是投资感叹和转发，不是项目官号。）, @CminerB0x（这是空投猎人兼 KOL 的个人号，内容是第三方免费 mint 汇总和 GTD 任务抽奖，不是项目官号。）, @amiasmg（这是 QED Investors 合伙人的个人号，内容是 fintech 和 VC 观点，与打新无关。）, @QEDInvestors（老牌 fintech 风投机构官号，非可参与的打新项目方，无任何发行或参与线索。）, @Bakxys（LayerZero 高管个人号，内容为自家已上线产品宣传，非独立可打新项目。）, @LayerZero_Labs（LayerZero 主体官号，ZRO 早已发币流通，属成熟老项目，非极早期。）, @blakecduncan（Alchemy 工程师个人号，只聊以太坊基础设施技术，非项目发行方。）, @LoopScale（已上线运营的 Solana 信贷协议，金库与借贷正常运行，非极早期打新。）, @HalseyHuth（个人号（MoonPay/PayBox 成员、前投资人），不是项目官方推特。）, @PayBox（AI agent 钱包已在 iOS/Android/桌面/Web 全面上线，4.5 万关注，属成熟产品非极早期。）, @369GameStudios（ApeChain 上的游戏工作室（BLIGHT），游戏已于 11 月上线且当前暂停，游戏类不收。）, @a_g_e_n_c（Solana 上 AI agent 劳务市场，Desktop 客户端已上线并有真实交易量，属已运营基础设施而非极早期打新。）, @bull_and_bean（这是邀请制社群或 KOL 联名号，只发合作公告、抽奖和 Discord 活动，没有自有代币或 mint 预告，不符合新收录两条门槛。）, @ccshark64（这是个人 KOL 或开发者号（自称 nworldtech_ai 创始人），只评论其他 NFT 并使用工具，没有自有项目发行。）, @hoopaverse（这是个人 NFT 玩家或 KOL 号，内容为帮他人宣传、游戏推荐和日常闲聊，没有自有项目官方发行。）, @AcaiWars（这是 MAYC 持有者或 Web3 艺术家的个人号，唯一一条免费 mint 预告是在为第三方 @Meatmarkrh 引流，不是自有项目官号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3283)：ufNext=3114, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
