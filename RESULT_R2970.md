# RESULT R2970

- 时间：2026-12-15 00:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 25.526 -> 25.364 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3049 -> 3099 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=99 nonNft=91 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=65)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2841867)

## 新收录 (2 张)

- sovereigncats27｜Sovereign Cats Society｜@SovereignCats27｜打新｜focus:false｜links.x=https://x.com/SovereignCats27｜该官号宣布改名并迁到 Robinhood Chain，尚未 mint 前就已有实体资产国库，12-10 公布合作与 GTD/FCFS 分配，属于极早期且仍可参与。
- ant-clubz｜antclub｜@ant_clubz｜打新｜focus:false｜links.x=https://x.com/ant_clubz｜官号简介明示 FREE MINT 2027 Loading，12-12 预告项目仍在推进，并引导加入 Alpha Vault 社区；账号极早期且仍可参与，因此按新门槛收录。

## 观察 / 拒绝

- watch (4): @icnumbrs（这是 Robinhood Chain 上的链上 1-bit glyph 项目，来自 Discord #alpha-1，很新颖，但免费 mint 已在 12-14 minted out，目前仅剩二级市场，因此先列观察，等待后续动向。）, @TheNFTColl（NFT alpha 汇总/联名社区号，内容均为第三方项目宣发，自身无官方 mint 或预售。）, @nftcirclexx（与 @TheNFTColl 同体 NFT alpha 汇总号，仅宣传他人项目，自身无官方预告与可参与入口。）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain 后量子 NFT 市场官方号，Genesis WL 已开放，官号确认 12-18 13:00 UTC 免费 mint，极早期可参与。）
- reject (28): @legiondyor（这是个人交易 KOL 账号，推文只是询问推荐哪些 memecoin，没有任何项目方或代币发行线索。）, @BioStone_chad（这是全职 KOL 的交易日常和行情观点号，明确拒绝推广项目，没有自己的发行或打新线索。）, @AntaresNuclear（这是美国核能微堆实体公司，只发布 TANDF 补助、铀供应等传统工业和政策新闻，不属于加密打新范围。）, @bcamhi（这是 Cognition 营销负责人的个人账号，只讲 Devin 品牌的户外广告和内部管理，不是项目官方号。）, @0xave（这是 Frachtis 风投创始人的个人号，只谈投项目、监管和 AI 活动，不是项目方官方号。）, @crypto1000x17（这个账号只有 55 个粉丝，原创推文为 0，19 条全是转推，没有任何可以判断的项目信息。）, @chubbicorn206（这是个人 NFT 玩家号，只发 $CETS 社区头像和玩梗内容，没有任何项目方发行或可参与的打新预告。）, @midcurver（这是个人炒币闲聊账号，只发 $purr 喊单、邀请码和自嘲，没有任何项目方发行线索。）, @trueteller88（这是用中文播报 meme 行情的 KOL 和资讯号，不是项目方官方账号，也没有任何可参与的发行信息。）, @crypto_ninjas（该账号是加密新闻媒体号，只报道 CAS20、量子安全等资讯，既不是项目官号，也不提供可参与入口，因此按规则不收。）, @perptools（PERPTools 是 DEXTools 官方永续 DEX，已上线 LayerZero ATLAS 并正常运营，因此不属于极早期打新。）, @Spawn（spawn.co 是已运营的游戏创作平台，官号只发布 moments 与版本更新，因此属于游戏类，不收录。）, @keepitKrocco（该账号是卡通鳄鱼角色的日常内容号，官号全程没有提及任何 mint、代币或白名单，因此目前没有可参与的入口。）, @raselbdali（该账号是个人 KOL 或挖矿推广号，用邀请链接刷 Kin 等项目，并非项目官方推特。）, @DarkPinoCoin（$DPINO 已发币上线，并运营 App、预测市场和 Launchpad，属于存续 Meme 项目。）, @orca_build（Orca 是已经上线并持续发版的开源 AI Agent 工具，属于基础设施软件，并非打新项目。）, @ParthBhovad（该账号是个人开发者号，推广 Web2 截图应用在 Peerlist LaunchPad 上架，不是加密打新项目。）, @LayerZero_Labs（LayerZero 官方机构号，项目已上线且 $ZRO 已发币，属老项目/基础设施，非极早期可参与打新。）, @caleb_banister（LayerZero 联创个人号，属个人账号，非项目官方打新号。）, @Annee_HQ（NFT 研究/KOL 个人号，非项目官方号，仅转发讨论他人 mint。）, @arilitan（前 LayerZero COO 个人号，个人账号且推文极少，无打新内容。）, @amiasmg（QED Investors 合伙人个人号，属 VC 个人账号，非项目官方。）, @QEDInvestors（fintech 风投机构官方号，非加密项目，无 mint 或预售。）, @Bakxys（LayerZero CBO 个人号，个人账号且内容为 ATLAS 上线公告，项目已上线。）, @blakecduncan（Alchemy 工程师的个人号，只谈后量子签名与监管政策，无独立项目/发行或可参与机会）, @LoopScale（Solana 上已上线运营的借贷协议，TVL/金库成熟且刚经历攻击停摆，非极早期且无可参与发行）, @HalseyHuth（PayBox 创始人个人号，内容为 AI Agent 技术随笔与 Ship 动态，非项目官号亦无发行）, @PayBox（面向 AI Agent 的钱包/卡片产品已全平台上线，属成熟基础设施，无发行、预售或挖矿参与入口）
- 404/失效 (2): @nap, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2971)：ufNext=3099, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
