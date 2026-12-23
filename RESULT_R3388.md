# RESULT R3388

- 时间：2026-12-23 17:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 128（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 116.021 -> 116.016 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2130 -> 2180 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=77 nonNft=76 | keywordSentToDs=24 | nonKwSentToDs=4 (probed=36)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=363, bytes=2887701)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @Uni_Hexa（BTC 原生资产流动性市场官号，产品已上线但无代币、无 mint/白名单动作，暂列观察待发币线索。）, @HI_0001_（账号 12-16 新建、自述「robot body, human brain」并已挂出 Base CA，代币已上线且主体是做 meme 的智能体，风险偏高先观察。）
- reject (26): @Taoniovo（个人中文散户账号，仅分享 BNB 挖矿与 Elysium Machines 白名单参与经历，非项目官方号。）, @0xGramps_eth（NFT 玩家个人号，内容为 gm 与 mint 体验，非项目官方。）, @pixonme_（Web3 KOL/合作经理个人号，内容为行业八卦与 NFT 合作，非项目官方。）, @AzzleAI（官方号但 $AZZLE 已在 Base 上线并单小时涨约 670%，属已发币项目，非早期打新。）, @amiasmg（QED Investors 合伙人个人号，内容为金融科技观点，与加密打新无关。）, @repponet（官方号但代币已上线并持续回购销毁、推理产品已 live，属已发币项目。）, @ZKGraph（官方号但自家代币已在 pump.fun/Solana 上线并锁仓 8%，产品已 live，非打新。）, @halmoslabs（YC F26 的 AI 科研基础设施公司，只有技术进展与招聘，无代币/mint/白名单。）, @tudum（0 推文、8 关注的空号，无简介与任何项目信息。）, @QEDInvestors（老牌 fintech 风投机构号，只发行业观点与投后文章，与打新/发射无关。）, @mamo（已上线的个人理财 App（Base 代币化股票），非极早期未发车项目。）, @blankbio_（生物科技公司（RNA 基础模型，YCS25，已融 720 万美元种子轮），非加密打新项目。）, @Bakxys（LayerZero Labs CBO 的个人号，仅转推公司新闻与个人观点。）, @Testnetly（已上线的测试网攻略聚合工具号，内容是每日 testnet 导流，非打新/发射方。）, @openhagenai（极早期账号但只发论文解读长线程，无官网、无产品或发射预告，且 4 月后停更。）, @LayerZero_Labs（LayerZero Labs 财库/公司号，仅公告用 1000 万美元买入 ZRO，ZRO 早已上线。）, @ethy_agent（AI 交易终端已上线（V3，6500+ 用户，付费套餐促销），属成熟产品非极早期打新。）, @blakecduncan（Alchemy 工程师个人号，发文讨论 x402/智能账户与以太坊进展，非项目官号。）, @0xhyperbet（已上线的在线博彩/老虎机平台，长期做赠金抽奖拉新，非极早期打新项目。）, @Peplord（PulseChain/HEX 生态个人 KOL，只做行情与叙事评论，无任何新项目预告。）, @xmaquina（机器人 RWA DAO，RCM Series 01 已上线且面向合格投资者开放，属已运行项目而非极早期打新。）, @CrusherHODL（个人分析师/KOL 号，只发 PulseChain 行情与链上评论，非项目官号也无新发预告。）, @LoopScale（Solana 上已上线的成熟借贷协议，近期只是新增抵押品与风控公告，属老项目非极早期。）, @KrwqCash（由 IQ 团队主导的韩元稳定币项目，已在 GIWA 测试网运行并上线交易对，属基础设施而非极早期打新。）, @QRLedger（2017 年即上线的抗量子公链老项目，当前只做节日社区活动，非极早期项目。）, @HalseyHuth（个人号（Moonpay/Paybox 成员、Scout），内容为 AI 与行业观点，无项目打新信息。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3389)：ufNext=2180, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
