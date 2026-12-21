# RESULT R3284

- 时间：2026-12-21 13:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 101（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 2、Mentions 2 + 候选复核 54）
- GetXAPI: balance_total 122.41 -> 122.303 | spendUsdEst≈0.0990
- smartFollow: {"calls": 17, "newHits": 10, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 47 -> 97 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=17 nonNft=12 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2905754)

## 新收录 (2 张)

- kucku-venture｜Black Forest Coin ($KUCKU)｜@KUCKU_Venture｜打新｜focus:false｜links.x=https://x.com/KUCKU_Venture｜项目官号明确预告 $KUCKU 将在 pump.fun 公平发射（无预售、无团队份额、尚未发 CA），极早期且仍可提前参与。
- satpad-b｜SATPAD｜@satpad_B｜台子/Meme｜focus:false｜links.x=https://x.com/satpad_B｜极早期发射台官号（12-13 新建、仅 2 推），自述 Solana×Bitcoin Runes 模块化发射台且未正式开盘，属可参与早期台子。

## 观察 / 拒绝

- watch (1): @xlayer（零推文、无官网和简介，仅被第三方日历提及，官号未发声，暂列观察。）
- reject (24): @OlympianRobots（机器人硬件/AI 公司，非加密打新项目，无代币或发射线索。）, @AutofacInd（工业自动化工厂公司，非加密项目，无代币线索。）, @distributed（AI 研究公司（Catan 模型），非加密打新项目。）, @karlinlabs（科学发现自动化基础设施公司，非加密项目，无推文无代币线索。）, @ogbonHQ（AI 代理安全基础设施公司，非加密打新项目。）, @PeKeLabs（机器人力传感硬件公司，非加密项目，waitlist 为硬件产品而非代币。）, @kiranparekh_（个人号（HOF Capital 投资人），非项目官号。）, @incalmo_ai（AI 网络安全研究公司，非加密打新项目。）, @SeizeEndowments（个人号（斯坦福教授），非项目官号，无发行线索。）, @Kiplingg_ETH（个人号，仅提醒 GIWA 主网诈骗风险，非项目官号，无发行线索。）, @flipwf（发射台已上线且 $FLP 已发币并提交 CMC/CG 上线，属已发币老项目，不符合极早期可参与门槛。）, @AdamWeitsman（个人富豪/收藏家账号，内容为 NFT 赠送抽奖与聚会，非极早期打新项目官号。）, @OxSimpleFarmer（个人 KOL 账号（StonkBrokers 创始人本人），内容为投资观点与转发，非项目官号。）, @MrBlack4384（个人艺术家/收藏家账号，原创推仅 3 条且为生活与信仰内容，无项目预告。）, @CminerB0x（空投猎人/KOL 个人号，内容为 Alpha Call 与转推抽奖，非项目官方账号。）, @369GameStudios（已上线游戏项目（BLIGHT）并处于暂停/退款公告状态，游戏类按规则不收。）, @bull_and_bean（社区/联名号，内容为 Discord 邀请与项目互推，无自有代币或发射预告，非极早期打新官号。）, @ccshark64（个人创始人账号，内容为 NFT 闲聊与生日祝福，非项目官号且无发射预告。）, @hoopaverse（个人 NFT/KOL 号，只转发他人 mint 并闲聊，没有自己的官方打新或项目发布公告。）, @AcaiWars（MAYC 藏家或 Web3 艺术家个人号，仅帮他人 free mint 站台，非本项目官号。）, @Numpayapp（Elysium 上支付应用已发币并接入 MoonPay 等，处于运营期而并非仍可参与的极早期打新。）, @ClutchMarkets（Robinhood Chain 上已成熟运行的发射台，$STONKBROKER 已上线并销毁，非极早期新盘。）, @spinor_（个人评论员号，推文为行业观点与吐槽，无自家项目官方预告或仍可参与的首发。）, @CrawlScan_（代币扫描工具已经上线运行、持币分级也已生效，属于工具或基础设施，不属于打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3285)：ufNext=97, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
