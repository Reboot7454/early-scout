# RESULT R3820

- 时间：2027-01-01 22:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 105.716 -> 105.664 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1911 -> 1961 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=393, bytes=3008304)

## 新收录 (3 张)

- inkchainrocks｜INK Rocks｜@InkChainRocks｜打新｜focus:false｜links.x=https://x.com/InkChainRocks｜Ink 链 100 枚 NFT 极早期官号，mint 现已开放（0.002 ETH），并为持有者分配 @Wizart_INK 免费 mint 的 WL 名额，仍可参与。
- ink-yarnies｜Yarnies｜@INK_Yarnies｜打新｜focus:false｜links.x=https://x.com/INK_Yarnies｜Ink 链 2,222 枚 NFT 极早期官号，已公布多社区 GTD/FCFS 免费 mint 名额并开放合作位，尚未 mint，仍可参与。
- nemesisdottrade｜Nemesis｜@Nemesisdottrade｜打新｜focus:false｜links.x=https://x.com/Nemesisdottrade｜无许可链上保证金/永续交易协议，官号持续更新，Sepolia 公开测试网在跑、审计进行中、主网未上线，仍处极早期可参与阶段。

## 观察 / 拒绝

- watch (1): @VarFND（Variational 基金会官号，但 0 条推文、无任何官方公告或 mint 信息，先列观察待官方发声。）
- reject (30): @139141853j（个人励志感悟号，非项目官号，无任何 mint/预售或其他可参与动作。）, @BlockRush_X（Solana 城市建造挖矿游戏已上线，$BLOCK 已挖出并回购销毁，属游戏+已发币上线不收。）, @Pickled_Eggie（NFT 收藏玩家/Meme 艺术家个人号，仅转发和收藏他人项目，非自身项目官号。）, @playCozyville（Robinhood Chain 上的 MMO 游戏，官号 0 条原创推文、无官方公告，属游戏类不收。）, @BowenWang18（River AI 联合创始人个人号，内容为 AI 模型与公司动态，非加密打新。）, @GeneralAnalysis（AI 安全评测研究机构/基础设施，发布模型基准报告，无加密代币或打新动作。）, @satstatsapp（$STATS 已上线流通并完成回购销毁，属工具/质押分析类且已发币上线，非极早期可参与。）, @Treggs6（个人KOL号，非项目官号，无自身打新/发射台可参与动作）, @ZKProofport（ZK隐私基础设施项目，非打新/发射台，属基础设施不收）, @DogiDrc20（2023年已发币老项目，DRC20社区代币，非极早期）, @flipwf（已上线多链发射台并已发$FLP代币，非极早期）, @luciaprotocol（已启动空投并公布TGE Q1 2027，属已发币/临近TGE项目，非极早期）, @amiasmg（QED投资人个人号，非项目官号）, @kaleidoswap（已上线主网产品并开源，属成熟基础设施，非极早期打新）, @QEDInvestors（VC机构号，非项目官号，无打新动作）, @LiquidiumFi（已上线借贷协议，成熟DeFi产品，非极早期）, @Bakxys（LayerZero高管个人号，非项目官号）, @TheAntAcademy（2022 年起的 NFT 教育/社群老项目，14.5 万推文、粉丝 1.5 万，无任何新 mint 或预售预告，属成熟老项目。）, @LayerZero_Labs（LayerZero Labs 官方主体，ZRO 早已发币、属成熟基础设施，推文仅披露金库增持 ZRO，非早期打新。）, @blakecduncan（Alchemy 开发者个人号，谈智能账户与以太坊升级，非项目官方号。）, @LoopScale（Loopscale 为 2021 年成立的 Solana 链上借贷协议，产品已上线运行、有大量 TVL 与市场，属老项目。）, @HalseyHuth（Moonpay/PayBox 团队成员个人号，内容为个人观点与产品推广，非项目官方号。）, @PayBox（PayBox 是已上线的 AI Agent 钱包产品（4.5 万粉、接入多家大模型、获 PayTech 奖），属成熟基础设施/消费产品，非早期发行。）, @kleffew94（个人号（x402 联合作者、前 Coinbase/Replit），内容是 agent 界面观点，非项目官方号。）, @caleb_banister（LayerZero Labs 联合创始人个人号，推文为玩梗式短评，非项目官方发行信息。）, @arilitan（前 LayerZero COO 个人号，转发为主、少量个人感慨，非项目官方号且无发行信息。）, @omniriskio（该账号发布 AI 加密风险分析内容，只做行情情绪播报，没有代币发行、mint 或任何可参与入口，属于内容型观察号。）, @blueshift（该账号主要是 Solana 开发培训和开源协议发布（Afterglow 最终性检查点），属于基础设施和技术项目，没有代币发行或 mint 参与入口。）, @mboilyETH（该账号是比特币生成艺术作者的个号，DMT-CENT 拍卖已在进行中，属于个人艺术家和老项目，没有新的极早期 mint 窗口。）, @Arietoshi（该账号是 Ordinals 艺术家、DigiGolds 项目的负责人（founder），Ordskul 1/1 已发售多时，属于个人号加老项目，没有新的极早期发售或参与窗口。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3821)：ufNext=1961, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
