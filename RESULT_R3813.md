# RESULT R3813

- 时间：2027-01-01 19:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 127（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 106.674 -> 106.646 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1561 -> 1611 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=25 nonNft=22 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=36)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=392, bytes=3004845)

## 新收录 (2 张)

- xq-city｜XQCity｜@XQ_City｜台子/Meme｜focus:false｜links.x=https://x.com/XQ_City｜项目官号正在 X Layer 上搭建代币发射台，有 100 plots 和基于后量子签名的定位，处于建设期且仍可参与。
- inkboundsnft｜InkBounds｜@InkBoundsNft｜打新｜focus:false｜links.x=https://x.com/InkBoundsNft｜2026-12-29 新建的 NFT 项目官号，项目自述总量 1000 枚且尚未发行，属于极早期，仍可等待 mint 方式公布。

## 观察 / 拒绝

- watch (3): @DannyHongBlog（创始人个人号而非项目官号（项目为 @HumanBehindArt），且申请表单已暂停、官方更新未发，先列观察。）, @VarFND（Variational 生态基金会官号且极新，但 0 推文、无官网与任何发行/参与入口，暂列观察待官宣。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号正在做 TGE 前空投 Season 1（至 1 月中），closed beta 仍开放，TGE 定在 2027 年 Q1，属于极早期且仍可参与。）
- reject (20): @CryptoRunnersGG（官号虽明确 1/2 11:00 UTC 上线并有免费 demo，但自述「无 NFT、无自有代币」，属纯网页游戏，按规则游戏类不收。）, @drylinemix（个人艺术家/KOL 号，内容为绘画日常与个人项目宣传，非项目官方推特，按个人号不收。）, @WildLands__（浏览器游戏官号，仅介绍玩法与 Wiki，代币只是一句「soon」，无发行/参与入口，游戏类不收。）, @_bankr0bb3r（个人号，互动内容为抽奖送「spamburglar」与闲聊，无项目官方预告或发行信息。）, @whynotowen（Alpha 猎人 KOL 个人号，内容是他人项目（Wizart_INK、BlockBondETH 等）的早期清单，非项目自己的官号。）, @web3righteouss（非洲 Web3 营销/增长 KOL 个人号，0 条推文，无项目官方定位与任何发行信息。）, @ngundotra（SpaceX 工程师个人号，内容为 Starship/模型评测，属个人+基础设施，非可参与的项目发行官号。）, @BowenWang18（River AI 联合创始人个人号，发的是开源大模型/训练栈进展，属基础设施与个人号，不收。）, @Treggs6（个人账号（Seedplex 成员）并非项目官方账号，所提及 Launch to Seed 项目也只是第三方推广，没有官方账号的自行预告。）, @kaleidoswap（这是已上线的基础设施项目：RGB 钱包扩展 1.0 已部署到主网并开源，属于成熟产品和基础设施，并非极早期打新。）, @LiquidiumFi（已运营中的 BTC 跨链借贷协议，年借款量 583 万美元，属于成熟老项目，并非打新或极早期项目。）, @TheAntAcademy（这是 2022 年成立的 NFT 教育与数据分析社区，属于 KOL 类账号，还有 School of NFT 社区内容，并非极早期打新项目的官方账号。）, @Cxntury7（这是个人 KOL 账号，只是评论 Elysium、Montra、fomo 等，并不是项目官方账号，也没有自行发布预告。）, @DennisFurrer（这是个人开发者账号，主推 Elysium 上的 PvP perps（Atlas Arena 竞技场），按规则 perp 类项目直接排除，而且这不是项目官方账号。）, @susanryanlin（这是中文个人生活和读书类 KOL 账号，只是转发 TapeOut 相关日常内容，并非项目官方账号，也没有打新信息。）, @bitcoin2themars（个人KOL号（TapeOut生态布道者），只发哲思与转载内容，不是项目官号且无任何新预售或mint入口。）, @EMPEROR158519（TapeOut生态个人创作者号，发布Fusebox/TapeTape等自制作品与视频，非项目官号且无新开盘可参与。）, @xing8047（纯个人信仰型KOL号，推文为情绪表达与转推，无项目官号身份、无任何可参与发行。）, @0x_in4nn（个人内容号，推文围绕$BEM与TapeOut社区情绪，非官号，且BEM已发币上线不属早期可参与。）, @HausHoppe（比特币艺术家人号，主推OrdpoolSpace/#CAT21等已完成项目，最近官号更新停在2026年9月，无新预售可参与。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3814)：ufNext=1611, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
