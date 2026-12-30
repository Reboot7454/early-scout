# RESULT R3732

- 时间：2026-12-31 02:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.95 -> 108.948 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 628 -> 678 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=436, bytes=3049441)

## 新收录 (1 张)

- living0nchain｜Living Onchain｜@living0nchain｜打新｜focus:false｜links.x=https://x.com/living0nchain｜项目官网和Discord已开，官方账号首次发言确认开放社区；1000枚以太坊AI agent NFT，极早期仍可参与。

## 观察 / 拒绝

- watch (5): @InkBoundsNft（官方账号已创建，定位为1000枚Inkbound NFT，但0推文、0关注、未发布官方预告，列入观察名单。）, @BoomtownBarons（官方账号13关注、5条推文全为转推且无原创，没有自身mint、waitlist等预告，无法建卡，列入观察名单。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期发射台，官号活跃发布 Uniswap v4 发射与流动性锁定功能，仍处早期可参与。）, @HumanBehindArt（官号零推文，仅有官网与简介，无任何预告或可参与信息。）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期后量子 L1 官号，测试网与浏览器钱包已上线、可领测试币，仍处早期可参与。）
- reject (28): @gokiaeth（2014年老号个人degen/KOL，只转发推广他人项目@inkysoulsArt，不是项目官号。）, @yalamega（社区collab经理个人号，为他人项目分发白单抽奖；不是项目官方账号，也无自有项目。）, @atomictessellat（关键矿产/稀土替代材料科技公司官方账号，属实体材料与国防供应链，非加密打新项目。）, @johnhenderson（Airtree Ventures合伙人个人号，讨论AI产品与投资见闻，非项目官方账号。）, @Mzhr_XBT（交易行情KOL号，发BTC/TAO/黄金价格分析，不是项目官方账号。）, @saxenasaheb（Base生态个人账号，只输出行业观点与Builder评论（backing builders），不是项目官方账号，也没有募集动作。）, @ehsan_3（ZIGFinance生态增长员工个人号，$ZIG已发币上线，属老项目的生态成员，不是新发早期项目。）, @Treggs6（个人号，非项目官号，仅讨论 Launch to Seed 与代币观点，无自身可参与打新。）, @alloco_fi（ETFT 平台已正式上线并开放 mint，属已上线产品，非极早期可参与打新。）, @luciaprotocol（已发币 $LCI 并开启空投与 TGE 计划，属已上线项目，非极早期。）, @ocelot_fi（杠杆代币交易平台已上线多资产，属已运营产品，非极早期打新。）, @amiasmg（QED 投资人个人号，非项目官号，无打新信息。）, @deloraprotocol（跨链资金协议已上线并持续集成合作，属已运营基础设施，非极早期打新。）, @QEDInvestors（风投机构官号，发布行业报告与观点，非打新项目。）, @Bakxys（Simon Baksys 是 LayerZero CBO 的高管个人号，非新项目官号，且 ZRO/ATLAS 均已上线，不符合「官号+极早期仍可参与」两条门槛。）, @axxel_ai（Axxel 为已上线运营的 AI 量化交易终端（有推荐返佣链接，perp/paper trading 均 live），非极早期未开盘项目，也无 mint/预售线索。）, @LayerZero_Labs（LayerZero Labs 官方号，ZRO 早已发币上线并公告二级市场增持，属已发币老项目，明确不收。）, @blakecduncan（Alchemy 工程师个人号，内容是 AI agent/以太坊技术评论，既非项目官号也无任何早期发售或参与入口。）, @LoopScale（Loopscale 为已上线多时的链上信贷/收益协议，3.6 万粉且持续上架新金库，属老项目运营更新，非极早期可参与打新。）, @HalseyHuth（Moonpay/Paybox 成员个人号，内容是 x402、AI 工具见解与求职推荐，非项目官号，无早期发售线索。）, @PayBox（PayBox 为已上线成熟产品（4.5 万粉、iOS/Android/Web 均可下载，主打 AI Agent 钱包），非极早期仍可参与的打新项目。）, @newgodev（个人安全研究员账号，发布开源工具与吐槽，属个人号/KOL，非项目官号且无任何发售或参与入口。）, @kleffew94（kevin 为个人号（x402 合著者、前 Coinbase），内容为 agent 界面观点与玩梗，非项目官号，无早期发售线索。）, @caleb_banister（LayerZero Labs 联合创始人个人玩梗号，非项目官号，且其项目早已发币上线，属明确不收的老项目/个人号。）, @arilitan（个人账号（Ari Litan，前LayerZero COO），非项目官号，无代币/mint/预售任何公告）, @zksecurityXYZ（密码学安全审计公司官号（2023年成立），业务为审计与基准研究服务，非极早期打新标的）, @0xTugg（个人账号（自称在 build @pairdotfund），非项目官号；仅提及 GIWA/LitecoinVM 无开盘信息）, @syntral_（AI Agent 目录站官号，产品已上线且无代币/mint/预售计划，属基础设施类非打新标的）
- 404/失效 (3): @marygooneratne, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3733)：ufNext=678, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
