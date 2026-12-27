# RESULT R3600

- 时间：2026-12-28 06:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.211 -> 112.206 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 262 -> 312 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=3000247)

## 新收录 (4 张)

- usecardio｜Card｜@usecardio｜打新｜focus:false｜links.x=https://x.com/usecardio｜极早期官号（fwing=1，tw=28），Robinhood Chain 首个无KYC加密卡，已上线可参与，属打新类早期项目。
- stepsolex｜StepSole｜@stepsolex｜挖矿｜focus:false｜links.x=https://x.com/stepsolex｜极早期官号（fwing=10，tw=95），Solana Move-to-Earn 项目，免费7天试用可参与，属打新/挖矿类早期项目。
- hashlandsfun｜Hashlands｜@hashlandsfun｜打新｜focus:false｜links.x=https://x.com/hashlandsfun｜极早期官号（fwing=0，tw=5），SatRush 生态地下文明项目，$LANDS 已发 CA 可参与，属打新类早期项目。
- trygrowfun｜Grow｜@TryGrowfun｜打新｜focus:false｜links.x=https://x.com/TryGrowfun｜极早期官号（fwing=0，tw=1），Solana 免费多人沙盒，明确尚未发币、可参与，属打新类早期项目。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期模块化代币发射台，testnet 全面开放仍可参与。）
- reject (29): @patnir（个人号（Base/Coinbase 员工），非项目官号，无打新标的。）, @deepfilip（个人号，内容为灵修/呼吸主题，与加密打新无关。）, @DawnglassOnline（游戏项目且 $DAWN 已发币上线（DEX 已付、token LIVE），按规则游戏与已上线项目不收。）, @migo5468（个人号，转发 NFT 社区内容，非项目官号。）, @thelastwalle（Solana 多人生存游戏，按规则游戏类不收。）, @kingxnclaiir（个人 KOL 号（CM @_alphavault），非项目官号。）, @amiasmg（QED 合伙人个人号，属 VC 个人账号，非项目官号且非极早期。）, @satflow（已有成熟产品与借贷/交易功能的 Ordinals 市场，属已上线老项目。）, @QEDInvestors（老牌 fintech 风投机构官号，非打新项目。）, @ord_net（已成型的 Ordinals 收藏/拍卖平台，已上线运营，非极早期。）, @LuKy_ZeRo（个人账号在 GIWA 测试网刷 GAMA 活动，非项目官号。）, @lasercatgg（已上线的 Solana 狙击/跟单交易工具，属成熟产品非极早期项目。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号。）, @Ordinal_io（2023 年创建的成熟 Ordinals 市场平台，已上线运营非极早期。）, @LibertySwapFi（已上线并已发币 $PCOCK 的 PulseChain 跨链 DEX/发射台，属成熟项目。）, @LayerZero_Labs（LayerZero 官方声明号，ZRO 早已上线，仅 2 条财库增持公告，属已发币老项目。）, @trygamma（Gamma.io 为 2021 年成立的 BTC Ordinals 发行交易平台，4.4 万粉丝，成熟平台非极早期。）, @612ceros（15 家交易所联盟 KOL，只发 BTC 行情与 ETF 新闻解读，属媒体/KOL 号不收。）, @blakecduncan（Alchemy 基础设施工程师个人号，谈智能账户/EIP/开发工具，非项目打新。）, @LoopScale（Loopscale 是已在运营的 Solana 订单簿借贷协议，3.6 万粉丝，成熟 DeFi 非新发行。）, @HalseyHuth（Moonpay/PayBox 的 AI 从业者个人号，内容为 x402 生态点评，属个人号不收。）, @PayBox（PayBox 钱包已全端上线（iOS/Android/Desktop/Web）且 4.5 万粉丝，属已上线的成熟基础设施。）, @kleffew94（x402 合作者、前 Coinbase AI GTM 的个人观点号，无任何自身项目发行。）, @caleb_banister（LayerZero 联合创始人的个人玩梗号，推文仅表情/短链，无任何新发行信息。）, @arilitan（LayerZero 前 COO 个人号，原创仅 2 条且内容为生活/投资感慨，非项目打新。）, @extendedapp（Perp DEX 已发币 $XTEN 并进入回购销毁与空投签署期，非极早期未开盘项目。）, @omniriskio（链上风险情报分析工具，推文为泛行情解读，无代币或早期参与入口且已停更半年。）, @Keji_Giwa（拉各斯水上乐园 Giwa Gardens 创始人的个人号，内容为线下实体与纠纷声明，与加密无关。）, @lifofifo（Ordinals 市场 ◉RD 已运营上线，无新代币或铸造，属成熟平台方个人号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3601)：ufNext=312, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
