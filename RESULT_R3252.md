# RESULT R3252

- 时间：2026-12-20 21:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 113（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 3、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 125.146 -> 125.025 | spendUsdEst≈0.1110
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1564 -> 1614 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=47 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2934712)

## 新收录 (3 张)

- athohq｜Atho｜@AthoHQ｜挖矿｜focus:false｜links.x=https://x.com/AthoHQ｜量子抗性 PoW 链 Atho 官号，主网定于 2027-01-01 启动，仍处极早期且可提前准备参与。
- ikuzorh｜Ikuzo｜@IkuzoRH｜打新｜focus:false｜links.x=https://x.com/IkuzoRH｜Ikuzo 官号确认 444 个 Ikuzo 当日（12/20）在 OpenSea（Robinhood Chain）免费 mint，先到先得，前 222 个 EVM 地址进白名单，仍可参与。
- seedsexchange｜Seeds Exchange｜@SeedsExchange｜台子/Meme｜focus:false｜links.x=https://x.com/SeedsExchange｜自托管交易所官号，明确「coming soon」并开放 Discord/Zealy 报名，极早期可参与。

## 观察 / 拒绝

- watch (3): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期代币发射台 PAWUP 官号（54 粉、13 条推文），持续展示创建、交易、毕业并在毕业时锁流动性的流程，仍处早期可参与。）, @icchaxyz（Colosseum 获奖的资本市场协议，但官号仅称 private beta，无公开参与入口。）, @privora_xyz（Solana ZK 永续协议，Colosseum 获奖，但仍在 devnet，无公开打新入口。）
- reject (28): @MSKxWeb3（NFT内容创作者/合作经理个人号，时间线为转推与自办抽奖（送别人NFT名额），无自有待发项目官号。）, @Kennetoshi（个人艺术家账号，推文为自己作品与Lil Monbirdies赠品抽奖，属个人号而非可参与的极早期打新项目官号。）, @Raiyweb3（NFT/AI 画师兼 Alpha 喊单KOL个人号，内容为WL互推与闲聊，无自有项目官号与自身参与动作。）, @TheLastVvder（NFT收藏者/资深KOL个人号，内容为合作抽奖与行情感想，无自有待发项目官号。）, @ZaraBennettNFT（推广引流号（bio 写明 DM 接推广），全部推文替他人账号送GTD，无自有项目与官网，不满足两条门槛。）, @Uthymann（纯个人账号，时间线为GM打卡与「迁移到新号」公告，无项目定位、无官网、无任何预告。）, @noetic_empath（MEKU 创始人个人号，反复刷 $MEKUSI 的 pump.fun 合约，代币已发币上线，属个人号+已上线。）, @MEKU_SI（项目官号但属 AI/脑机接口基础设施，且 $MEKUSI 已在 Solana 发币上线，命中「基础设施」「已发币上线」排除项。）, @jlcjak（硬件工程师个人号，只发开源小工具/Backplane 演示与「造声学相机、桌面MRI」，非代币或打新项目官号。）, @Ugbuericsam（个人研究与 newsletter 作者（GameGains 商务），内容为宏观/市场长文与生活贴，无项目官号与可参与动作。）, @KasGateHQ（Kaspa 支付和 402 API 基础设施，Mainnet Beta 已于 12/19–20 上线，无代币 mint 或打新参与点，属基础设施不收。）, @Albertardira_（2010 年注册的个人账号，只发布 GIWA 测试网交互内容和 make.fun 零散内容，非项目官方。）, @caleb_banister（LayerZero Labs 联合创始人个人账号，非项目官号，无打新信息。）, @larionewlife（个人 Web3 开发者账号，内容是对 NORI（GIWA）和 HexLion 等第三方项目的测评与推广，非项目官方。）, @freedom_browser（去中心化浏览器产品，仅公开 TestFlight 与 €410k 融资进度，无代币/mint 打新入口，属基础设施不收。）, @arilitan（个人账号（前 LayerZero COO），近半年仅两条闲聊原创，无项目官方信息。）, @bunkronstark（Starknet 社交与市场产品，BUNKR 代币已存在并被要求锁仓（1M BUNKR 换认证），属已发币上线产品，不收。）, @amiasmg（QED 投资人个人号，非项目官号，无打新内容。）, @QEDInvestors（传统 fintech 风投机构官号，非加密打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号。）, @LayerZero_Labs（LayerZero 官方实体号，已发币上线，非极早期打新。）, @MynerBtcMining（已在 Solana/Raydium 发币上线，且为挖矿类项目，非极早期打新。）, @blakecduncan（Alchemy 工程师个人号，非项目官号，无打新内容。）, @AttentionMining（已发币 $ATTN 的营销广告平台，非极早期打新项目。）, @LoopScale（Loopscale 为已在 Solana 主网上运行的订单簿借贷协议，产品与金库交易持续运行，已非极早期打新窗口。）, @HalseyHuth（HalseyHuth 是 Moonpay/PayBox 成员的个人 KOL 号，并非项目官方推特，且无任何打新或预售预告。）, @PayBox（PayBox 官网与应用商店均已正式上线，属已发布产品，没有 mint、预售或白名单等早期参与入口。）, @omniriskio（OmniRisk 官号自 6 月起停更，只有纯文字观点帖，无官网、无产品入口，也没有任何发行或参与预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3253)：ufNext=1614, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
