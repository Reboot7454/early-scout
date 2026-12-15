# RESULT R3016

- 时间：2026-12-15 22:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 127（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 4、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 14.071 -> 13.89 | spendUsdEst≈0.1250
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2232 -> 2282 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=56 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=397, bytes=2836940)

## 新收录 (1 张)

- paprwarriors｜Paper Warriors｜@paprwarriors｜打新｜focus:false｜links.x=https://x.com/paprwarriors｜官号 12-12 新建、仅 2 条推文、6 尾随，发布带图预告与独立官网，定位纸世界 MMORPG 且 NFT 尚可参与，按极早期官号预告收录。

## 观察 / 拒绝

- watch (4): @salamorXBT（2026-12新建空账号，无推文、Bio或官网，暂时无法确认项目定位，列观察。）, @QBITradar（2026-12-15新建官号，Bio称以太坊上1万只量子生物NFT，极早期但0推文、无官网与参与方式，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态 PAWUP 官号极早期（创建于 2026-11、仅 16 推），发布视频预告可编程代币发射台且在 Chikyū 测试网可参与，仍收。）, @Keepcaseapp（仅蓝光碟收藏 iOS App 的 waitlist 预告，无任何链上/代币要素，不属于加密打新，列观察不建卡。）
- reject (29): @0xZerah（个人Meme交易KOL与付费群账号，非项目官方推特，无官方打新预告。）, @doohambba（韩国角色IP周边账号，官号已明确声明未发行NFT或代币，非加密打新项目。）, @TreasureHeroes（Solana游戏项目，代币与游戏均已上线且预售关闭，非极早期可参与，且游戏类按规则不收。）, @PeterRizun（2017年老号与个人研究者账号，讨论Bitcoin Unlimited/FPGA钱包，非极早期打新项目。）, @Mal0www（个人Meme喊单账号，使用pump.fun个人主页，非项目官方推特，无官方预告。）, @ohansay（C5Ring相关个人账号，非项目官方推特，无打新或预售预告。）, @Grid_Compute（去中心化GPU算力基础设施项目，按规则基础设施不收，且无代币/打新信息。）, @wolfxzen（AI观点型个人账号，发Skynet/递归自我改进等讨论，无项目、代币或打新信息。）, @LayerZero_Labs（LayerZero Labs 官方号，ZRO 已发币多时，项目成熟，仅财库增持公告，不属极早期打新。）, @QuantumCats（2023 年比特币 Ordinals 头像集，NFT 早已 mint 完毕，仅余持有者活动与改名。）, @EkuboProtocol（Starknet 上成熟 AMM 基础设施，协议早已上线运营，非打新/早期发射机会。）, @crypto_ninjas（加密新闻研究媒体号，非项目官号，只转述新闻行情，按规则媒体/KOL 不收。）, @Bitcoin_Punks_（2023 年比特币 Ordinals 头像集合，铭刻与流通早已完成，属老项目不收。）, @AlUmmahEnglish（穆斯林时政新闻资讯站，与加密打新完全无关。）, @caleb_banister（LayerZero 联创个人号，非项目官号，近期无任何新发射或可参与预告。）, @bitcoinshroom（2023 年比特币 Ordinals 铭文艺术项目，已成熟流通，无新 mint 机会。）, @arilitan（LayerZero 前高管个人号，非项目官号，推文与打新无关。）, @baltexio（Baltex 是已上线的跨链隐私兑换平台，产品成熟、账号长期运营，不属于极早期打新标的。）, @CryptoWax_NxS（CryptoWax 是长期运营的 BTC 文化周边商店加每日行情日报号，属已上线老项目而非新打新。）, @amiasmg（QED Investors 合伙人 Amias Gerety 的个人号，非项目官号也无新发行。）, @PinkBrains_io（Pink Brains 是 DeFi 内容研究工作室的媒体号，只产出研究文章与推荐的媒体号，不作新卡收录。）, @QEDInvestors（QED Investors 是 fintech 风投机构官号，内容为投资观点与报告，无任何新发行可参与。）, @Bakxys（LayerZero Labs CBO Simon Baksys 的个人号，个人号不属于新卡收录。）, @blakecduncan（Alchemy 的 Blake Duncan 个人号，讨论后量子签名等技术议题，非项目官号也无发行动作。）, @TomatooKingdom（TomatooKingdom 是已在 BTC/XRPL/Fractal 多链长期销售的老 NFT 项目，非极早期新发行。）, @LoopScale（已上线成熟借贷协议，非极早期打新项目）, @HalseyHuth（个人号，非项目官方账号）, @PayBox（已上线成熟产品（iOS/Android/Web），非极早期）, @flarememecoins（第三方 Flare meme 币数据核查/资讯号，非项目官号）
- 404/失效 (3): @https, @TheBruhers, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3017)：ufNext=2282, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
