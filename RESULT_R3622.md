# RESULT R3622

- 时间：2026-12-28 17:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.687 -> 111.684 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1362 -> 1412 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=68 nonNft=67 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3043077)

## 新收录 (2 张)

- stainonink｜Stain｜@stainonink｜台子/Meme｜focus:false｜links.x=https://x.com/stainonink｜官号明确预告 STAIN 代币尚未创建、网站与文档即将上线，极早期可参与。
- xlayer-pad｜XLAYERPAD｜@XLAYER_PAD｜台子/Meme｜focus:false｜links.x=https://x.com/XLAYER_PAD｜极早期官号（27 粉、12-28 新建），宣布 launching soon 并上线 Solana 一键部署至 X Layer 的发射台，仍可参与。

## 观察 / 拒绝

- watch (2): @tryCerebr（这是 X Layer 上 TapeOut 的电路和推理项目：100 万晶体管已铸造封顶，官方明确暂无代币，目前没有可参与的打新窗口，因此放进观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 DogeOS 上的模块化代币发射台官号，测试网已全面开放，可立即发币和交易，极早期且仍可参与。）
- reject (30): @leverage_layer（已上线运行、有代币分发与V2合约，属已发币老项目，非极早期。）, @sterlingaixyz（2022年老号，RWA积分计划已运行多期，属已上线老项目。）, @Onchainhuntz（NFT 收藏/alpha 聚合与抽奖号，非项目方官号，且已多轮 mint 活动。）, @Glen_Ignix（个人号，内容为观点评论与空投补发，非项目官号。）, @SahalElmi_（个人号，AI 基础设施观点与社交互动，无打新预告。）, @perpimons（已发币($PERPI)并上线交易与游戏功能，属已上线项目。）, @mountkoya_（影视资源分享号，与加密打新无关。）, @nicholasjgannon（个人号，AI 研究观点，无加密打新预告。）, @0xRajeev（安全研究员个人号，观点与转发，无打新预告。）, @xCryptoParadise（这是预售、Alpha 类社群号；$SEAL 已发币上线，不是极早期项目官号，不符合新收录门槛。）, @amiasmg（这是 QED 投资人的个人号，内容为 fintech 观点和转推，不是项目官号。）, @ethnimbus（这是以太坊客户端基础设施团队，2019 年起的老项目，没有打新或预售，按基础设施不收。）, @PulseTGC（PulseChain 上的 pTGC、UFO 早已上线交易，不是极早期项目，也没有新开盘窗口。）, @Oringold_（这是中文 MEME KOL 的个人号，仅评论和转发 CAS20 合约叙事，不是项目发行方。）, @QEDInvestors（这是老牌 fintech 风投机构的官方账号，内容为行业报告和政策评论，没有打新或发行信息。）, @VouchLSD（这是 PulseChain 流动质押项目，MEV-Relay 和质押应用已在运行，不是极早期项目，也没有新发行窗口。）, @Bakxys（这是 LayerZero CBO 的个人号，以观点和转推为主，不是打新项目的官方账号。）, @RSITOKENPLS（PulseChain 老项目，$RSI 已在 PulseX 交易，官号 1500+ 推，非极早期且无新可参与机会。）, @LayerZero_Labs（LayerZero 官方主体账号，ZRO 早已上线，属成熟已发币项目。）, @Yuri_NTS_dev（个人开发者账号，其 $SCADA 代币早已上线 PulseChain，非官方新项目。）, @blakecduncan（Alchemy 员工个人号，聊智能账户与以太坊基础设施，无发行或早期项目。）, @LiquidLibertyio（2025 年即上线项目，白皮书、审计、金库均已发布，14000+ 推，属已发币老项目。）, @0xBaalRock_FINK（个人持仓喊单账号，$FINK 已在 PulseChain 交易，非项目官号也无早期机会。）, @FupaFinance（$FUPA 已于 2026-06 上线运行，做回购销毁与验证者，属已发币老项目。）, @LoopScale（Loopscale 为 Solana 上成熟借贷协议，36000+ 粉，多个金库已上线运行。）, @Pittbull_PLS（$PITTBULL/$BULLY 已在 PulseChain 上线交易并喊单，非极早期可参与项目。）, @HalseyHuth（个人投资人账号，非项目官号，无任何早期打新/发射预告。）, @KryptoniteShow（加密节目/媒体号，非项目官号，无早期打新预告。）, @PayBox（已上线多端的AI钱包/支付基础设施项目，非极早期打新，无代币发射预告。）, @kleffew94（个人账号，x402合著者/AI从业者，非项目官号，无打新预告。）
- 404/失效 (3): @https, @VersaVaultio, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3623)：ufNext=1412, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
