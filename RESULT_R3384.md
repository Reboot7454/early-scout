# RESULT R3384

- 时间：2026-12-23 15:42 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.083 -> 116.081 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1930 -> 1980 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=83 nonNft=81 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2885438)

## 新收录 (2 张)

- sais20-pro｜sais-20｜@sais20_pro｜打新｜focus:false｜links.x=https://x.com/sais20_pro｜项目官号，Solana 上 AI 内挖铭文 sais-20，总量 2100 万、1000/次，官号仅 9 推且 mint 仍开放，极早期可参与。
- clubclownfish｜Club Clownfish｜@clubclownfish｜台子/Meme｜focus:false｜links.x=https://x.com/clubclownfish｜新建项目官号（tw=5、fwing=0）已发「Clownfish empire」开篇预告，定位明确且极早期仍可参与，按极早期官号预告收录。

## 观察 / 拒绝

- watch (5): @vberg12345（无简介无任何推文，无法确认是否项目官号，暂列观察。）, @0xruning_wiz（账号无任何推文，简介仅「I love the INK」，无项目发布信号，列观察。）, @ShareholderRH（主题为 Trump Accounts 慈善宣导的社区页（creator fees 捐赠），未见 mint/预售参与入口且代币已由 Pons 产生，列观察。）, @ZKGraph（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期(tw=9)的 Starknet/Solana 抗量子代币发射台，已上线仍可参与发币，按发射台收录。）, @Blockpaws88（极早期像素爪 NFT 项目官号，但暂无任何推文/官网/预告，无法核实能否参与，先列观察。）
- reject (27): @aaron_jiang（个人「免费 mint 猎人」KOL，发的是教程与收益战绩，不是项目官号。）, @0xRay518（个人交易者/KOL 号，仅发纯链接与行情观点，无项目官号特征。）, @MetaBaz7（生态建设者/教育号，内容是参与挖矿与行业观点，非项目官方推特。）, @rootnepp（NFT 抽奖/GTD 名额转发 Hunter 号，属第三方活动渠道，非项目官号。）, @leo1yu（个人内容创作者/KOL，推文为成长感悟与视频幕后，与打新项目无关。）, @amiasmg（QED Investors 合伙人的个人账号，并非项目官号，因此不收录。）, @Uni_Hexa（BTC 原生资产流动性市场，已经上线多版本产品，属于成熟基础设施，并非极早期打新项目，因此不收录。）, @repponet（代币已经在 Base 上线并有回购销毁，属于成熟 AI 基础设施项目，并非极早期打新。）, @aynigold（黄金 RWA/挖矿产品已经在 app 上线运营，并非极早期打新项目。）, @QEDInvestors（风投机构官方号，只发布行业观点，并非打新项目。）, @mamo（Base 上的 AI 股票组合产品已经上线运营，并非极早期打新项目。）, @Tokenized99（Pi 社区 KOL/推广个人号，并非项目官方账号。）, @Bakxys（LayerZero 高管个人号，并非独立打新项目或新资产首发。）, @Testnetly（测试网任务聚合平台，已运营多年，非极早期打新项目）, @LayerZero_Labs（LayerZero Labs 官方机构号，已发币 ZRO，非极早期）, @ethy_agent（AI 交易终端产品，已上线运营，非打新/发射台）, @blakecduncan（个人号，Alchemy 工程师，非项目官号）, @HI_0001_（已发币 CA 且为内容/研究类账号，非极早期打新）, @0xhyperbet（博彩/老虎机平台，非打新项目）, @Peplord（PulseChain/HEX 生态 KOL 内容号，非项目官号）, @xmaquina（机器人资产 RWA 平台，已上线发行，非极早期打新）, @CrusherHODL（PulseChain 生态个人分析号，非项目官号）, @LoopScale（Solana 借贷协议，已上线运营，非极早期打新）, @KrwqCash（韩国元稳定币基础设施项目，已在GIWA测试网上线并持续运营，非极早期可参与打新。）, @QRLedger（2017年成立的老牌抗量子公链，代币早已上线，非极早期打新。）, @HalseyHuth（个人账号（Moonpay/Paybox成员），非项目官方号，无打新预告。）, @hydra_ai_base（Hydra已在Base发币（$HYDRA合约已上线并交易），并有成熟产品，非极早期未发币项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3385)：ufNext=1980, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
