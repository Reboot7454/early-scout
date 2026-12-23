# RESULT R3413

- 时间：2026-12-24 06:27 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.599 -> 115.593 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 263 -> 313 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=84 nonNft=81 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=387, bytes=2928532)

## 新收录 (1 张)

- soundpadsolana｜Soundpad｜@soundpadsolana｜台子/Meme｜focus:false｜links.x=https://x.com/soundpadsolana｜官号首次发推就宣布该项目已上线：首个把代币与歌曲配对的发射台，空投积分活动可参与，极早期。

## 观察 / 拒绝

- watch (3): @qsealnft（账号极新（创建于今日），但项目产品已上线，且简介中已发布 pump 合约地址，属于已发币上线，没有参与入口，先放入观察。）, @starkfiapp（这里是一个极早期的 Starknet 开源 DeFi 终端，0.9.0 已发布，但没有代币和参与激励，因此先列入观察。）, @cournotprotocol（该项目由 YZi Labs 背书且尚未发币，目前还在生态扩张阶段；但暂时没有 mint、白名单或空投入口，因此先列入观察。）
- reject (30): @alysonisaacs（健康AI创业者个人号，非加密项目官号，无任何代币/mint/预售预告。）, @ValloAmerica（个人开发者号推广自研 NFT 市场分析工具公测，非代币/发射台项目官号，无 mint 或预售。）, @cryptonft00（土耳其 NFT 玩家个人号，只点评别人的收藏，非项目官方账号。）, @AbyssOfGains（链上像素 MMO 游戏且 $AOG 已在 pump.fun 发币上线，按规则游戏+已发币不收。）, @spacejellycoin（官号已明确 $JELLY has launched（DEX 已付费并加 boost），属已发币上线 meme，不收录。）, @flowstated（AI 产品设计师个人号，展示 @bot 交互设计，与加密打新无关。）, @Madcrypto28（NFT 艺术家个人号（2020 年老号），近期仅日常与纪念推文，无新项目或 mint 预告。）, @MetaSamii（个人博主靠 RollerCoin 推荐链接变现，所推为老游戏非新打新项目。）, @ApuSabiha（Web3 创作者接商单推广（多条 #ad），无自有项目或极早期打新额度。）, @Rich_Salt（个人 meme 交易号，只发合约地址喊单与短链，非项目官号。）, @obscuravpn（成熟VPN产品，非加密打新项目，无代币/发行线索）, @3f_xyz（RWA杠杆借贷已上线Base并开放白名单，属已上线DeFi协议非极早期打新）, @Auto_Router（AI模型路由工具，非加密发行项目，无代币线索）, @Testnetly（测试网聚合资讯/任务平台，属媒体工具号非项目方发行）, @DongBnb（个人Meme交易员/KOL号，非项目官方号）, @nadoHQ（Kraken团队背景的现货/永续交易所已上线运营，非极早期）, @retoswap（Monero P2P DEX已长期运营，非极早期项目）, @SteakhouseFi（机构级金库/咨询协议，已成熟运营，非极早期打新）, @tydroHQ（Aave驱动的借贷市场已上线且TVL超10亿，非极早期）, @mailcow_email（开源邮件服务器项目，与加密打新无关）, @revertfinance（2021 年创建、1.7 万粉丝的成熟 LP 分析/借贷平台，已长期运行，非极早期。）, @heypcbai（AI PCB 硬件设计平台，属于非加密项目，没有代币和参与机制。）, @OndoPerps（Ondo 官方衍生品产品，已正常开展交易并上新合约，属于已上线成熟项目。）, @ProprXYZ（Propr 已是运营中的 perp 自营交易台，付费挑战与结算记录持续运行；新增 Polymarket 模块属于成熟项目的功能更新。）, @antseed（AI 算力/模型市场已上线运行，并有 ANTS 奖励与 AIP-7 质押治理提案，属成熟运营项目。）, @meatmetac（$META 指的是 Meta 股票与 Muse/Jolly 生态的资讯解读号，并非加密项目官方账号。）, @clanker_world（2024 年起运营，累计发射超过 150 万代币的成熟发射台，非极早期。）, @RadarGEMHQ（该账号只是新项目和空投的资讯目录聚合站，不是发射台，也没有代币首发或 mint 可参与。）, @xbyt_org（该账号的代币已发币上线并流转，还有质押与季赛奖励，属已上线项目，不是极早期首发。）, @SOCKETProtocol（该账号是 2021 年老牌跨链路由基础设施，产品成熟且已有大量集成，非极早期打新对象。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3414)：ufNext=313, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
