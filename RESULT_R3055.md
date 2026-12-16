# RESULT R3055

- 时间：2026-12-16 18:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 149.932 -> 149.763 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1065 -> 1115 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=46 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2863023)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @getmintmoney（支付类项目，官号仅发内容营销，无mint/预售/发射台预告，非打新标的。）, @metastreamsio（官号0推文、无任何预告，仅Discord alpha-1捕获，暂列观察。）, @mostrobotic（YC S26机器人项目，仅一条直播预告，无mint/预售/发射台信息，暂观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 测试网上的极早期代币发射台，官号新开且视频预热密集，测试网已可参与。）
- reject (25): @Index_inds（房地产指数基础设施已上线首个产品USHP，属已发币/已上线老项目，非极早期打新。）, @smolemaru（个人艺术家/KOL号，已发$zaibatsu等代币，非项目官号。）, @sososazesh（个人VC投资人号，非项目官号。）, @TobyLevy1014（个人VC投资人号，非项目官号。）, @taoroalin（个人AI研究者号，非项目官号。）, @SeanNotShorn（Derive研究负责人个人号，非项目官号。）, @deriverse_io（Solana链上现货/衍生品流动性层，已上线交易产品，属已发币老项目。）, @vesuxyz（Starknet 借贷协议已上线运营多年，不属于极早期新盘，也无新发行机会。）, @MetaDAOProject（Solana 上成熟募资平台，2023 年即成立，并非极早期项目，仅例行募资公告。）, @crypto_ninjas（加密新闻与研究媒体号，非项目官方推特，不在收录范围。）, @Dog_Planet_ERC（2021 年老 NFT 与游戏项目，DPC/DPS 已发币上线，不符合极早期门槛。）, @EkuboProtocol（Starknet 上成熟 DEX，协议已上线运营，不属于极早期项目。）, @EvoLinkAi（AI 模型 API 聚合平台，无代币发行与打新参与机会。）, @nomorelabs（老牌链上艺术/NFT 集体，新系列推迟至明年，当前不可参与打新。）, @trovesfi（Starknet 收益协议已上线运营且刚遭攻击，并非极早期项目。）, @baltexio（多链隐私兑换平台，产品已上线运营，非极早期打新项目。）, @repponet（$REPPO 代币已上线交易，官方持续披露收入和回购销毁，属于发币后的成熟项目，并非极早期打新。）, @perptools（DEXTools 官方永续 DEX，产品已上线多时、粉丝量巨大，非极早期项目。）, @CONN3CTIVITY_（社区人脉与每周项目盘点号，非项目官方发射，无打新参与动作。）, @itsovercall（$OVER 代币已上线并有收入榜单，应用虽处等待名单阶段但币已发，非极早期新盘。）, @xmaquina（机器人 RWA 协议，RCM 已正式上线且粉丝量 5.7 万，属成熟项目非极早期。）, @Re7Labs（DeFi 金库管理方，已管理多链上线金库，属成熟机构而非打新项目。）, @Vatosiberis（个人喊单号，发布已上线 meme 币地址，非项目官方号也无新发射。）, @bittensor（成熟 AI 公链网络，官方账号全为转推且早已上线，非极早期项目。）, @triton_one（Solana RPC 与验证节点基础设施服务商，属基础设施且非打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3056)：ufNext=1115, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
