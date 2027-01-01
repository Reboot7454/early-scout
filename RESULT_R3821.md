# RESULT R3821

- 时间：2027-01-01 23:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 105.505 -> 105.486 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1961 -> 2011 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=23 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=394, bytes=3010121)

## 新收录 (3 张)

- thecryptown｜Cryptown｜@thecryptown｜打新｜focus:false｜links.x=https://x.com/thecryptown｜官方号仅 3 条推文且新建（12-30），白名单已开放、GTD 抽奖进行中，极早期仍可参与。
- bonqapes｜Bonobo Apes Society｜@BONQAPES｜打新｜focus:false｜links.x=https://x.com/BONQAPES｜官方号仅 8 推、fwing 0，正在用解谜题发放 FREEMINT 资格（Phase 01 进行中），极早期仍可参与。
- liqwhale｜liqwhale ($LWL)｜@liqwhale｜打新｜focus:false｜links.x=https://x.com/liqwhale｜官号宣布 25,000 份免费 NFT 抽签铸造仍可领取、每份 100 万 $LWL，且 Dapp 即将上线，仍处极早期可参与。

## 观察 / 拒绝

- watch (2): @VarFND（Variational 官方基金会新号（2027-01-01 建）但 0 推文、无官网与任何参与入口，暂列观察待下一轮重判。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号 Pre-TGE 空投 Season 1 与 closed beta 均仍可参与，TGE 定于 2027 Q1，属极早期可参与项目。）
- reject (24): @jshinny12（个人号（Pantera 投资人）仅发行业与 AI 评论，无自有打新项目或参与入口。）, @Pickled_Eggie（个人 NFT 收藏者与 Meme 艺术家账，只晒他人收藏，无自有项目或 mint。）, @playCozyville（游戏类项目且官号 0 条原创（仅 2 条转推）、无官网与任何 mint/参与入口，按游戏类不收。）, @playoxhold（链游且已发 $OXHOLD（28M 代币已在池/箱中），属已发币上线，不收。）, @BowenWang18（River AI 联创的个人号，内容为 AI 模型与训练进展，非代币打新或可参与发射。）, @GeneralAnalysis（AI 代码安全评测研究机构，仅发布基准榜单与报告，无代币发行或打新参与入口。）, @satstatsapp（$STATS 已在 Solana 上线并行买入销毁与质押、$RUSH 挖矿已运行，属已发币上线老项目。）, @leftclickbuynft（知名 NFT 艺术家老号，第12期免费领取为存量艺术项目常规动作，非极早期新盘。）, @Treggs6（个人号/KOL，仅评论推广 Launch to Seed 所投项目，非项目官号也无自营打新。）, @ZKProofport（GIWA 上 ZK 隐私基础设施，仅有技术原型与审计动态，无代币、无打新入口，属基础设施不收。）, @DogiDrc20（DOGI 为 2023 年公平铸造上线的老币，新 marketplace 仅模糊预告，非极早期。）, @kaleidoswap（主网扩展 1.0 与 SDK 已上线运行，2027 路线图为远期规划，无新代币或打新动作。）, @LiquidiumFi（已上线运营的 BTC 跨链借贷协议，2026 年借款额 583 万美元，属成熟项目非极早期。）, @TheAntAcademy（2022 年起运营的 NFT 教育/社群老号，145k 推文，无新打新或铸造计划。）, @blueshift（Solana 开发者培训平台，Afterglow 属已开源并上线集群的技术发布，无代币或打新动作。）, @scout_sensei（这是产品榜单/目录站，官号官网无任何推文，也没有 mint 或预售预告，不属于加密打新项目，因此不收录。）, @S3WS3R（这是个人生活账号，仅发布 Minecraft、新年等日常闲聊，没有项目、mint 或预售信息。）, @EMPEROR158519（这是 TapeOut 生态中的个人/社区 KOL，非项目官号，且所述 TapeTape、Fusebox 已上线，无新 mint 或预售可参与。）, @BennyD3lMundo（这是个人账号，内容为既有 NFT/艺术项目（CLIMETA、The D3lMundos）的回顾闲聊，没有新 mint 或早期参与入口。）, @brainbloxsol（这是 Solana 游戏项目且代币已发币上线（CA 在简介），发射台仅内部测试阶段，按规则游戏与已上线项目不收。）, @xing8047（这是个人账号，推文仅为短链接，没有官方项目预告或 mint 信息。）, @0x_in4nn（这是个人账号，用于推广 @TapeOutWorld/$BEM，非项目官号，没有早期 mint 或预售可参与。）, @cryptolution101（这是新闻/数据媒体 KOL 号，只播报行情与链上数据，并非项目方，也没有 mint 机会。）, @HausHoppe（这是比特币数字艺术家的个人账号，OrdpoolSpace 和 #CAT21 等既有项目已存在，没有新 mint 或预售预告。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3822)：ufNext=2011, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
