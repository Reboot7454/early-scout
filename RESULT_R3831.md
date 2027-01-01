# RESULT R3831

- 时间：2027-01-02 04:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 104.887 -> 104.87 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2461 -> 2511 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=30 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=381, bytes=2996560)

## 新收录 (5 张)

- dnworks｜Ronin Ichizoku｜@DNworks_｜打新｜focus:false｜links.x=https://x.com/DNworks_｜Ronin Ichizoku 官号处于 WL 与 GTD 发放期，WL 检查器已上线，mint 未开仍可参与。
- raotosh1｜LowBros｜@raotosh1｜打新｜focus:false｜links.x=https://x.com/raotosh1｜创始人亲号正在为 LowBros NFT 手工发放 WL，mint 未开、仍可参与，符合极早期官方预告。
- corpdevv｜SIR (CorpDev)｜@corpdevv｜台子/Meme｜focus:false｜links.x=https://x.com/corpdevv｜官号在推 SIR——Solana 上 AI 智能体代币集群发射玩法，首日即有多枚 100k–500k 跑出，仍可参与。
- inksocietynft｜INK SOCIETY｜@InkSocietyNFT｜打新｜focus:false｜links.x=https://x.com/InkSocietyNFT｜官号仅一条原创即宣布 2,999 枚 INK 链 NFT 即将发行并开放 WL 申请，仍可参与。
- mingo-trade｜Mingo｜@Mingo_trade｜台子/Meme｜focus:false｜links.x=https://x.com/Mingo_trade｜X Layer 新发射台官方号，2026-12-30 建号，仍可参与一键发币和捆绑买盘，属于极早期 launchpad。

## 观察 / 拒绝

- watch (3): @CallOfTheStarsX（NakedArmy 衍生 NFT 项目，近期仅办艺术赛与抽奖，未见 mint 或白名单预告。）, @yvngxruddy2_0（Tesser 创始人个人号，时间线仅为行业评论，未见上线、白名单或预售预告。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自述上线仅 4 天的 X Layer 发射台，零平台费、创作者拿 85% 税，仍可发币参与。）
- reject (26): @charlesxjyang（个人号，发 AI 与公共政策长文，无任何加密打新动作，非项目官号。）, @MrRayInk（$MRAY 已在 MANTA 上线并公布合约，属已发币，超出现阶段打新范围。）, @ClawrenceOnInk（$CLAWRENCE 已发币开盘并持续回购销毁，属已上线 meme，不建卡。）, @WeirdW3Nerd（个人 KOL/设计师号，只发其他 NFT（Nasty Sphynx、Goblingang）的抽奖，非项目官号。）, @satheghishere（视频内容创作者/KOL，只写 TonMarket、Slime Genesis 等第三方测评，非项目官号。）, @MiaXonX（交易员/KOL 个人号，只晒收益与喊单（含 Elysium 上 Pumpfun），非项目官号。）, @leftclickbuynft（成熟NFT艺术家/项目方，已长期运营并多次发币，非极早期可参与打新。）, @Treggs6（个人号，内容为观点与Launch to Seed讨论，非项目官号。）, @ZKProofport（ZK隐私基础设施项目，非打新/发射台，且已运行多时。）, @DogiDrc20（2023年已发行的DRC20老代币，非极早期。）, @inkrouters（Ink链上AI推理基础设施，已上线产品，非打新/发射台。）, @luciaprotocol（已进行TGE前空投与Season 1，非极早期未开盘项目。）, @kaleidoswap（已上线主网浏览器扩展的成熟BTC/RGB项目，非极早期。）, @Leanboysol（已发币上线主网的Solana硬件钱包项目，非极早期。）, @LiquidiumFi（已上线运营的BTC借贷协议，非极早期。）, @turretobelisk（TURRET代币已上线并运行分红机制，非极早期未开盘。）, @sonsofsatoshi0（Ordinals 老项目，最新推文停在 6 月，近期无 mint/预售或任何新预告，无可参与入口。）, @iruletrenches（交易员个人 KOL 号，只发喊单与闲聊，非项目官号，无任何发射信息。）, @Keya_9x（TapeOut 生态内容/KOL 号，长文解读他人项目，非项目官号且无 mint/预售可参与。）, @HQuarterma43504（个人时政/文化闲聊号，与 HPC 挖矿无关，无项目官号与任何发行信息。）, @scout_sensei（SEO/AI 收录榜单工具，非加密打新，官号 0 推文，无任何可参与信息。）, @MatthewChang（工业自动化公司创始人个人号，讨论制造业与投资，与加密打新无关。）, @aunder（VC 合伙人个人生活号，无项目官号或代币发行信息。）, @max21e8（个人研究/挖矿话题账号，无项目官网也无任何新盘或早期池子预告，谈的是中本聪旧史与AI。）, @EMPEROR158519（TapeOut 生态内容创作者/成员个人号，发的是自制动漫视频与生态介绍，非项目官号、无新盘。）, @xing8047（个人中文KOL号，只转述 TapeOut 理念并贴两条链接，无项目账号或早期参与入口。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3832)：ufNext=2511, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
