# RESULT R2782

- 时间：2026-12-11 01:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 17.704 -> 17.557 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3000 -> 3050 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=448, bytes=3495364)

## 新收录 (1 张)

- tetherhook｜Tether Hook｜@tetherhook｜打新｜focus:false｜links.x=https://x.com/tetherhook｜2026-12-10 全新官号仅1帖，P2P衍生品定位清晰，Uniswap背书，alpha-1早期捕获，属极早期可参与打新。

## 观察 / 拒绝

- watch (2): @fossilabs（Gnoland上Truth协议有IQ门槛铸造机制，但相关预告为旧帖、无临近窗口，列watch。）, @Sizemet（0 关注 0 推文空号，无任何项目信息，暂列观察。）
- reject (31): @trade_nyx（$NYX已于12-10公布合约并上线Montra交易，已发币上线，非极早期可打新。）, @dark_dot_bio（基因组学软硬件成熟项目，2025年即活跃，非打新且不极早期。）, @StevenGMaik（个人账号，运营多个追踪器账号赚流量，非项目官方打新号。）, @hhhuuunnn333yyy（个人账号，Livepeer研究者日常推文，非项目官方打新号。）, @covacut（个人创作者账号，讨论设计/硬件，非项目官方打新号。）, @mercorreviver（代做Mercor审阅测试的接单/服务号，非项目官方打新号。）, @zihan_kalism（个人大使/空投KOL账号，非项目官方打新号。）, @0xbiswasweb3（个人链上研究员/alpha呼叫员账号，非项目官方打新号。）, @LayerZero_Labs（LayerZero 官方基建号，ZRO 早已发币上线，非极早期打新。）, @wearejpegfrens（Jpeg Frens 已是成熟 NFT 系列，正在二级燃烧拍卖，非极早期。）, @instinct_xyz（YC 支持的永续合约交易平台，产品已上线交易，非极早期 mint。）, @HollowedNFT（Robinhood 链 NFT 已 sold out，转二级交易，非早期 mint。）, @caleb_banister（LayerZero 联创个人号，非项目官号也无打新动作。）, @Quotrons404（ERC-404 合集已在 Ink 上线并大量二级成交，非极早期。）, @arilitan（个人号，前 LayerZero COO，无项目官号打新动作。）, @Nodemonkes（首个 Ordinals 10k 老牌项目，早已上线，非早期打新。）, @amiasmg（QED 投资人个人号，无项目官号打新预告。）, @QEDInvestors（老牌Fintech风投基金，非极早期打新项目，无任何可参与发射）, @Bakxys（LayerZero高管个人号，ATLAS已上线，非极早期项目）, @blakecduncan（Alchemy工程师个人号，讨论基础设施与政策，非打新项目）, @LoopScale（已运营的订单簿借贷协议，非极早期，无新发射）, @HalseyHuth（个人号，供职Moonpay/PayBox，非项目官方发射）, @PayBox（2024年已运营的AI钱包产品，非极早期）, @dedust（空号无简介无推文，无任何项目信息）, @ryanzarick（LayerZero CTO个人号，ATLAS/Zero已上线，非极早期）, @OrdDropz（已运营的ordinals发射/交易平台，非极早期新项目）, @SteakhouseFi（2022年已运营的机构级稳定币金库服务商，非极早期）, @reservoir_xyz（2022 年即存在的老项目，收益金库已上线运行数月，属基础设施非极早期打新。）, @Duskfallheroes（Solana 上像素游戏且 $RISE 代币已在 pump.fun 上线，游戏+已发币双不符。）, @BroSick69（个人 Web3 KOL 账号，非项目官方推特，不符收录条件。）, @mosfik_eth（个人开发者账号，为 TapeOut 生态写工具，非项目官方推特。）
- 404/失效 (2): @marygooneratne, @SizemetApp
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2783)：ufNext=3050, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
