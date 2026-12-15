# RESULT R3026

- 时间：2026-12-16 03:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 133（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 12.134 -> 11.988 | spendUsdEst≈0.1310
- smartFollow: {"calls": 18, "newHits": 17, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2732 -> 2782 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=62 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=4 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2848252)

## 新收录 (2 张)

- neuronnetworkai｜Neuron Network｜@NeuronNetworkAI｜打新｜focus:false｜links.x=https://x.com/NeuronNetworkAI｜极早期官号（tw=8、fwing=8），自建 SVM AI 链已上线并有 Solana 主网 soon 预告，仍可参与
- uormapp｜Uorm｜@uormapp｜挖矿｜focus:false｜links.x=https://x.com/uormapp｜移动挖矿项目官号公告首次减半（速率降 50%）在即并提醒仍可按现速率参与，属可参与事件，按挖矿类收录。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 支持的可编程发射台官号极早期（tw16/fwing13），已发预告视频称即将上线并已在 Chikyū 测试网可参与，按官方预告优先收录。）, @keepitKrocco（官号日更 meme 图/短视频，无任何 mint、代币或参与预告，不满足“仍可参与”，列观察待其官宣。）
- reject (24): @lazersays（个人号，内容为美食城市闲聊，无项目打新信息）, @OutcomeAhmed（Outcome 已上线运营近四个月，属已发币/已上线项目，非极早期）, @davidpiegaro（个人号，AI/预测市场评论，非项目官号）, @realfi_co（RealFi 已上线运营、有市值与 APY 数据，属已发币老项目）, @InsulaWorld（$INSULA 已发币并在 Robinhood 链上线运行，属已上线项目）, @crypto_ninjas（新闻科普媒体号，非项目官号）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号）, @hollows_nft（Hollows NFT 已完成 mint 阶段（8月已 minted），属已上线老项目）, @arilitan（个人号，前 LayerZero COO，非项目官号）, @OranguNation（已是上线多年的数字艺术/版画发售项目（OpenSea 合集、作品分发给社区），非极早期可参与打新。）, @ereborbank（持牌银行官方号，内容为存款、信贷与办公扩张，属传统金融实体，非加密打新。）, @baltexio（跨链隐私兑换产品已正式上线运营（个人账户、合作路由），属已上线老产品，不在打新范围。）, @amiasmg（个人号（QED Investors 合伙人、前财政部官员），内容为 Fintech/AI 观点，非项目官号。）, @QuantumCats（已上线并可在 Wizard Portal 交易的比特币 NFT 老项目，活动为派对/持有人空投，非早期打新。）, @CryptoWax_NxS（以比特币行情日报与区块科普为主的媒体型账号兼售编号卡片，属新闻/内容号，非打新。）, @hamieverse（已上线的 TCG 卡牌游戏 IP（Comic Con 发布、有赛事与周边），推文仅赛事与顾问加盟，无打新线索。）, @QEDInvestors（老牌 fintech 风投机构号，内容是行业报告与播客，无任何项目发射或可参与动作，非打新标的。）, @Bitcoin_Punks_（2023 年已完成 10k 铭刻的比特币 PFP 老项目，二级市场长期流通，非极早期。）, @Bakxys（个人号（LayerZero CBO），内容是公司合作与 ATLAS 上线等既有进展，非项目官号也无新发射。）, @bitcoinshroom（2023 年 Ordinals 老铭文合集，已在 Magic Eden 二级流通，属老项目非极早期。）, @LayerZero_Labs（LayerZero Labs 官方公司号，ZRO 早已发币上线，属成熟基础设施老项目，推文仅为财库增持公告。）, @blakecduncan（个人开发者号（Alchemy），内容是技术讨论与以太坊升级观察，无独立项目或发射预告。）, @LoopScale（Solana 链上借贷协议已上线运营（含金库暂停与安全事件公告），属成熟项目非极早期打新。）, @HalseyHuth（个人号，任职 Moonpay/Paybox，内容是 AI Agent 行业观察，非项目官号且无发射预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3027)：ufNext=2782, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
