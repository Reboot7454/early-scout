# RESULT R3782

- 时间：2027-01-01 03:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.168 -> 108.166 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 11 -> 61 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=396, bytes=3003695)

## 新收录 (2 张)

- pintoolx｜PinTool / Pinora｜@PinToolX｜台子/Meme｜focus:false｜links.x=https://x.com/PinToolX｜极早期 Solana 官号，刚在 Meteora DBC 上线手绘曲线发射台 Pinora，仍可使用参与。
- quberanetwork｜Qubera｜@Quberanetwork｜打新｜focus:false｜links.x=https://x.com/Quberanetwork｜极早期 DePIN 算力项目，官号 waitlist 开放、公有启动 coming soon，仍可参与。

## 观察 / 拒绝

- watch (3): @Treggs6（这是 Seedplex 创始人的个人号，账号在宣讲 Launch to Seed 的首发机制，但账号本身不是项目官方账号，也没有官方确认的 mint、白名单或时间窗口。）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 Elysium 上的极早期项目：AI agent swarm 运行时已经在链上 App 和 SDK 中实际部署并可供试用（无需签名即可 dry-run），并参加了 @Enter_Elysium Precompiles Hackathon。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 Pre-TGE 项目：官方 Pre-TGE 空投已经上线，Season 1 持续到 1 月中，AI agent closed beta 仍然开放申请，TGE 定于 2027 Q1，现在仍可参与。）
- reject (29): @isbaniaz（个人 NFT 收藏者/KOL，仅转发他人 WL 与抽奖活动，非项目官方号。）, @CGX0122（中文个人号，内容为零散项目点评与交互记录，非项目官方推特。）, @Shaq82080（个人社区号，做 Robinhood 链 NFT 抽奖与转发，非项目官方。）, @yalamega（个人社区主理人，为他人项目分发 GTD/FCFS 白名单，非项目官方号。）, @xiaosu998（个人中文一级信息 KOL，只提及他人免费 mint 链接，非项目官方号。）, @chaddu（线下夜场高尔夫俱乐部创始人个人号，非加密项目、无代币或链上发行。）, @L0STE_（Solana 开发者个人号，讨论抗量子签名进展，无项目发行或 mint。）, @VivekOnChain（Web3 研究与内容个人号，无自有项目或发行。）, @Leanboysol（代币已在 Solana 上线并可交易，属已发币项目，不在打新范围。）, @getmoonstone（宝可梦卡片扫描工具消费级 App，公测开放，但无链上代币、mint 或加密参与路径。）, @amiasmg（这是风投机构 QED 合伙人的个人账号，内容全是 AI 与 fintech 观点，没有项目发射或参与线索；LayerZero 标签属于关键词撞名。）, @SaimunSiam03（这是 TapeOut 社区内容创作者的个人号，主要发社区互动、活动和个人请求重返群组的内容，不是项目官方账号，也没有发射信息。）, @StarknetBro（这是批量定时发图和短句的泛 Starknet 迷因号（Good night、Diamond hands），不是项目官方账号，也没有任何发射或参与信息。）, @mallowdotart（Solana 数字艺术市场已经成熟运营：2026 年有 150+ 次更新、12 次上线，并推出钱包和 API，因此不是极早期打新项目。）, @QEDInvestors（这是全球 fintech 风投机构官方账号，内容为行业报告和创始人专栏，与打新无关，LayerZero 标签属于关键词撞名。）, @bestinslotxyz（这是 BRC20/BRC2.0 的维护方与 BISDEX 运营方，属于已经成熟的协议和交易所，不在极早期新发射范围内。）, @StarkMoustache（$STACHE 已经发币并交易 82 天，有 175 个持币地址，属于已上线的 meme，不符合极早期打新条件。）, @moonmininghe3（WAX 链上 2021 年已上线的老 NFT 挖矿游戏，处于既存运营阶段，非极早期打新。）, @Bakxys（LayerZero CBO 个人号，非独立新项目，且 LayerZero 已成熟上线。）, @Ducatstable（Ducat 主网与代币已上线，属已发币上线项目，不满足极早期未开盘条件。）, @LayerZero_Labs（LayerZero 官方号但项目已成熟、ZRO 已发币，非极早期打新。）, @blakecduncan（Alchemy 开发者个人号，非独立新项目发行。）, @sonsofsatoshi0（2024 年 Bitcoin 铭文老项目，近期无更新、无参与窗口。）, @LoopScale（Solana 借贷协议已上线成熟，多金库运行中，非极早期打新。）, @HalseyHuth（Moonpay/PayBox 成员个人号，非独立新项目发行。）, @PayBox（官号已是成熟上线产品（57.5万+用户、120万笔交易、获PayTech奖），非极早期且无 mint/预售/白名单/等待名单等可参与入口，属基础设施，按规则不收。）, @kleffew94（个人号（x402 共同作者、前 Coinbase），非项目官方推特，近期仅个人观点与转发，无任何新项目/发行预告。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官方推特，无自有新项目、无 mint/预售/白名单等可参与信息。）, @arilitan（个人号（LayerZero 前 COO、The Athletic 前 CPO），非项目官方推特，无任何新项目或 mint/预售预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3783)：ufNext=61, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
