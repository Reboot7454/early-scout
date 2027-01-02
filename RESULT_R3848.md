# RESULT R3848

- 时间：2027-01-02 12:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 103.876 -> 103.86 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 194 -> 244 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=376, bytes=2991650)

## 新收录 (1 张)

- inkypump｜Inky Pump｜@inkypump｜台子/Meme｜focus:false｜links.x=https://x.com/inkypump｜Ink Network 上极早期一键发币发射台官方账号（0 粉、1 条推文、有独立官网），产品尚未开盘，仍属可参与阶段

## 观察 / 拒绝

- watch (3): @sonsofsatoshi0（项目官方账号，属于 BTC Ordinals 小体量早期项目，但近期无 mint、白名单或参与方式公告，先列为观察）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方账号处于 Pre-TGE 极早期，Season 1 空投与 closed beta 均开放，TGE 定于 Q1 2027，仍可参与）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上刚上线 4 天的极早期一键发币台；官号仍处冷启动，创作者和交易者仍可参与。）
- reject (30): @oslopraiz（个人NFT收藏者/连接者账号，时间线只有日常闲聊与转推，非任何项目官号，也无自有发行或参与窗口。）, @Twinspalace（第三方alpha搬运/撸白名单的KOL号，内容全是别人的项目（whalesonink、Wizart_INK、Wooblz），非项目官方推特。）, @ATLASDegens（Ink链NFT已在2026-10完成铸造并sold out，现处reveal之后，非极早期、已不可参与。）, @KazzYuzaNFT（个人交易员/KOL号（@Lurk_Labs创始人），内容为对他项目的alpha点评，非自身项目官号。）, @RebelAnts（Robinhood链3,333件Sherwood Rebels已6秒mint out，NFT已上线转入游戏/3D生态，非极早期可参与。）, @XEvrenAksel（个人科技/生活评论号，内容为欧洲与AI吐槽，与加密打新无关。）, @KanghailinA（个人AI电商日记号（抖店/小红书卖货记录），与加密项目无关。）, @0xOuyk（个人中文degen日常号，内容为收付/红包/闲聊，无自有项目或官号属性。）, @RemyBlaireNews（NYSE电视新闻主播个人号，属媒体人，非加密项目官方。）, @jzl86（Google DeepMind研究员个人号，讨论生成式社会模拟论文，与打新无关。）, @Treggs6（个人账号（@Seedplex_io 相关个人号），非项目官方账号，也没有可参与的打新入口）, @DogiDrc20（DOGI 是 2023 年首个 DRC20，已公平铸造上线，属老项目，目前仅预告新 marketplace）, @colony_fund（$COLONY 已上线交易 16 天，属于已发币项目，不再是极早期、仍可参与的状态）, @amiasmg（QED Investors 合伙人是投资人个人账号，非项目官方账号，无打新机会）, @BOCCHI_GDL（日本偶像团体官方账号，内容全是演出票务与周边，与加密打新完全无关）, @QEDInvestors（老牌 fintech 投资机构账号，发布行业研报与播客，并非打新项目）, @nadoHQ（Nado 已是成熟上线交易所（3.3 万粉、2026 年 1200 亿成交、13 万钱包），非极早期，也没有打新入口）, @Bakxys（LayerZero CBO 个人账号，ATLAS 与 ZRO 都已上线，不是极早期、仍可参与的官号发射。）, @SuperSwapINK（Ink 上已上线的代币化股票交易平台；推文多为宏观快讯搬运，无打新或早期参与点。）, @LayerZero_Labs（LayerZero 官方机构号，但 ZRO 已长期全网流通，属已发币上线项目，不收。）, @Veda_Labs（已上线的链上金库基础设施，已与 MetaMask、Kraken 大规模合作，非极早期打新。）, @blakecduncan（Alchemy 工程师个人账号，发基础设施与 AI 观点，非项目官方推特。）, @tydrohq（Ink 上已上线的借贷协议，已接入 Kraken Pro，市场规模超过 $1B，并非极早期打新。）, @LoopScale（Solana 上已上线的订单簿式信贷市场，已发币且产品成熟，非极早期。）, @blockscout（开源 EVM 区块浏览器基础设施，属老牌项目，按规则基础设施类不收。）, @HalseyHuth（PayBox 与 MoonPay 团队成员的账号，PayBox 产品已大规模上线，非项目官号。）, @Quotrons404（ERC-404 系列已上线，并在 OpenSea 二级市场有成交，因此不属于极早期项目，也没有新的 mint 机会。）, @PayBox（AI Agent 钱包产品已上线，拥有 57.5 万用户，属于成熟基础设施，并非极早期打新。）, @kleffew94（这是个人账号（x402 合著者、前 Coinbase/Replit），并非项目官方账号，也没有 mint 或预售信息。）, @caleb_banister（LayerZero 联合创始人的个人账号，既非项目官方账号，也无新发射或打新机会。）
- 404/失效 (3): @https, @marygooneratne, @ethena_labs
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3849)：ufNext=244, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
