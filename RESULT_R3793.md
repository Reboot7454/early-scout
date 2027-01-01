# RESULT R3793

- 时间：2027-01-01 09:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 107.927 -> 107.925 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 561 -> 611 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=31 nonNft=30 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2999966)

## 新收录 (1 张)

- fantoumi｜Shibu World (DogeOS)｜@Fantoumi｜DogeEVM｜focus:false｜links.x=https://x.com/Fantoumi｜Fantoumi 的官号明确正在 DogeOS 上构建 Shibu World dapp，官网支持下单与免费游戏，属于 DogeEVM 生态的极早期、仍可参与项目。

## 观察 / 拒绝

- watch (1): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号，AI 营销基础设施处于 closed beta、Pre-TGE 空投 Season1 进行中、TGE 定 2027 Q1，极早期且仍可参与。）
- reject (32): @xiaosu998（个人KOL信息分享号，非项目官方推特，仅转发免费mint机会，无自有可参与项目。）, @BearGrizzzy（个人NFT玩家号，大量刷推广/返佣短链与第三方引用链接，并非项目官号。）, @GeneralWeigs（个人NFT收藏/KOL账号，仅推特第三方项目mint进度与个人收藏，非项目官号。）, @Digtownxyz（虽为极早期项目官号，但属浏览器游戏且代币已发币上线（已给出CA并重发），按规则游戏与已发币项目不收。）, @ashleywolf（开源社区个人号（GitHub/FOSDEM等内容），与加密打新无关。）, @collectible（个人交易/KOL号，讨论Pumpfun callout返佣和meme交易，非项目官号。）, @Phil_Holland（个人号，内容为SpaceX工作与iOS离线维修App测试，非加密项目官号。）, @coleJJ3（韩国AI创作者个人号，分享AI视频制作与Newtake创作项目，非加密项目官号。）, @alexandrafted（个人KOL号（OKX/Kick合作方），内容为个人生活与心态，无项目官号信息。）, @dougen_btc（Ordinals收藏者与OrdsBot创始人个人号，内容为收藏、互关与推广，非在募项目官号。）, @Treggs6（个人号（Seedplex/Launch to Seed 相关人士），非项目官方账号，仅评论他人项目，无自有发行预告。）, @sonsofsatoshi0（Ordinals 老项目（2025 年起已持续宣传、官网已有 marketplace），半年未更新，非极早期仍可参与阶段。）, @Android_user00（个人开发者号，仅发布自己在 TapeOut/X Layer 上重写的 Pinout 工具，非项目官方账号且无发行。）, @StarknetBro（Starknet 主题社区/水号，内容为表情包与「Important/Good night」式打卡，无项目与发行信息。）, @GrinSightWallet（老币 Grin 的社区钱包工具，属基础设施/工具类，非新发行项目。）, @hashdex（老牌加密资管（2018 年起，ETF/指数产品），已成熟机构号，非极早期打新。）, @MrKqyre（个人 Web3 创作者（TG 引流 Earn_Central），自建 TAPTREE 社区工具，非项目官方账号且无发行。）, @StarkMoustache（$STACHE 早已发币上线（CA 已公布、82 天、175 持有者、Pumpfun 交易中），非极早期未开盘。）, @mdtoukib34567（个人内容创作者号，主要写 TapeOut/TapeCode 教程与推广，非项目官方账号且无自有发行。）, @DennisFurrer（所构建的 Atlas Arena 是 PvP 永续合约项目，按照规则，Elysium 生态中的 perp 类项目需硬性排除。）, @StarknetDegenz（该账号的 $DEGENZ 是已在 Starknet 上线交易的社区币，属于已发币项目，并非极早期打新。）, @HausHoppe（Bitcoin Ordinals 艺术家，也是 OrdpoolSpace、CAT21 的开发者；该项目属于已经运行的工具或协议，近期没有可参与的新预告。）, @chetouq13（这是中文个人 KOL 账号，只推广自建的 TapeFollow 互关工具，不是项目官方账号发布的极早期打新。）, @ggglgggl123（这是个人账号，只讨论 TapeTape、TapeOut 社区，以及与上架服务号有关的话题，不是项目官方账号发布的新项目预告。）, @CryptoLoser9（这是个人中文 KOL 频道，在测试 TapeTape 语音会议，没有官方项目发布的打新预告。）, @thatgirl_rierie（内容为娱乐八卦和追星，与加密打新完全无关。）, @misaENFP（这是 OKX 员工或 KOL 的个人账号，主要做交易所活动直播和抽奖，不是项目官方账号发布的打新。）, @0nlySud（内容主要是成人向和博彩性的引流广告，与加密打新无关。）, @Cxntury7（个人KOL投资视角账号（小号，带fomo推荐链接），只是点评Elysium/Montra/KNTQ行情，非项目官方推特，也无任何可参与的mint或预售。）, @OhadBarta（StarkWare员工个人号，讨论Starknet L1安全设计（仍pre-testnet），属个人技术发言，非新项目官号且无可参与打新动作。）, @EMPEROR158519（TapeOut社区内容创作者/布道号，宣传TapeTape、Fusebox与视频剪辑，非新项目官号，也无新开盘可参与。）, @xing8047（个人信仰型粉丝号，几乎全是转推（17/20），原创只说跨年夜与B神，无任何项目或参与动作。）
- 404/失效 (1): @Santa999
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3794)：ufNext=611, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
