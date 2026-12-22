# RESULT R3366

- 时间：2026-12-23 06:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.361 -> 116.36 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1030 -> 1080 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=65 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=362, bytes=2885242)

## 新收录 (1 张)

- stowawaysink｜Stowaways｜@StowawaysInk｜打新｜focus:false｜links.x=https://x.com/StowawaysInk｜官号自述Ink链上5000海生物free mint且钱包检查器已上线，极早期仍可参与（无钟点也收录）。

## 观察 / 拒绝

- watch (0): 无
- reject (33): @ftosol（加密图集/评论KOL号，非项目官号，无打新发行或参与入口。）, @RicpBkk（个人build-in-public开发日志，RustMine无发行或可参与入口，属个人号。）, @moonxfi（$MNX已在bankrbot上线并公开CA交易，属已发币上线，不再极早期。）, @rushb_game（浏览器游戏已上线运营并已发出代币，属游戏+已发币。）, @DRPC777（医疗/预测分析KOL个人号，内容为AI与推广贴，非项目官号。）, @deepenfi（$DEEPEN已在Ink上线交易并有CA与持仓数据，属已发币上线。）, @abdullababakre（创始人个人号，Jarvis为消费硬件$99法币预售，非加密打新。）, @neham_jain（Meshy AI员工个人号，内容为AI模型与开源游戏，非打新项目。）, @quackle_io（AI assistant互通基础设施产品，官号无任何代币/mint/预售线索。）, @unique_yeesha（个人KOL号，非项目官号，仅转发与个人内容）, @TruePrintSeal（链上研究/情报平台，属基础设施，非打新标的）, @amiasmg（QED投资人个人号，非项目官号）, @100（营销/内容品牌号，无打新或代币发行）, @blaack_mambaa（Web3游戏营销顾问个人号，非项目官号）, @QEDInvestors（传统VC机构号，非加密打新项目）, @Bakxys（LayerZero高管个人号，非项目官号）, @Testnetly（测试网聚合导航平台，属基础设施/媒体，非打新标的）, @LayerZero_Labs（已发币老项目LayerZero官方号，非极早期）, @SoloFuryPool（已上线运营的SHA-256矿池，属基础设施，非打新项目）, @blakecduncan（Alchemy 工程师个人号，仅讨论智能账户与以太坊升级，无新项目发行或任何早期参与入口。）, @Peplord（PulseChain/HEX 内容与行情 KOL，PulseTickers 已成型，非极早期新项目官号。）, @CrusherHODL（PulseChain 喊单/分析 KOL，纯内容与 YouTube 导流，无自身项目发行或早期参与口。）, @QRLedger（QRL 量子抗性链 2017 年老项目，主网与 $QRL 早已上线，不属极早期。）, @LoopScale（Solana 借贷协议已上线运营多年，多 vault 与 TVL，属成熟项目而非极早期。）, @HalseyHuth（个人号（Moonpay/PayBox 建设者、前投资人），内容为行业点评与替他人项目导流，无自身发行。）, @bittensor（Bittensor 官号无任何原创（20 条全为转推），且项目与 $TAO 早已上线，非极早期。）, @PayBox（PayBox 产品已在 iOS/Android/Desktop/Web 全面上线并跑通集成，属成熟产品，无新 mint/预售窗口。）, @kleffew94（个人号（x402 合著者、前 Coinbase/Replit），输出观点与体验帖，无项目发行或打新入口。）, @PQabelian（Abelian 量子抗性隐私链主网与 $ABEL 已上线多年，近期仅钱包功能与科普宣传，非极早期。）, @QANplatform（2019年至今的量子抗性L1老项目，主网/测试网长期运行并已发币，非极早期、无新打新参与窗口。）, @caleb_banister（LayerZero Labs联创个人账号，非项目官号，内容以闲聊转发为主，不属收录范围。）, @cellframenet（2018年创立的老项目，已发币并持续推进节点5.8稳定版，属成熟链项目非极早期打新。）, @arilitan（Ari Litan个人账号（前LayerZero COO），仅少量转推与闲聊，非项目官号、无打新动作。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3367)：ufNext=1080, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
