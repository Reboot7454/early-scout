# RESULT R3232

- 时间：2026-12-20 11:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 65（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 2 + 候选复核 30）
- GetXAPI: balance_total 126.325 -> 126.258 | spendUsdEst≈0.0630
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 564 -> 614 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=7 nonNft=5 | keywordSentToDs=5 | nonKwSentToDs=10 (probed=23)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2944102)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @xlayer（0 推文、无官网简介，仅被第三方 @coinop_tape 链接提及，官号未发声。）
- reject (14): @mecalor0x（土耳其 NFT 打新 KOL 个人号，内容是转述他人 mint/免费铸造心得，非项目官方推特）, @Invent_A_Story（2014 年老个人号，艺术收藏者分享自己参与的免费 mint，非项目官方推特）, @csp88g（个人账号，自述在 noir_wallet / rhea_finance 做增长，内容为 Zcash 科普与推广，无自有打新项目）, @0xBANDAL（Monad 社区个人号，9 万余推文多为喊单闲聊，无项目主体与可参与发售）, @wormandwalnut（个人 AI 艺术账号，连续发图无文字、无项目/合约/参与入口，不构成打新标的）, @VerticalxAI（AI 工程人才公司（融资 1500 万美元），招聘为主，非加密打新/发射项目）, @peterdolan（Vertical 创始人的个人号，内容为融资与招聘宣传，非独立项目官号）, @authenticexit（连续创业者个人号，讨论 AI 产品 uncensored.com，无打新/铸造要素且长期低活跃）, @worglprotocol（代币与 Solana 程序已上线运行（有持有者与 vault、已按请求收费），属已发币存量项目而非未开盘极早期，且方向偏支付基础设施）, @adammcdan（IBM 产品市场个人号，讨论 IBM Bob 等 LLM 话题，与加密打新完全无关）, @perptools（DEXTools 官方永续 DEX，已成熟运营并推 Season 2，不属极早期可参与打新。）, @flarememecoins（Flare 链上数据追踪与资讯账号，非发射项目本身，无自身早期 mint/参与点。）, @OrdDropz（Ordinals 平台号长期运营，近期仅转发推广他人拍卖，无自身极早期 mint 预告。）, @csigmafinance（稳定币收益与信贷池平台，产品已成熟运营，无极早期 mint/白名单参与点。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3233)：ufNext=614, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
