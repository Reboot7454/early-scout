# RESULT R3629

- 时间：2026-12-28 21:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 157（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.524 -> 111.505 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1712 -> 1762 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=448, bytes=3051149)

## 新收录 (6 张)

- mytixspix｜Mytixs Pix｜@MytixsPix｜打新｜focus:false｜links.x=https://x.com/MytixsPix｜项目官号极早期（仅1推、fwing 3），官宣 Experimental Freemint 且 Allowlist 正开放可参与
- deepminersink｜Deep Miners｜@DeepMinersINK｜打新｜focus:false｜links.x=https://x.com/DeepMinersINK｜项目官号极早期（仅2推、fwing 16），官宣 coming soon 于 Ink / @hookitfun，Token+NFT 机制清晰仍可参与
- capedcult｜CAPED｜@capedcult｜打新｜focus:false｜links.x=https://x.com/capedcult｜项目官号极早期（仅3推、fwing 3），官宣 2027-02-02 免费 mint on Robinhood Chain，仍可参与
- pairdotfund｜PAIR｜@pairdotfund｜台子/Meme｜focus:false｜links.x=https://x.com/pairdotfund｜官方号确认的 Uniswap v4 hooks 多资产发射台，正扩展到 GIWA Sepolia 与 LitecoinVM 测试网，早期仍可参与。
- thelastbitcoin｜Shitcoin: The Last Bitcoin｜@thelastbitcoin_｜挖矿｜focus:false｜links.x=https://x.com/thelastbitcoin_｜官方号明确 1 月 1 日午夜 EST 在 Etchy 首发比特币 Rune，可买可挖矿，极早期仍可参与。
- jangivillage｜JangiVillage｜@JangiVillage｜GIWA｜focus:false｜links.x=https://x.com/JangiVillage｜官方号刚在 GIWA Sepolia 测试网上线基于 Ammora SDK 的代币发射台，早期可参与，属 GIWA 生态。

## 观察 / 拒绝

- watch (3): @HumanBehindArt（新官号有独立官网但 0 推文、无任何 mint/预售/白名单公告，信号不足，本轮列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期代币发射台，测试网已全面开放仍可参与创建/交易）, @SkewTrade（官方产品号但 0HTE 等已 live、只有积分与推荐活动，无 mint/预售可参与）
- reject (25): @SHGFees（个人收藏/推介号，非新项目官号，内容为已上线老项目 LT3 NFT 的转评）, @kryptochay（个人 NFT 投资 KOL，仅转送他人项目（Miami Nights）抽奖，无自有新项目官宣）, @9Xvenom（个人研究/KOL 号，发布 early alpha 清单与空投排行，非项目官号）, @Noman890zzz（个人 NFT KOL，做 GTD/FCFS 抽奖与展示，非项目官号）, @0xdefidaniel（个人交易吐槽/日常号，无项目方身份与新项目预告）, @GaonaEliza55939（SIDE B 为项目官号，但 $BSIDE 已在以太坊发币上线，按「已发币上线不收」排除）, @Oringold_（CAS20 标准科普/叙事型 KOL，非项目官号，不属可参与打新）, @ethnimbus（以太坊共识/执行客户端团队，基础设施非打新）, @BruceBlue（个人创业者/TapeOut 社区号，非具体项目打新）, @extendedapp（Perp DEX 已发币上线，XTEN 空投/销毁进行中，非极早期）, @Jackie1101081（个人创始人/游戏 AI 号，属个人号非项目官号）, @tickerspring（代币化股票收益协议已发币上线并有 CA，非极早期）, @bitcoin2themars（TapeOut 创始人个人号，非具体项目官号）, @spongemochi（个人 TapeOut builder 号，AI agent 项目但非明确招募/预售）, @longbowlend（Robinhood Chain 借贷协议已上线运行，属 DeFi 基础设施非打新）, @D2_Finance（链上多策略衍生品基金，2023 年已上线运营，属已上线运作项目而非极早期可参与打新。）, @_itzsammy（个人账号，仅发医保/税收等时政吐槽，无任何项目或打新线索。）, @gmharryyy（个人 KOL 号，内容为行业爆料与职场评论，非项目官方账号。）, @maksimmoon（个人号，仅为其在 DogeOS 测试网做的小游戏宣传，游戏类与个人号按规则不收。）, @ShadooowOnX（剪辑访谈视频的转发搬运账号，无项目、无发行或参与入口。）, @EMPEROR158519（TapeOut 社区个人成员，提出点子并制作短片，非项目官方号。）, @Leandro99613768（个人号，自称在做 $DOG 小游戏，内容极多为转推，游戏与个人号不收。）, @xing8047（个人KOL情绪吐槽号，非项目官号，无任何新发行/参与线索）, @0x_in4nn（社区二创/搬运号，围绕 Ryan 与 $BEM 做叙事，非项目官方推特）, @tenitoka_eth（个人研究型KOL，内容为 ZRO/ZK/STRK/CRO 解锁与销毁分析，非项目官号）
- 404/失效 (3): @https, @paperstrateg, @The
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3630)：ufNext=1762, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
