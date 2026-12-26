# RESULT R3512

- 时间：2026-12-26 10:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.166 -> 114.164 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2096 -> 2146 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=420, bytes=2997716)

## 新收录 (2 张)

- twoinklock｜Twolock｜@Twoinklock｜打新｜focus:false｜links.x=https://x.com/Twoinklock｜项目自有官号12-25刚建，仅4条推文，双钥匙抗量子金库产品与$TWO同日上线，极早期仍可参与
- tapchyfun｜Tapchy｜@Tapchyfun｜台子/Meme｜focus:false｜links.x=https://x.com/Tapchyfun｜极早期发射台（14 推/4 粉），比特币实时价格决定刻录 Rune，Solana 交易，预告将上 DEX，仍可参与。

## 观察 / 拒绝

- watch (4): @kerlve（个人KOL转述 itia genesis（12-29 13:00 UTC、Opensea、ETH、1111 supply）开盘细节，非项目官方账号，先列观察）, @QuantumArena_（AI agent 研究实验平台，已发 CA 且功能已上线，非极早期打新。）, @Zibitechfun（Solana 后量子安全基础设施，已发币上线，属基础设施类不收。）, @tryratioxyz（Solana 人物交易平台，已发 $ratio 代币并上线，非极早期。）
- reject (28): @yugenioo（个人NFT数据观察KOL号，非项目官号，无任何mint/预售线索）, @Mahoragapolymat（个人vibecoding账号，原创极少且无项目官网与任何发行预告）, @wslhca（NFT收藏玩家个人号，内容是参与他人mint，非项目官号）, @astra_hood（Robinhood Chain 上PFP合集已于7-8月完成mint上线，非极早期且无新发行窗口）, @0xAvii1（NFT社区经理个人号，多为闲聊行情，无自有项目或发行线索）, @dilgsy（BAYC持有人个人收藏号，聊Chimpers/Moonbirds老NFT，无任何发行预告）, @skizdidlyidler（创始人个人号，仅一句「Coming soon!」无对象无链接，非项目官方预告）, @bercankilic（micro-AGI/Shift 创始人个人号，内容为AI观点与数据采购，无代币/mint线索）, @HashEmpireGame（Solana 链上挖矿游戏，属游戏类且已上线主网/测试网，非打新标的。）, @amiasmg（QED 投资人个人号，非项目官号。）, @TheCryptoPills（老 NFT 项目，已发币上线多年，非极早期。）, @deadpouule（Hookit 创始人个人号，非项目官号。）, @QEDInvestors（VC 机构号，非打新项目。）, @Bakxys（LayerZero CBO 个人号，非项目官号。）, @Rafacampos271（$DOG 社区粉丝个人号，非项目官号。）, @LayerZero_Labs（LayerZero 官方号，ZRO 早已发币上线，仅发财政增持声明，不属极早期、也无法参与打新。）, @blakecduncan（Alchemy 工程师个人号，发技术观点与 ETH 动态，非项目官号。）, @clanker_world（已成熟上线的 Base 发币平台，官号 3.7 万粉、5 万推，非极早期。）, @LoopScale（Solana 上已上线的借贷协议，多产品运行中，非极早期打新。）, @HalseyHuth（Moonpay/Paybox 成员个人号，发 x402/代理观点，非项目官号。）, @PayBox（已全平台上线的 AI 代理钱包产品，4.5 万粉，属成熟基础设施非极早期。）, @kleffew94（x402 联合作者个人号，发行业观点，非项目发行官号。）, @caleb_banister（LayerZero 联合创始人个人号，偶发发推，非新项目官号。）, @arilitan（前 LayerZero COO 个人号，发生活/投资随感，非项目官号。）, @AnubisLayer1（Anubis Chain 主网已于4月上线，已有2亿笔交易、20万合约及代币化股票业务，属于已上线的成熟L1而非极早期可参与项目。）, @omniriskio（OmniRisk 是 AI 加密风险情报/数据看板类基础设施，官号无任何 mint、预售或发行预告，属工具类不收。）, @MichaKlein1（Micha Klein 本人艺术家个人号，内容为个人言论与转推，其 Crypto Pills 为多年老 NFT 项目，个人号不收。）, @Jova_Beta（该号为 $DOG（Doge on Bitcoin）社区 KOL 个人号，$DOG 早已上线并持续营销，老币社区号不收。）
- 404/失效 (2): @qaidotfun, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3513)：ufNext=2146, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
