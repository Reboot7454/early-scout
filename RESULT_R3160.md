# RESULT R3160

- 时间：2026-12-18 23:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 62（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 131.865 -> 131.8 | spendUsdEst≈0.0600
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 81 -> 131 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=7 nonNft=4 | keywordSentToDs=3 | nonKwSentToDs=9 (probed=26)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=429, bytes=2933918)

## 新收录 (4 张)

- kurakens｜Kurakens｜@kurakens_｜打新｜focus:false｜links.x=https://x.com/kurakens_｜官号极早期（仅 5 推、fwing=1、建于 12-18），两条原创推文均为视频预热，明确 5,555 枚 Kraken NFT 将落在 @inkonchain，Discord 的 alpha-1 频道已捕获。
- soulmaxxer｜maxxer LLC｜@soulmaxxer｜打新｜focus:false｜links.x=https://x.com/soulmaxxer｜官号介绍明确写有 666 枚 Solana freemint.exe（免费铸造）以神形文件发布，项目极早期（fwing=10、建于 12-11），官号仍在发布预热图像，仍可参与。
- playsunkfall｜Sunkfall｜@playsunkfall｜打新｜focus:false｜links.x=https://x.com/playsunkfall｜官号已确认 Robinhood Chain 免费 burn-to-mint 开放且仍有名额，项目极早期、仍可参与。
- inknecks｜Inknecks｜@inknecks_｜打新｜focus:false｜links.x=https://x.com/inknecks_｜官号确认 @inkonchain 免费 mint，WL 开放中且有 GTD 名额，极早期仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (8): @MazeOfGains（游戏已上线运营数月（玩家烧钥匙、跑悬赏），本轮仅宣布迁移到 Ink 且“soon”，既非新发币也无铸造，属于已上线游戏。）, @playwarband（$WARBAND 已发币上线并可提现交易（pump 地址已公开），属于游戏代币已发布，无早期打新窗口。）, @Duskland_sol（官号已宣布“We are live”并公开代币合约，游戏与代币均已上线，属已发币游戏。）, @ethcforg（5123 关注、2090 推的以太坊公共基础设施机构号，内容为升级与 PQ 科普新闻，不收。）, @coldifl（Intelligence Factory 联合创始人个人号，发机器人触觉数据和行业观点，非项目官号。）, @chexx_bet（2024 年就上线的加密博彩平台，与 ESL/水晶宫合作，日常任务式促销，不是极早期打新。）, @RonGabrisko3（Databricks 的 CRO 个人账号，仅 2 推，谈公司营收，与加密打新无关。）, @Cayden970207（4731 关注、3182 推的个人 KOL 号，主发 Claude/Gemini 与像素技能教程，个人号不收。）
- 404/失效 (4): @ScrapCage, @oonacompany, @BARRIERest2026, @bunsbunsclub
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3161)：ufNext=131, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
