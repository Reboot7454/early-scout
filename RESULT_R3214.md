# RESULT R3214

- 时间：2026-12-20 02:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 113（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 1、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 127.858 -> 127.74 | spendUsdEst≈0.1110
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2781 -> 2831 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=45 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2943546)

## 新收录 (2 张)

- launchsumi｜Sumi｜@launchsumi｜台子/Meme｜focus:false｜links.x=https://x.com/launchsumi｜Ink 链上刚上线的极早期 launchpad 官号，已可实际参与发币，且官网、链上证据齐全。
- paperman-evm｜Paperman｜@Paperman_evm｜打新｜focus:false｜links.x=https://x.com/Paperman_evm｜极早期 NFT 项目官号，Allowlist 免费 mint 仍在可参与阶段，无钟点也收录。

## 观察 / 拒绝

- watch (4): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期meme发射台官号，社区开放仍可参与）, @caliofun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium上极早期发射台，代币自带HyperCore上币基金仍可参与）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 生态极早期 AI agent swarm 基础设施，官号活跃、有官网与开源代码，仍处 hackathon 阶段可参与。）, @unseendotmoney（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 上隐私交易基础设施，官号活跃、有官网与产品数据，仍处早期可参与。）
- reject (28): @muchl33t（创始人个人号，非项目官号，推文多为 NFT 观点与他人项目点评。）, @jakaria_OG（个人 KOL 视频号，内容为替其他 NFT 项目做解析，不是项目官号。）, @SUCKRPUNCHD（粉丝/二创号，反复给他人 NFT 项目刷推广图，无自身项目与参与入口。）, @joycesticks（ResearchHub 联合创始人个人号，内容为科研众筹提案，与打新无关。）, @GiacomoFenzi（密码学研究者个人号，内容为 FlashProve 论文与代码，无打新要素。）, @saprmarks（Anthropic 安全研究员个人号，讨论 AI 治理政策，与加密打新无关。）, @Octos_official（GameFi/游戏基础设施平台，产品已上线运行且属游戏类，按规不收。）, @UseArtisan（已上线加密账单支付产品（美国居民开放测试），属支付基础设施而非打新。）, @parano1d_chain（已发币上线并运行多月的PoW L1，非极早期打新）, @abliondotai（AI聊天产品官号，非加密打新项目）, @LayerZero_Labs（LayerZero Labs官方公司号，非极早期打新）, @Bound_Exchange（Beta已上线交易产品，非极早期打新）, @caleb_banister（LayerZero联合创始人个人号，非项目官号）, @harmonixfi（已有产品与代币的收益优化协议，非极早期）, @arilitan（LayerZero前COO个人号，非项目官号）, @Numpayapp（已发币并运行回购销毁的支付产品，非极早期）, @amiasmg（QED 投资人个人号，内容为 fintech 观点，非项目官号。）, @QEDInvestors（传统 fintech VC 机构号，非加密打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号。）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊技术讨论。）, @LoopScale（已上线成熟借贷协议，非极早期项目。）, @HalseyHuth（Moonpay/PayBox 相关个人号，非项目官号。）, @PayBox（已上线多端产品（iOS/Android/Web）的成熟钱包/Agent 支付项目，非极早期。）, @omniriskio（AI 风险情报分析工具号，内容为行情观点，非打新项目。）, @ryanzarick（LayerZero 联合创始人个人号，非项目官号，且 LayerZero/Zero 已上线非极早期可打新项目）, @CryptoLoser9（中文加密 KOL/投资人个人号，非项目官方账号，无打新或预售信息）, @OrdDropz（Ordinals 发射/市场平台官号，已长期运营且非极早期新项目，无新 mint 预告）, @axcess_finance（机构信贷 DeFi 协议官号，已上线并有真实贷款数据，属基础设施而非极早期打新）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3215)：ufNext=2831, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
