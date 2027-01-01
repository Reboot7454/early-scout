# RESULT R3815

- 时间：2027-01-01 20:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 106.41 -> 106.365 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1661 -> 1711 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=33 nonNft=30 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=392, bytes=3005228)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (5): @DannyHongBlog（创始人个人号披露生成艺术项目 HumanBehindArt 申请表开放数小时后暂停、收3000+申请，极早期但仍无官号公告与mint信息，列观察。）, @CryptoSammy（个人degen KOL号，转述Tuck「free mint coming soon」并有资格筛选，但非项目官号、无其官网与钟点，按规则列观察。）, @VarFND（Variational Foundation新官号0条推文、粉丝791，仅简介自称生态管托，无任何公告或钟点，先列观察等首条预告。）, @Treggs6（疑为个人号（@Seedplex_io「Launch to Seed」相关人士），本轮仅讨论发射机制与 @Gableguardians，未见该项目的官方推特与可参与入口，改跟 @Seedplex_io 官号再判。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号，PRE-TGE 空投 Season 1 与闭门 Beta 均开放参与，TGE 排期 2027 Q1，属极早期可参与打新。）
- reject (28): @web3righteouss（非洲Web3营销顾问个人号，仅承接推广服务，无自有项目官号公告或mint线索。）, @stinkray404（ERC-404混合藏品已在Manta Exchange上线开售（500枚live、80买家），且近期推文为玩票性质Manta Pass，属已发币上线项目，不收录。）, @PlatipusHQ（iGaming老虎机/赌场游戏工作室，2015年老号，只推游戏demo与ICE展会，非加密打新项目。）, @TheOnlyQuam（个人创意/生活向KOL号（15万推文、8279粉），无任何项目官号或mint预告。）, @degenpackfi（Solana开包游戏，$DP已于12-30~01-01完成TGE并进入配额确认，属已发币上线的游戏类，不收录。）, @BowenWang18（River AI联合创始人个人号，内容为开源大模型训练与团队进展，属AI公司高管号，非加密打新。）, @GeneralAnalysis（AI网络安全评测机构（DeepCVE/ExploitBench榜单），与加密打新无关。）, @pawansatoshi（个人号，仅 1 条 2022 年旧推文在 Shardeum 测试网领水，无项目官方身份与任何新发售/参与线索。）, @DogiDrc20（DOGI 自 2023 年起已在 Dogecoin 上线的 DRC20 老项目（11,000+ 持有者），属已发币上线且非极早期。）, @kaleidoswap（RGB/Bitcoin 钱包与兑换基础设施，扩展 1.0 已上主网并开源，属已上线产品，本轮无代币发售或空投参与线索。）, @otherworld_xx（2016 年起运营的成熟数字艺术/NFT 品牌（45k 关注），本轮仅个人感慨与土地收藏意向，无新 mint 官宣与参与入口。）, @LiquidiumFi（已在运行的多链 BTC 借贷协议（2026 年借贷 $5.83M、3,013 笔），属已上线成熟 DeFi，无新发售/空投参与线索。）, @DEFADE_（代币扫描工具已上线 10 条链并持续加功能，属已上线基础设施，本轮未官宣代币/空投或任何可参与发售。）, @TheAntAcademy（2022 年成立的 NFT 教育/社区号（15k 关注），推文为社群与个人动态，无极早期官方发售与参与入口。）, @RunhanH（个人学术号（哈佛 PhD，机器人学习/RAX 开源项目），非加密项目官方号，无代币发售线索。）, @cz19920815（空壳号：0 推文、无简介、3 关注/7 粉，仅被他人回复抓取，无任何项目信号。）, @SYMAazl（清华博士生个人号，仅有转推无原创，无项目、无官网、无参与入口。）, @rexyuro33270（2 关注/55 粉、无简介无官网、仅 1 条转推，无任何项目与预告。）, @YokaiCapital（Solana Classic 主网与 $SOLC 已上线运行并长期宣传，属已发币上线项目，不符合极早期门槛。）, @DennisFurrer（个人开发者号，所指 Arena 为 Elysium 上 PvP perps，方向属硬排除，且非官号、无测试网/部署公告。）, @xing8047（个人观点号，以 TapeOut/晶体管叙事发表个人看法，非项目官方账号，无独立发行。）, @sir_replicator（$SIR 代币已在 Solana 上线交易两天（bio 直挂 pump 合约），推文为无预告散文体，属已发币上线项目。）, @Arisetushar（内容创作者/KOL 号，为 TapeOut、TapeLiquid 等做生态宣传，非项目官方账号，无自身发行。）, @Trinkle23897（OpenAI 研究者个人号，内容为 RL/机器人学术讨论，与加密打新无关。）, @corpdevv（个人号，内容为推广已上线的 SIR 生态代币与打赏数据，属已发币上线项目的推广，非新项目官号。）, @EMPEROR158519（该账号是个人内容号，此前专门发布 TapeOut 生态的宣传视频和二创内容，并非项目官号，没有独立项目、官网或开盘预告。）, @0x_in4nn（该账号是 BEM/TapeOut 社区个人 KOL 号，绝大部分推文为转推，没有自有项目、官网或可参与的发行预告。）, @HausHoppe（该账号是比特币 Ordinals 艺术家个人号，@OrdpoolSpace、#CAT21 属于既有工具和作品，近期没有新的可参与发行或 mint 预告。）
- 404/失效 (4): @https, @linuz_00, @izzyvanz, @LuxaEcosystemBo
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3816)：ufNext=1711, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
