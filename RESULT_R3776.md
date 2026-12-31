# RESULT R3776

- 时间：2027-01-01 00:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.303 -> 108.295 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": ["LeanPad (@LeanPad_) · 01-01 00:19 CST"]}
- ufCursor: 2828 -> 2878 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=404, bytes=3012549)

## 新收录 (2 张)

- inkedpump｜InkedFun / INKED PUMP｜@Inkedpump｜台子/Meme｜focus:false｜links.x=https://x.com/Inkedpump｜Ink 主网社区发射台官号预发布，$INKED 定档 2027-01-01 21:00 CST 开盘，仍可参与。
- leanpad｜LeanPad｜@LeanPad_｜台子/Meme｜focus:false｜links.x=https://x.com/LeanPad_｜Solana发射台，绑定曲线规则用Lean 4定理形式化并经内核校验；官号仅5条推，于1月1日00:18刚公布CA并上线站点，处于极早期且仍可参与。

## 观察 / 拒绝

- watch (3): @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（72 粉、12-08 建号），已在 Elysium（Chain 99901）上线 swarm 控制台并可免签名试用、开源 npm 安装，属极早期仍可参与。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自宣 $LCI Pre-TGE 空投 Season 1 进行中（至 1 月中）、closed beta 开放申请、TGE 定于 2027 Q1，极早期且仍可参与。）, @DohmFinance（官号为Alkanes比特币早期储备协议，但$DOHM债券周已于10月1日关闭，目前无开放参与窗口，只能等主网。）
- reject (29): @programmer（创始人个人账号，Agency 属于 AI 消费应用，无代币或打新入口，不属加密打新。）, @getmoonstone（Pokémon 卡牌扫描 App 开放 beta，不属于加密项目，无代币和打新入口。）, @thegreatfujin（个人 KOL/CM 抽奖号，仅替他人 NFT 项目发 GTD，非项目官号。）, @stub60rn（个人 NFT 收藏/抽奖号，非项目官方账号，无自家发行。）, @iamsword_（个人 CM 号，替他人项目发 GTD 抽奖，非项目官方账号。）, @Stonedchiclets（Solana NFT 已正式开 mint 上线，非开盘前极早期项目。）, @pounddz（个人流量营销号，无项目官方账号，也无打新动作。）, @chaddu（实体高尔夫球场 Moontower Golf Club 的创始人账号，非加密打新。）, @L0STE_（Solana 开发者个人账号，非项目官方账号，无打新或开盘。）, @leftclickbuynft（成熟艺术家/NFT 品牌（2009 建号、2 万推文），Phase 12 为长期运营中的常规免费领取，非极早期新项目。）, @Treggs6（个人号（Seedplex 相关），谈 Launch to Seed 叙事与代币经济学，非项目官号且无 mint/参与入口。）, @amiasmg（QED 合伙人个人号，内容为fintech/AI 支付评论，无项目发行、mint 或参与入口。）, @StarknetBro（Starknet 社区 meme/搬运号，日更图片贴，无项目实体、无 mint 或代币参与通道。）, @QEDInvestors（传统 fintech VC 机构号，发布行业报告与监管评论，无任何项目发行或参与入口。）, @bestinslotxyz（BRC20/BRC2.0 主要维护者与 BISDEX 运营方，成熟且已上线发币，非极早期新收录。）, @StarkMoustache（$STACHE 已在 Starknet/Pumpfun 上线 82 天、175 持有者，属已发币 meme 与行情工具，非极早期。）, @Bakxys（LayerZero Labs CBO 个人号，推文谈自家 ATLAS 引擎，非项目官方发行号，无打新入口。）, @LayerZero_Labs（LayerZero官方机构号，$ZRO已发币上线多年，属老项目，非极早期打新。）, @Ducatstable（比特币L1信贷/稳定币协议主网已于12月16日上线，UNIT与DUCAT已运行，属已发币上线项目。）, @blakecduncan（个人账号，Alchemy工程师，仅发表技术观点，无项目打新信息。）, @MynerBtcMine（代币MBTC已在Solana/Raydium上线交易，且宣传固定供应、拉盘与上市承诺，属已发币项目。）, @LoopScale（Solana成熟订单簿借贷协议，运营多年、粉丝3.6万，属老项目而非极早期打新。）, @HalseyHuth（个人账号，Moonpay/Paybox团队成员，仅发表行业观点与招聘信息。）, @PayBox（AI代理钱包产品，已上线iOS/Android/桌面，粉丝4.5万，属成熟产品而非打新或极早期发射。）, @kleffew94（个人账号，x402合著者，仅发表AI代理与界面观点，无项目发行信息。）, @caleb_banister（LayerZero Labs 联合创始人个人号，非项目官方推特，无任何新项目预告或 mint 信息。）, @arilitan（Ari Litan 为前 LayerZero Labs COO 个人号，仅在评价他人项目，无自有项目官号或 mint 线索。）, @omniriskio（AI 加密风险数据/看板类基础设施号，非打新或发射台项目，无可参与早期 mint，且与 LayerZero 无实质关系。）, @EudemoniaCC（OKX 员工/KOL 个人号，内容为 OKX DEX、XLayer 推广与活动直播，非项目官方推特，也无自有项目 mint。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3777)：ufNext=2878, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
