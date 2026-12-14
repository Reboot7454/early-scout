# RESULT R2954

- 时间：2026-12-14 15:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 28.828 -> 28.679 | spendUsdEst≈0.1380
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2249 -> 2299 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=109 nonNft=103 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=34 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=386, bytes=2849019)

## 新收录 (6 张)

- brotheronhood｜Brotherhood NFT｜@BROTHERONHOOD_｜打新｜focus:false｜links.x=https://x.com/BROTHERONHOOD_｜官号预告Robinhood Chain免费NFT白名单12月14日开放，极早期可参与
- bnb-punkss｜BNB Punks｜@BNB_Punkss｜打新｜focus:false｜links.x=https://x.com/BNB_Punkss｜官号预告BNB Chain 10k Punks白名单开放，极早期可参与
- bnboujee｜Broke N Boujee｜@BNBoujee_｜打新｜focus:false｜links.x=https://x.com/BNBoujee_｜官号预告BNB Chain免费mint即将到来，极早期可申请
- telupixelsrh｜Telu Pixels｜@TelupixelsRH｜打新｜focus:false｜links.x=https://x.com/TelupixelsRH｜官号预告Robinhood Chain 2000像素英雄即将mint，白名单开放，极早期可参与
- talktomyhandnft｜Talk To My Hand｜@talktomyhandnft｜打新｜focus:false｜links.x=https://x.com/talktomyhandnft｜官号确认12月19日OpenSea mint，极早期可参与
- coreamm｜CoreAMM｜@CoreAMM_｜Elysium 生态｜focus:false｜links.x=https://x.com/CoreAMM_｜Elysium 上极早期 prop AMM 官号，2026-12-09 建号，已在链上部署并上线公共预言机，仍可参与。

## 观察 / 拒绝

- watch (3): @HeronMarkets（Elysium 生态极早期 swap 原语，尚无代币/mint，列观察。）, @Borsa_HL（Hyperliquid 交易前端，2024 建号且已跑满 22 周积分分发，非极早期，暂列观察。）, @folio_market（代币化股票平台，白名单已关闭、产品已上线，非极早期，暂列观察。）
- reject (44): @SparklingAI（已上线交易应用，非极早期打新，无新代币发行预告）, @UpscaleTrade（Web3 prop firm 已运营，非极早期打新）, @blynt_ai（AI语音模型公司，非加密打新项目）, @Curiumai（AI营销SaaS公司，非加密打新）, @jumpaheadai（小企业技术平台，无推文无加密属性）, @trytalp（AI意图模拟公司，非加密打新）, @teton_ai（医疗AI公司，2023年老号，非加密打新）, @0xKreko（个人KOL号，非项目官号）, @artemis_intel（链上分析工具已运营，非极早期打新）, @Peenutslmao（个人交易KOL号，非项目官号）, @hypurrworld（3D游戏世界已上线，游戏类不收）, @OrdiLinkTrade（已发币上线交易平台，非极早期打新）, @exoticdotxyz（股票代币化交易平台已上线，非极早期打新）, @crypto_ninjas（新闻媒体号，CAS20仅科普解读，不收）, @perptools（perp DEX已运营，非极早期打新）, @blupryntco（合规基础设施公司，非极早期打新）, @TheSuitedApes（成熟NFT项目，非极早期打新）, @Doxx3d_NDCC（RWA KOL号，非项目官号）, @tradeparagon（Hyperliquid前端已运营，非极早期打新）, @LayerZero_Labs（LayerZero官方老号，非极早期打新）, @UseDarius（已发币上线，非极早期打新）, @Outcomexyz（预测市场已运营，非极早期打新）, @caleb_banister（LayerZero联创个人号，非项目官号）, @HeronMarkets（Elysium上swap市场已上线，非极早期打新）, @entropyIO（股票代币化交易平台已运营，非极早期打新）, @arilitan（个人号，非项目官号）, @CoreAMM_（Elysium上AMM已上线运营，非极早期打新）, @Borsa_HL（Hyperliquid前端已运营，非极早期打新）, @folio_market（股票代币化平台已运营，非极早期打新）, @hypurrworld（游戏项目且已上线运营多时，非极早期打新，按规则不收。）, @OrdiLinkTrade（代币 $ORDILINK 已上线并有回购销毁，属已发币的老项目。）, @exoticdotxyz（股票交易平台已上线运营，非极早期打新，属已成熟产品。）, @crypto_ninjas（研究型新闻媒体号，非项目官号，按规则不收。）, @perptools（DEXTools 旗下永续 DEX 已成熟运营，属基础设施老项目。）, @blupryntco（合规区块链基础设施层，属基础设施老项目，非打新。）, @TheSuitedApes（成熟 NFT 项目已运行多年、持续更新 litepaper 与谜题，非极早期。）, @Doxx3d_NDCC（个人 RWA 喊单/KOL 账号，非项目官方，无 mint/申领入口，不收。）, @tradeparagon（Hyperliquid 交易前端已上线运营，非极早期打新，不收。）, @LayerZero_Labs（LayerZero 官方基础设施号，成熟项目非打新。）, @UseDarius（$DARIUS 已发币上线，属已上线项目，不收。）, @Outcomexyz（Hyperliquid 预测市场已成熟上线，非极早期。）, @caleb_banister（LayerZero 联创个人号，非项目官方打新。）, @entropyIO（已融资上线的交易平台，成熟项目，不收。）, @arilitan（个人号（Ari Litan，前 LayerZero COO），非项目官号，不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2955)：ufNext=2299, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
