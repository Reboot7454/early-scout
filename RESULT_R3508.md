# RESULT R3508

- 时间：2026-12-26 08:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.193 -> 114.193 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1896 -> 1946 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2992963)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @astra_hood（该项目是 Robinhood Chain 上的动漫 PFP 官方号，但最早一波 mint 已在 7-30 前结束，目前处于持有者阶段和第三方 giveaway 引流，需要确认是否仍有可参与入口。）, @kerlve（内容创作者/0xMiden 贡献者，转述 itia genesis 将于 12-29 13:00 UTC 在 OpenSea launchpad 发售 1111 份，但本人并非 itia 官方账号，缺少官号确认。）, @deadpouule（在运营的 Ink 链 meme 发射台 Hookit 创始人号，平台已上线且代币已在交易，暂无可参与的早期开盘窗口。）, @Zibitechfun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方号刚建号数日（tw=5、fwing=2），官号宣布 ZIBITECH 已上线并附 Solana 地址，属极早期仍可参与。）
- reject (30): @maciekmikula（xAI/SpaceX 模型训练工程师个人号，全程只谈 AI 训练，无任何加密项目或 mint 预告。）, @Joseadeoye（个人日常吐槽型账号，近期内容为随机闲谈与他人 mint 链接，无自有项目或官号预告。）, @Merynlo（个人号，仅参与并转发 BLOCKBOND、Plumps、Circ 等他人 free mint，自己无项目官号。）, @yugenioo（NFT 数据观察类个人号，只发市场观点和智能钱包统计，无项目或发行预告。）, @Mahoragapolymat（vibecoding 开发者个人号，原创极少且无任何项目官宣或 mint/预售信息。）, @wslhca（香港 NFT 收藏玩家个人号，仅参与 BLOCKBOND/ink20 等他人活动，非项目官号。）, @0xAvii1（SeizeCTRL/ovolsnft 社区经理个人号，仅评论和参与项目，无自有发行或官宣。）, @dilgsy（BAYC 持有者个人收藏号，近期只讨论购买 Chimpers、Azuki、Moonbirds，无项目或发行预告。）, @CanaryFunds（已发行多只 Nasdaq 加密 ETF 的成熟机构，非极早期项目也无可参与打新入口。）, @Megalodon9491（个人 KOL 号转发 Canton 链上 $YESSAH 等已开盘代币并带邀请码，非项目官号。）, @amiasmg（QED 投资人个人号，仅转推 fintech/AI 评论，无项目方官号身份或打新内容。）, @TheCryptoPills（2021 年起的老 NFT 艺术合集持续展示已发售作品，非新发早期项目。）, @xiaozhanyangx（个人 TapeOut 开发者/博主的日常与技术分享，非项目官方号。）, @QEDInvestors（全球 fintech 风投机构号，内容为已投公司研究与行业报告，与打新无关。）, @hashdex（成立多年的加密 ETF 资管机构号，内容为已上市产品与市场展望，非早期项目。）, @Bakxys（LayerZero Labs CBO 个人号，转述 ATLAS 已上线的产品消息，无早期参与或打新入口。）, @Rafacampos271（个人粉丝号推广已上线的 $DOG Solana memecoin，非项目极早期官号，不符合新收录条件。）, @LayerZero_Labs（LayerZero 已是成熟跨链基础设施且 ZRO 已上线，官号仅公告增持，非极早期可参与项目。）, @DiscoveryAlert（澳洲 ASX 矿业股票资讯/选股提醒服务，非加密打新项目，属股票行情类。）, @blakecduncan（Alchemy 工程师个人号，讨论以太坊与 AI 技术，非项目极早期官号。）, @clanker_world（已在 Base/Ink 运行的成熟发币台，粉丝 3.7 万且持续发币，非极早期可参与项目。）, @LoopScale（已上线的 Solana/Base 链上信贷协议，产品持续运营，非极早期打新项目。）, @HalseyHuth（Moonpay/PayBox 成员个人技术分享号，非独立项目官号，不适合建新卡。）, @PayBox（AI 代理钱包产品已上线 iOS/Android/Web，属成熟基础设施，非极早期可参与打新。）, @kleffew94（个人技术分享号（x402 贡献者），内容为观点与产品体验，非极早期项目官号。）, @caleb_banister（LayerZero 联合创始人个人号，发文稀少且非新项目官号，LayerZero 自身已成熟上线。）, @arilitan（个人号（前LayerZero COO），仅有零星个人观点与转推，无官方项目预告或可参与入口。）, @omniriskio（AI风控分析类内容号，通篇为交易格言式叙述，无代币、mint、白名单或任何可参与入口。）, @MichaKlein1（艺术家个人号，指向已上线多年的Crypto Pills老NFT系列，非极早期新项目且无新铸造。）, @Jova_Beta（$DOG社区KOL号，代币早已上线、当前仅做共识宣传与MV推广，非极早期项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3509)：ufNext=1946, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
