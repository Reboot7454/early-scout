# RESULT R3017

- 时间：2026-12-15 23:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 3、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 13.815 -> 13.631 | spendUsdEst≈0.1370
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2282 -> 2332 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=58 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=394, bytes=2834124)

## 新收录 (2 张)

- naratif-dev｜naratif｜@naratif_dev｜台子/Meme｜focus:false｜links.x=https://x.com/naratif_dev｜极早期官号（fwing 5）明确预告将『very soon』发布 PFP 生成器/钱包检查器/隐写工具等发藏工具，有官网与项目定位，按官号预告收录
- use-strike｜Strike｜@Use_Strike｜Elysium 生态｜focus:false｜links.x=https://x.com/Use_Strike｜Elysium 生态极早期项目：官号 12-11 新开、仅 9 推，明确「built on @Enter_Elysium, launched via @MontraXYZ」，合成期权产品已上线可用。

## 观察 / 拒绝

- watch (7): @salamorXBT（12-01 新建、0 推文、无简介无官网，仅被 #alpha-1 捕获，无任何项目信号，暂列 watch）, @QBITradar（12-15 新建、0 推文的极早期官号，bio 称以太坊上 10,000 量子生物藏品但官号未发任何预告，列 watch 待官号开口）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain 首个后量子 NFT 发射台/市场，官号自述「Genesis WL is open」且确认 Free mint Fri Dec 18 13:00 UTC，极早期仍可参与，符合新收录两条门槛。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态可编程代币发射台，官号极早期（建号 1 个月、16 推）自发两条预告视频，测试网已上线、仍可参与。）, @outrun_market（官号 6 条全为转推、0 条自身公告与图文预热，只有官网和一句定位，按门槛只列 watch 不建卡。）, @ApexiSwap（2024 年建号、371 推的 Arc 路由 DEX，仅公布 Apexis Pump 机制、未给开盘或参与入口，暂列 watch。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 官方链 GIWA 主网尚未上线（官号自己反复确认未发主网）、测试网仍开放可参与，属极早期官号，按新门槛收录。）
- reject (25): @KalshiAI（Kalshi 旗下 AI 资讯/预测市场账号，非极早期打新项目，无 mint/发射预告）, @doohambba（既有韩国 IP 周边账号，12-15 官号明确声明从未发行 NFT/代币且与相关账号无关，不收）, @Mal0www（个人交易员/KOL 喊单号（bio 为 pump.fun 个人页），非项目官方账号，不收）, @ohansay（2022 年个人号（sohan，C5Ring 相关），仅少量转推，非项目官方号也无发售预告）, @Grid_Compute（去中心化 GPU 算力市场属基础设施，0 推文且无代币或首发预告，按基础设施不收）, @wolfxzen（2021 年个人号/AI meme KOL，bio 挂链上地址，无项目官网与任何发售预告，不收）, @explabsai（YC S26 的 AI 网关产品，已在售 API 与免费额度（非加密打新），无代币或发射预告，按已上线 AI 基础设施不收）, @robrbot_rh（Robinhood Chain 代理钱包/一键发币机器人，$ROBR 代币已上线流通并已销毁解锁，属已发币上线项目，不符合极早期打新。）, @plether_fi（美元指数永续 DEX，主网与费用分成已上线运营、审计完成，属已上线项目，无新发行可参与。）, @wdebilzangmail1（艺术家个人品牌号，推文为画作、周边 merch 与既有 Solana 币 One Love Coin 宣传，非项目方打新。）, @QuantumCats（老牌 Bitcoin NFT 集合（Taproot Wizards 生态），已流通多年，非极早期、无可参与新发行。）, @EkuboProtocol（Starknet 头部 DEX，已上线运营多年，当前仅为 LP 激励活动，非新发行打新。）, @Bitcoin_Punks_（2023 年起的老牌 Bitcoin Ordinals 10k PFP 集合，已流通，非极早期新发行。）, @vesuxyz（Starknet 成熟借贷协议，已上线数年并刚处理完预言机事件，非新发行打新。）, @flarememecoins（Flare 链上数据/资讯分析号，做 FXRP 链上追踪与科普，非项目方发行或打新机会。）, @bitcoinshroom（Ordinals 老项目（2024 年建号、341 推、已上 Magic Eden 二级市场），已发币上线不属极早期。）, @trovesfi（2024 年已上线的 Starknet BTCFi 收益协议，推特 2722 条且经历被黑暂停，属成熟老项目。）, @interlinklabsbd（Interlink 孟加拉区域子号（非项目主官号），快照已完成、KYC 关闭、TGE 临近，不属极早期。）, @RugBusterAI（Solana 防跑路检测工具/数据面板，2025 年即上线并持续发数据报告，属基础设施非打新。）, @TomatooKingdom（2022 年起的多链 NFT/艺术 IP 项目，3350 推且以在售合集推广为主，属老项目。）, @baltexio（2025 年上线的多链隐私兑换服务，14671 推、主网产品已在运行，属成熟基础设施。）, @CryptoWax_NxS（以每日行情播报和 Bitcoin 区块文化商品售卖为主的店铺号（955 推），非极早期发行。）, @perptools（DEXTools 官方永续合约 DEX，已上线运营、5.5万粉，属成熟产品非极早期，无任何新发行/参与窗口。）, @spongemochi（个人开发者账号（TapeOut 生态 builder），非项目官号，开源 SDK 无 mint/预售参与窗口。）, @ThePython（2008 年老号、0 关注、内容全为英文刷钱垃圾链接，典型垃圾/僵尸号。）
- 404/失效 (1): @1
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3018)：ufNext=2332, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
