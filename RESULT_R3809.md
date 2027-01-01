# RESULT R3809

- 时间：2027-01-01 17:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 123（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 48）
- GetXAPI: balance_total 107.067 -> 107.047 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 8, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1361 -> 1411 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=19 nonNft=16 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=33)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2998118)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @conesdotfun（项目型官号但建号仅两日、0 推文、无简介无官网，官号自己尚未发声，暂列观察不建卡）, @Treggs6（个人号，讨论Launch to Seed机制，非项目官号且无自身mint/预售）, @InkBoundsNft（零推文零关注，无任何官号预告或参与信息，仅列观察）
- reject (21): @OnlyZen_PK（个人KOL/社区负责人账号，虽自称项目创始人但通篇是行情吐槽与他人项目新闻，无自身官号预告）, @EthanReidMorro（个人账号，内容全是 Grok 5 / SpaceX 相关讨论，无任何加密项目或发行预告）, @taycaldwell（个人账号，宣传 Grok 5 beta 申请与 Grok Bot 限额，属AI产品非加密打新项目）, @ngundotra（SpaceX Starship 软件负责人个人号，推文围绕 Grok 5 评测，无加密发行预告）, @BowenWang18（River AI 创始人个人号，内容是 AI 训练栈与开源模型发布，属基础设施且非代币发行）, @JasonKCornelius（国防初创 Perseus Defense 创始人个人号，做反无人机导弹硬件，与加密打新无关）, @CryptoProwess（个人收藏家/KOL 账号，谈 Bitcoin 铭文与 CC0 观点及转发 OnChainMonkey，非项目官号）, @CryptoRunnersGG（游戏项目官号（像素闲置RPG），官号明示无NFT无自有代币，按游戏类排除）, @drylinemix（艺术家个人账号（自称 @bitrotz 创始人），以插画/日常为主，非项目官号）, @BitcoinMinerPak（巴基斯坦矿机经销商/科普号，非项目官号，无代币或打新动作）, @sonsofsatoshi0（Ordinals/BTC老项目，已上线运行，非极早期）, @luciaprotocol（已发币$LCI并开启空投、TGE定于Q1 2027，属已上线项目）, @TheAntAcademy（NFT教育/分析KOL号，非项目官号，无打新动作）, @solana_sailor（Solana内容KOL号，非项目官号，无mint或预售）, @DennisFurrer（个人号，Atlas Arena为perpme类永续合约产品，按规则硬排除）, @EMPEROR158519（TapeOut生态个人/社区号，非项目官号，无新mint动作）, @misaENFP（OKX品牌经理/KOL个人号，非项目官号，无打新动作）, @Cxntury7（个人KOL号，只是看好 Elysium/Montra 与 Blob 叙事，非项目官号、无自营发行与可参与入口。）, @xing8047（个人号（TapeOut 社区粉丝向内容），无项目官号身份、无发行或铸造预告。）, @0x_in4nn（个人号，宣传已存在的 $BEM 与 TapeOut 社区，非官号且已发币，不满足极早期仍可参与。）, @HausHoppe（个人开发者账号，OrdpoolSpace 已上线并提供免费工具，无新开盘/铸造或可参与早期机会。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3810)：ufNext=1411, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
