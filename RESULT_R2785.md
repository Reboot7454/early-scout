# RESULT R2785

- 时间：2026-12-11 02:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 17.298 -> 17.166 | spendUsdEst≈0.1320
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 33 -> 83 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=28 nonNft=23 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=439, bytes=3461714)

## 新收录 (2 张)

- quantumcomp-btc｜Quantum Computers｜@QuantumComp_btc｜打新｜focus:false｜links.x=https://x.com/QuantumComp_btc｜官号发白名单注册并开放366个freemint名额，6666枚比特币原生Ordinals极早期项目。
- strkfunapp｜STRKFUN｜@STRKFUNapp｜台子/Meme｜focus:false｜links.x=https://x.com/STRKFUNapp｜官号仅 110 粉、22 条推文的新发射台，Solana 一键发 Starknet 币并 5 种手续费分成，当前 live 可参与，属极早期台子

## 观察 / 拒绝

- watch (0): 无
- reject (28): @hapecorp（官号零推文、无任何预告内容，仅Discord线索，无法确认项目动态）, @studwud（链游项目The Crypt，属游戏类，非打新标的）, @Tomooze_（官号近期全为转推，无原创预告内容）, @longwoodlabs（GameFi工作室，已有多款上线游戏，非极早期打新）, @YabThem（个人KOL/推广号，非项目官号）, @syrupsid（Maple Finance CEO个人号，成熟DeFi项目，非打新）, @TheTakenUser（个人号，Aragon相关，无打新预告）, @chuck_hl（Dexari/Markets创始人个人号，Elysium已上线，非极早期打新）, @0x_mcfly（个人开发者号，lotbook.app工具，非打新项目）, @ryanyoon_eth（Tiger Research分析师个人号，行情研究内容，非项目官号）, @MaestroBots（成熟交易机器人产品已正式上线，不属于极早期可参与项目。）, @wearejpegfrens（NFT合集已发行并在OpenSea交易，进行第二轮燃烧拍卖，非极早期。）, @HollowedNFT（合集已官宣售罄并转入二级市场，非极早期可参与。）, @Quotrons404（ERC-404合集已发行并有大量WETH成交，属已上线老项目。）, @zainbacchus（Cronos Labs高管个人账号，非项目官号新发打新。）, @0xStoleme（UltApp增长负责人个人账号，非项目官号极早期打新。）, @CieloFinance（交易终端已正式上线运营的成熟产品，非极早期打新。）, @stabledash（稳定币主题访谈媒体节目，非可参与打新项目。）, @Izero_313（TapeOut社区管理员个人账号，非项目官号极早期打新。）, @perptools（DEXTools 官方永续 DEX，5.6 万粉成熟产品，非极早期打新）, @James_Gets_It（个人聚合号，代发 Tosheez/Moonterium/GIWAUP 等第三方 mint 信息，非项目官号）, @DX_VAI_（KOL 个人号，复读 TapeOut/$BEM 宣传视频，非项目官号）, @contractclaus（$CLAUS 已在交易并持续销毁，属已发币上线项目；Octopus Row 房子仅开放给既有 NFT 持有者）, @EMPEROR158519（个人/社区宣发号，只发 TapeOut BEM 口号与视频，非项目官号）, @fair_vc（$FAIR 代币已在 bio 公示合约并在交易，属已发币上线；未见 Elysium testnet/部署证据）, @blmario669（中文个人 KOL，长文评论 Four.meme/Flap 与 BTC 行情，非项目官号）, @cryptolution101（记者/YouTuber 个人号，发 Ordinals/Runes 观点与投票，非项目官号）, @JunFengHuang5（个人散户号，晒 Ordinals 持仓并带 BRC137 邀请链接，非项目官号）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2786)：ufNext=83, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
