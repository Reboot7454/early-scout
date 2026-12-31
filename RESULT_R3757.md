# RESULT R3757

- 时间：2026-12-31 15:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 108.617 -> 108.613 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 24, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1878 -> 1928 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=5 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=405, bytes=3010632)

## 新收录 (1 张)

- binkpad-fun｜Bink｜@binkpad_fun｜台子/Meme｜focus:false｜links.x=https://x.com/binkpad_fun｜官号发布 X Layer 上对话式代币发射台预告「Coming soon」，极早期且仍可参与，符合收录门槛。

## 观察 / 拒绝

- watch (4): @Treggs6（创始人个人号提到 Seedplex 的 Launch to Seed 上新 @Gableguardians，但自身非官号，待核对该发射台与新项目官号后判断。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 极早期官方发射台（账号 2026-11-30 建、23 条推），仍可自主发币建盘，Uniswap v4 建盘+锁流动性+创作者分佣。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号明确 Pre-TGE：$LCI 空投 Season 1 与 closed beta 均可参与，TGE 定于 2027 Q1。）, @IQLabsOfficial（这是项目官方号（链上铭文协议、IQ Pages、Agentnet），但铭文和墓地已经上线并免费开放，推文只是问是否扩展到 BNB Chain，没有看到新一期 mint 或发射的预告，因此先列入观察，暂不建卡。）
- reject (24): @MrMetaMask（BAYC 相关个人段子号，无项目方身份、无新盘或 mint 预告。）, @cuysheffield（Visa 加密实验室负责人的个人号，谈行业与 vibe coding，无自有打新项目。）, @0xnag1（个人 KOL 号，发 Claude Pro 抽奖和行情吐槽，无项目发行。）, @Miacrypta（个人 builder 号，内容为生活随笔和 SmartX 已上线活动推广，无新盘或 mint 预告。）, @spark888（个人交易员/KOL 号，只聊 X Layer 打狗心得与交易所合规。）, @Opeshsingh（传统矿业设备租赁、进出口咨询商业号，与加密一级打新无关。）, @newgodev（个人安全研究员的 GitHub 工具分享号，无项目发行或参与入口。）, @prismprotocolhq（主网与 PRISM 代币均已上线流通、工具已付费商用，非极早期打新。）, @zksecurityXYZ（密码学安全审计公司官号，无代币/打新活动，属基础设施服务商。）, @0xTugg（个人账号（pair.fund 开发者），非项目官方推特，无打新预告。）, @noir_wallet（隐私钱包产品已上线至 v2.3.2，属基础设施，无打新/早期参与入口。）, @chulunyang1（个人羊毛/KOL 号，仅转发 Xons Family 邀请码，非项目官方推特。）, @syntral_（AI Agent 目录产品已上线，非加密打新项目，无代币与参与机制。）, @AnubisLayer1（EVM L1 主网自 4 月起运行约 9 个月、生态与交易量成熟，非极早期。）, @ZeroScanNet（LayerZero Zero 链的社区区块浏览器工具号，非项目官方推特，无打新。）, @bitcoin2themars（个人 KOL/行情博号，转发 TapeOut $BEM 社区内容，非项目官方推特。）, @Im_zo_sol（个人开发者号（自称创意程序员、IQ Labs 创始人），并非项目官方号，推文讲的是自建小工具和铭文墓地，没有可参与的新盘预告。）, @mfanyu17（个人行情分析号，大量发 BTC、ZEC、SOL 行情评论，并非项目官号，也没有任何可参与的早期打新内容。）, @mrchrismast_（这是空投策略内容创作者（KO​L），推文都在讲第三方项目任务（RealFin、River、rarelist、Variational），并非项目自己的官方推特。）, @Mdzakirhossenbd（这是个人社区成员或 KOL，持续为 TapeOut 做二创内容并称 Ryan 为 leader，并非 TapeOut 官方号。）, @Fantoumi（这是个人艺术家账号（Shibu Doge Puppets 画师），$SHIBU 已经发币并产生创作者分成，属于老项目个人号；Shibu World dapp 也没有开盘动作。）, @EMPEROR158519（这是社区成员的账号，原创推文只有 5 条，其余 16 条是转推，主要为 TapeOut 制作二创视频，并非项目官方推特。）, @redemptionarcc（这是 pump.fun 个人喊单号，内容都是为已上线的 Solana meme 币（如 XkeTXo…pump、D4Cz…fun）喊单宣传，既不满足『极早期、仍可参与』，也不是项目官方账号。）, @Chinedux8ia（这是尼日利亚 Enugu 本地社会、财富话题的个人号，bio 只泛泛提到 crypto，推文与加密打新完全无关。）
- 404/失效 (3): @https, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3758)：ufNext=1928, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
