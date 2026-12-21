# RESULT R3279

- 时间：2026-12-21 10:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 49（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 22）
- GetXAPI: balance_total 122.916 -> 122.868 | spendUsdEst≈0.0470
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2914 -> 2964 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=2 nonNft=2 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=16)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2909126)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (12): @charge_（Prest 生态的成熟项目官号，推文只谈 $ANT 行情与自家信用卡推广，没有打新或预售计划，不是极早期项目。）, @L0GURT（个人号，推文只有表情、图片、视频和玩梗，没有项目定位，也没有任何发行预告。）, @migo5468（个人 NFT 玩家账号，只称赞或体验 Pixelateids 等第三方，不是项目官号。）, @CypherPunksArt（CypherPunks 每日从零拍卖已持续 143 天，属长期运行 NFT 项目，不是极早期新盘。）, @DamianoNotes（AI UGC 内容增长类 KOL 个人号，推文推广 AI 工具与教程，无加密项目或发行预告。）, @sightxyz（官方号且极早期，但 $SIGHT 已发币上线并发 LP（Dex Paid 15k），按规则已上线项目不收录。）, @austinellismohr（科研人员个人号，内容为生物神经元 NOR 门论文，与加密发行无关。）, @GuillaumeAIinSF（Left to Solve 为 AI 数学证明基础设施，非加密打新项目，且无代币或预售预告。）, @SolRanch（Solana 游戏已上线并流通 RANCH 代币、开放多期活动，属已发币游戏，按规则不收录。）, @runeworldfun（RuneWorld 已开服多人像素 RPG 并流通 $RUNES、1000 持有者，属已上线游戏，按规则不收录。）, @spinor_（个人观点型 KOL 账号，推文为行情与公链评论，无自有项目或发行预告。）, @spinor_（该账号是个人观点、KOL 类账号，置顶简介中的 @montraXYZ、@cashcat_token 只是其提及的项目。该账号本身没有发布任何 mint、预售或 whitelist 预告，也不是项目官方账号，只会对行业、L2 以及代币化 alpha 发表评论；此外，Elysium 相关线索也不满足「on testnet 或公布具体部署」的条件，因此不收录。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3280)：ufNext=2964, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
