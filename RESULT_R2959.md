# RESULT R2959

- 时间：2026-12-14 18:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 27.896 -> 27.73 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2499 -> 2549 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=70 nonNft=63 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=387, bytes=2851794)

## 新收录 (4 张)

- clank-inu｜Clank｜@clank_inu｜台子/Meme｜focus:false｜links.x=https://x.com/clank_inu｜Base链极早期Meme，官号仅1条倒计时配图预告，官网+代币未上线，符合极早期预热收录。
- zuvanetwork｜Zuva Network｜@ZuvaNetwork｜挖矿｜focus:false｜links.x=https://x.com/ZuvaNetwork｜面向非洲的手机优先挖矿网络，iOS 小程序刚上线、代币未发，官号持续号召挖矿，仍处极早期可参与。
- theminenetwork｜The Mine Network｜@TheMineNetwork_｜挖矿｜focus:false｜links.x=https://x.com/TheMineNetwork_｜官号极早期、主网未上线，Telegram 手机挖矿仍可参与且有代币销毁预告
- bitkuobko｜Bitkuo Launchpad｜@BitkuoBKO｜台子/Meme｜focus:false｜links.x=https://x.com/BitkuoBKO｜极早期多链发射台官号，粉丝极少仍可参与 Launchpool/IDO，属台子类

## 观察 / 拒绝

- watch (1): @SpringX_Finance（Monad 上的收益协议已上线并有 xSX 代币，Season II 与空投仅预告，暂列观察。）
- reject (27): @stayliquidshow（加密访谈播客/媒体号，非可参与项目，非打新。）, @trytalp（AI初创（模拟人类意图），无代币/mint迹象，非加密打新。）, @teton_ai（2023年老项目，医疗AI硬件公司，非加密打新。）, @0xKreko（个人KOL/艺术家号，非项目官号，仅转述他人mint。）, @artemis_intel（链上分析工具，已发代币SPARTAN，非极早期新项目。）, @Peenutslmao（个人交易KOL号，刷屏喊单，非项目官号。）, @NeetikaBansal（Stripe员工个人号，非加密项目。）, @alexmichael（个人内容号，发网络趣闻，非项目官号。）, @nipuxx（YC支持的AI扩散模型初创，无代币/mint，属AI基础设施。）, @pennywhaleio（PENNY 代币已上线 280 天并每日发布报价，属于已发币运行中的 GameFi，不符合新收录。）, @OrdiLinkTrade（产品与 $ORDILINK 已在主网运行并有燃烧追踪，属已上线交易台，非极早期打新。）, @brosick69（个人 KOL 内容号，主要为 TapeOut、MEXC 等推广，非项目官号。）, @exoticdotxyz（代币化股票交易平台，DeepSeek pre-IPO 市场已正式 live，属已上线产品。）, @crypto_ninjas（加密新闻与研究媒体号，只做资讯解读，非项目方。）, @perptools（DEXTools 旗下永续 DEX，产品成熟且运营已久，非极早期。）, @blupryntco（合规区块链基础设施公司，机构向，非极早期发行项目。）, @lakzonevn（每日 NFT mint 汇总的第三方日历型 KOL 号，本身非项目方。）, @newonpolsia（AI 应用平台新用户公告流，非加密打新机会）, @emcd_io（成熟矿池基础设施，非极早期打新项目）, @NoosProtocol（代币已上线并持续增发、做质押与 DEX，属成熟基础设施非极早期）, @folio_market（代币化股票交易平台，候补名单已关闭且非极早期打新）, @hydration_net（老牌 DeFi 且遭攻击，非极早期打新）, @WecanGroupSwiss（老牌合规公司代币已上线多年，非极早期打新）, @KuCoinFutures（交易所合约业务号，非项目打新）, @WeAreTellor（老牌预言机基础设施，代币早已上线，非极早期打新）, @blockfrost_io（2020年老项目，官号已宣布关停迁移，非极早期打新标的。）, @mezzanine_fi（2023年已上线运营的分级收益协议，无新代币发射，不属于极早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2960)：ufNext=2549, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
