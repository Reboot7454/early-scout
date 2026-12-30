# RESULT R3725

- 时间：2026-12-30 22:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.067 -> 109.045 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 278 -> 328 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3064438)

## 新收录 (1 张)

- redsealbtc｜RedSeal｜@RedSealBTC｜打新｜focus:false｜links.x=https://x.com/RedSealBTC｜比特币 RGB 首个密封红包协议官号，4,999 枚 Horse NFT 免费 mint、白名单已开放仍可参与，极早期。

## 观察 / 拒绝

- watch (3): @HumanBehindArt（官号零推文，仅创始人个人号提及，无官号预告或可参与动作。）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期后量子 L1 公号（tw=14/fwing=5），官网+测试网上线、水龙头可领、可跑节点，仍可参与。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上极早期募资发射台官号，public beta 进行中并预告主网临近，仍可参与。）
- reject (30): @lexifinadotcom（AI 法律形式化工作流公司官号，非加密打新项目，无代币或 mint 预告。）, @max_iiiiiiii（个人 NFT/测试玩家账号，非项目官号，仅个人提及 RedSeal 免费 mint。）, @KITdotPRO（$KIT 已在 Base 经 Clanker 发币上线并涨约 500%，非极早期，且属 AI 代理基础设施。）, @asanso（以太坊密码学研究者的个人号，讨论密码分析与抗量子，非项目官号。）, @HODLonAnubis（2024 年即存在的 Anubis Chain 老 meme 币 $HODL，仅做官网与 PFP 更新，非新盘。）, @bando100x（fomo.family 个人交易 KOL，晒仓位与吐槽，非项目官号。）, @Onepeterrr（个人交易 KOL 及其 Telegram 频道推广号，内容为晒收益，非项目官号。）, @EnjoyOmakase（个人交易员账号（仅 3 条推文），只谈 fomo 平台返佣，非项目官号。）, @CryptoHood55（个人交易 KOL 反复刷 Solana 合约地址，非项目官号，无新盘预告。）, @Treggs6（个人KOL号，讨论Launch to Seed与代币设计，非项目官号且无自身打新动作。）, @alloco_fi（ETFT平台已在BNB Chain正式上线并开放mint，属已上线产品而非极早期打新。）, @caissonone（X Layer发射台已上线运行（65个代币已发），属已上线基础设施而非极早期。）, @OnChainGm（已上线多链水龙头/桥接工具，属成熟基础设施，非极早期打新。）, @luciaprotocol（已发币$LCI并开启Season 1空投，TGE定于2027 Q1，属已发币项目。）, @ocelot_fi（杠杆代币平台已上线多市场，属成熟产品，非极早期打新。）, @newgodev（个人安全研究员号，发布开源工具，非项目官号。）, @mintmeproject（2018年成立的交易所/发币平台，属老项目，非极早期。）, @deloraprotocol（跨链桥接API已上线多链并接入多个合作方，属成熟基础设施，非极早期。）, @zksecurityXYZ（零知识安全审计公司，属基础设施服务商，无代币或打新活动。）, @0xTugg（个人号，内容为日常与硬件玩具，非项目官号。）, @OpportunityDeFi（链上期权协议已上线运行（2023 起），非极早期打新。）, @axxel_ai（AI 量化交易终端已上线（永续、模拟盘），属成熟工具非打新。）, @syntral_（AI Agent 目录工具已上线，无代币或铸造/白名单信号，属工具类。）, @ZeroScanNet（LayerZero Zero 链社区浏览器，非官方也非代币发行，属基础设施。）, @0xOBSlDlAN（个人 KOL 号，只做行情资讯搬运，无项目官号发布。）, @noir_wallet（隐私钱包产品已长期运行（动态费率自 7 月上线），非极早期打新。）, @DannyHongBlog（这是创始人个人博客号，不是项目官号，仅自述NFT艺术创作，没有任何mint、预售或白名单预告。）, @bitcoin2themars（这是1.8万粉中文行情KOL的个人号，只发情绪和行情闲聊，不是项目官号，也没有打新预告。）, @BruceBlue（这是个人KOL号，只谈AI、游戏和生活；简介里仅关联@TapeOutCF社区，自己并没发布任何项目发售预告。）, @mfanyu17（这是中文二级市场行情KOL的个人号，只点评已上线币种（ZEC/NIGHT/TAO）和个人经历，不是项目方。）
- 404/失效 (2): @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3726)：ufNext=328, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
