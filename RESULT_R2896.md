# RESULT R2896

- 时间：2026-12-13 10:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 38.417 -> 38.254 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2466 -> 2516 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=89 nonNft=81 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=439, bytes=2992870)

## 新收录 (1 张)

- migratium｜Migratium｜@migratium｜Elysium 生态｜focus:false｜links.x=https://x.com/migratium｜极早期官号（tw6/fwing5）做旧代币迁移至 Elysium，仍可参与

## 观察 / 拒绝

- watch (0): 无
- reject (31): @Nico1_Fn（宏观交易分析个人号，无项目、无 mint 或白名单预告。）, @flrande（成分复杂的个人生活、宏观和 AI 评论号，没有项目预告。）, @NullableX（纯宏观和 Basel III 解读的 KOL 号，没有发行或参与入口。）, @Vincentqt03（外汇与宏观个人号，没有项目或打新信息。）, @eCalmAlpha（以 NFT 会员制交易的 alpha 群，非项目方新 mint，也没有官号确认的发行窗口。）, @sagrawal（创始人宣传已上线的 exotic 交易平台，项目已开放使用，不属极早期新开盘。）, @curious_mind21（个人投资观点号，没有项目方身份或打新预告。）, @remi_gai（Inco 创始人号，项目已成熟运行，非极早期发行；内容为隐私治理技术讨论。）, @Esk3nder（Archetype VC 的 CPO 个人号，无项目发行信息。）, @maxime_bucaille（Draper VC 投资人个人号，只谈投资方法论，没有项目或 mint。）, @DeVinci__Bot（已上线运行的交易信号机器人，非极早期打新项目）, @BreathOfEstova（已上线公测的像素 MMORPG 游戏，游戏类不收）, @ProjectShiesty（交易工具+已 mint 完成的 NFT 项目，非极早期）, @crypto_ninjas（新闻资讯媒体号，纯 CAS20 标准解读，不收）, @CCFF00club（已 mint 的 ERC-6551 会员 NFT，仅做合作白名单分发，非极早期打新）, @playcambria（已发币上线的浏览器 MMO 游戏，游戏类不收）, @TGRC_RH（已 mint 的 NFT 社区，仅做抽奖与合作白名单，非极早期打新）, @rwaperp（已上线 RWA 永续合约平台，且进入 reduce-only 模式，非极早期）, @AbsurdbunnyABSB（已发币的 BTC 资讯+推广号，非极早期打新）, @Payward（Kraken 母公司级成熟金融集团，非极早期，无任何 mint/白名单可参与。）, @LayerZero_Labs（ZRO 已上线流通，官号仅公告自购，属老项目无新打新机会。）, @caleb_banister（LayerZero 联创个人号，非项目官号，无发行预告。）, @arilitan（前 LayerZero COO 个人号，仅转推与生活内容。）, @amiasmg（QED 合伙人个人号，内容为金融科技评论，无打新标的。）, @qivaliseu（欧洲银行联盟欧元稳定币，属合规基础设施，无 mint/白名单可参与。）, @QEDInvestors（风投机构官号，内容为行业报告与活动，非项目方。）, @Bakxys（LayerZero CBO 个人号，ATLAS 已上线，非极早期可参与项目。）, @blakecduncan（Alchemy 工程师个人号，讨论抗量子与政策，非项目发行。）, @LoopScale（链上借贷协议已上线多年且体量大，近期为暂停/攻击公告，非极早期。）, @HalseyHuth（个人号，非项目官号，未发布mint/预售等可参与预告，不符合新收录门槛。）, @PayBox（产品已上线多端，非极早期可参与项目，未见官号mint/预售/白名单预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2897)：ufNext=2516, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
