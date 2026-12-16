# RESULT R3068

- 时间：2026-12-17 01:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 147.435 -> 147.258 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1715 -> 1765 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=73 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=412, bytes=2879595)

## 新收录 (3 张)

- noodle-fi｜NoodleFi｜@Noodle_Fi｜打新｜focus:false｜links.x=https://x.com/Noodle_Fi｜官号极早期(tw=1)发布免费mint预告并附视频，Robinhood Chain，仍可申请参与。
- aether-base｜Aetherbase｜@Aether_base｜打新｜focus:false｜links.x=https://x.com/Aether_base｜官号极早期(tw44，2026-12建号)，扩展已上Chrome商店且官号明确预告0.3.0「coming soon/dropping soon」，属仍可参与的极早期项目。
- rainbridge-x｜RainBridge｜@RainBridge_X｜台子/Meme｜focus:false｜links.x=https://x.com/RainBridge_X｜官号仅7推、fwing 15，极早期且仍可参与：自称RGB生态首个跨链桥，已在测试网跑通Runes/Inscriptions与RGB互转桥接和赎回。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期(tw26/fwing15)且DogeOS测试网上发射台仍可参与，官号连发多条预告并已开Telegram社区，符合两条门槛。）
- reject (30): @fair_vc（已发币(CA)且为多智能体风投基金，属已上线老项目，非极早期打新。）, @AgentRack_work（GPU/AI推理市场基础设施，已发币(CA)且产品已上线，属基础设施非打新。）, @swissjack888（个人号，无官号原创内容，仅转推，非项目官号。）, @KambingBasih（个人LP交易分享号，非项目官号，无打新预告。）, @grayai（AI推理市场基础设施，产品已上线(gray.ai)，属基础设施非打新。）, @MRMARKETETH（无任何推文，仅bio提及交易ETH与销毁代币，信息不足且非官号预告。）, @ric0seq（个人风投号(Point Nine)，非项目官号，无打新预告。）, @mecalor0x（个人KOL号，分享他人mint信息，非项目官号。）, @lukeigel（个人号(Kino创始人)，非项目官号，无打新预告。）, @SpiderPool_com（2014年成立的成熟矿池，已宣布与SPAC合并上市，非极早期打新项目。）, @Cuverseofficial（比特币矿机托管服务商，运营已久，属基础设施服务，非极早期项目。）, @crypto_ninjas（新闻媒体号，发布行情与新闻解读，非项目官方号，按规则不收。）, @MetaDAOProject（2023年成立的Solana募资平台，成熟且有多次完成募资，非极早期项目。）, @RugBusterAI（已上线的Solana防rug检查工具，属已运营基础设施，非极早期发行项目。）, @OctoPeepsNFTs（2022年成熟的NFT/工具团队，仅口头提2027年新系列、无链无时间，非极早期可参与。）, @repponet（代币已上线、产品已运营并有回购营收的成熟项目，非极早期。）, @perptools（DEXTools官方永续合约平台，产品已上线运营，非极早期项目。）, @LayerZero_Labs（LayerZero 官方主体，已发币 ZRO，属成熟项目，非极早期可参与打新标的。）, @caleb_banister（个人号（LayerZero 联合创始人），非项目官号，无打新预告。）, @arilitan（个人号（前 LayerZero COO），非项目官号，无早期打新内容。）, @amiasmg（QED 投资人个人号，非项目官号，无早期打新预告。）, @QEDInvestors（风投机构账号，非项目官号，无早期可参与打新项目。）, @Bakxys（个人号（LayerZero CBO），非项目官号，无早期打新预告。）, @blakecduncan（个人号（Alchemy 工程师），非项目官号，无打新预告。）, @LoopScale（订单簿借贷协议已上线成熟项目，非极早期，未见新发射/打新预告。）, @HalseyHuth（个人号（PayBox/MoonPay 建设者、Gulfstream 星探），非项目官号，无打新预告。）, @PayBox（AI Agent 钱包/支付产品已在 iOS/Android/桌面端上线，属成熟产品，非极早期打新。）, @omniriskio（已长期运营的AI加密风险情报内容平台（3565条推、成立超一年），无代币/参与窗口，不属极早期可参与打新。）, @f2pool（2013年起运营的头部PoW矿池，属老项目/基础设施，非极早期，不收。）, @jackrockz77（个人CM/KOL号而非项目官号，所推广项目（如NoodleFi）应走其官号评估，个人号不收。）
- 404/失效 (2): @javapowercoffee, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3069)：ufNext=1765, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
