# RESULT R2788

- 时间：2026-12-11 03:52 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 16.874 -> 17.055 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 183 -> 233 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=67 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=439, bytes=3450462)

## 新收录 (4 张)

- cas20fun｜cas20.fun｜@cas20fun｜台子/Meme｜focus:false｜links.x=https://x.com/cas20fun｜BNB链首个CAS20发射台，官号极早期并以视频预告上线，仍可参与
- subrosaprotocol｜Subrosa protocol｜@Subrosaprotocol｜Elysium 生态｜focus:false｜links.x=https://x.com/Subrosaprotocol｜Elysium 生态 AI 交易代理，官号明确预告即将上线 Montra，仍处极早期
- elysop｜Elysop｜@Elysop｜Elysium 生态｜focus:false｜links.x=https://x.com/Elysop｜Elysium 上 Montra 发射看板，官号极早期且已上线可参与
- mine-flop｜Mineflop｜@mine_flop｜挖矿｜focus:false｜links.x=https://x.com/mine_flop｜FLOP 网络 GPU 挖矿池，官号极早期且预启动可参与

## 观察 / 拒绝

- watch (3): @hapecorp（官号零推文、无任何预告或媒体，仅有官网/discord，无法确认打新进展）, @StealthOS_xyz（DogeOS 隐私swap产品预告 soon，但未见代币/mint 参与入口，偏向隐私基建）, @Robinpumpxyz（自称双链 meme 发射台但官号多为转推、内容杂乱，未见明确官号预告）
- reject (27): @studwud（个人号，主推自家链游 The Crypt，游戏类明确不收）, @Tomooze_（纯个人号，时间线全为转推，无项目官号属性）, @longwoodlabs（成熟 game-fi 工作室（2022 年起），非极早期打新项目）, @YabThem（个人网红号，接广告推广，非项目官号）, @ryanyoon_eth（个人分析师号，发研报与行情点评，无项目官号属性）, @MattyIceCO（个人号，讨论做市商榜单，非项目官方打新账号）, @ryanbozarth（Dakota CEO 个人号，公司为已运行的基础设施，非极早期打新）, @awettermann（个人交易者号，讨论 Hyperliquid 前端与流动性，无项目官号）, @ClaryxAperture（$CLARYX 已发币上线并做销毁/Boost，属已上线项目而非极早期）, @LayerZero_Labs（LayerZero 官方基建已成熟上线，仅发布 ZRO 增持公告，无早期打新参与入口）, @wearejpegfrens（NFT 集合已在 OpenSea 流通并做销毁拍卖，非极早期）, @generalmatter（美国铀浓缩实业公司，与加密打新无关）, @longbowlend（借贷协议已在 Robinhood Chain 上线运营，非早期新盘）, @HollowedNFT（NFT 已 Sold Out 并在 OpenSea 二级流通，非极早期）, @PathRobotics（工业焊接机器人公司，与加密打新无关）, @GldstnOnChain（链上投资基金已在 Robinhood Chain 运营，TVL近200万美元，非早期）, @DeVinci__Bot（Elysium 上的代币喊单机器人，非打新项目本身，且已上线运行）, @caleb_banister（LayerZero 联创个人号，非项目官号）, @Quotrons404（ERC-404 NFT 已上线并有二级交易，非极早期打新）, @QuantumAnimals（免费 mint 已上线且为刷量空投式 NFT，非极早期可参与新盘）, @choplogsapp（Robinhood Chain 上波动率挖矿台子，已上线产品，非极早期打新）, @arilitan（LayerZero 前 COO 个人号，非项目官号）, @paint_swap（老牌 NFT 市场回归预告，非极早期新项目且已发币）, @ixsfinance（$IXS 早已发币，RWA 产品已在 Robinhood Chain 上线，属于成熟项目而非极早期）, @AFSAFETY（美国空军安全中心官方号，内容为航空与车辆安全宣传，与加密打新完全无关）, @amiasmg（QED Investors 合伙人的个人号，仅转推与观点，无自有项目或打新）, @UpochTech（面向 agent 的检查点/回滚基础设施工具，主网已运行且 bio 已挂 CA 代币已上线，非极早期打新）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2789)：ufNext=233, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
