# RESULT R3829

- 时间：2027-01-02 03:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 105.008 -> 104.995 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2361 -> 2411 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=33 nonNft=30 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2991536)

## 新收录 (1 张)

- artixmarket｜Artix Marketplace｜@artixmarket｜打新｜focus:false｜links.x=https://x.com/artixmarket｜X Layer 上极早期自托管 NFT 市场官号，Artix Wizard 铸造进行中仍可参与，可用 $ARTIX 铸造，持有 NFT 可分平台收入。

## 观察 / 拒绝

- watch (2): @DNworks_（个人设计师号发布 Ronin Ichizoku 的 WL 与铸造预告，非项目官号，列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 多链发射台官号，极早期（tw 106、fwing 26），官号宣布主网已上线可创建/交易代币，仍可参与。）
- reject (31): @pinkpillco（市场/文化媒体号，非加密打新项目，无 mint 或预售。）, @RemyBlaireNews（财经新闻主播个人号，不是加密项目官号。）, @stockstreet（股票简报/微盘股推送号，非加密打新。）, @MrRayInk（官号极新，但 $MRAY 已在 MANTA 上线并公布 CA，属已发币上线。）, @CallOfTheStarsX（NakedArmy 子品牌 NFT 社区，办艺术赛与抽奖，非极早期打新。）, @ClawrenceOnInk（官号极新，但 $CLAWRENCE 已上线并有 CA，属已发币上线。）, @WeirdW3Nerd（KOL 个人号，转发/抽奖 NFT GTD，非项目官号。）, @JoyHald18（个人 Web3 博主，讨论第三方 mint 与空投，非项目官号。）, @satheghishere（个人视频创作者/KOL，评测第三方项目，非项目官号。）, @Treggs6（个人KOL号，非项目官号，无新项目预告）, @ZKProofport（ZK隐私基础设施项目，非打新/发射台，无代币或mint预告）, @DogiDrc20（2023年已发币老项目，非极早期）, @inkrouters（AI推理基础设施，非打新/发射台，无代币发行预告）, @lasercatgg（Solana交易工具/狙击器，非打新发射台，无代币发行预告）, @luciaprotocol（营销基础设施项目，已发币并开启空投，非极早期）, @kaleidoswap（BTC RGB交换基础设施，已上线主网，非极早期打新）, @Leanboysol（硬件钱包/签名工具，已发币上线，非打新）, @MoonCoinMemeBsc（BNB链meme币，已发币并在bonding curve交易，非极早期）, @LiquidiumFi（BTC借贷协议，已上线运营，非极早期打新）, @turretobelisk（X Layer 发射台已发币上线并公布 CA，属已上线老项目，非极早期可参与。）, @sonsofsatoshi0（Ordinals/BTC 老项目，长期仅发宣传图，无新 mint 或可参与窗口。）, @TheAntAcademy（NFT 教育/研究 KOL 号，非项目方打新，且为老账号。）, @caissonone（X Layer 发射台已上线运行并公布 CA、有交易量与回购，非极早期。）, @DennisFurrer（个人号，且内容为 Elysium 上 perp/PvP 概念，按规则硬排除。）, @EMPEROR158519（TapeOut 生态 KOL/社区成员个人号，非项目方官号，无 mint 预告。）, @max21e8（个人号，内容为比特币历史讨论，无项目或 mint 预告。）, @scout_sensei（无任何推文、无项目证据，仅产品推广站，非加密打新。）, @xing8047（TapeOut 相关个人 KOL 号，仅转推与短链，非项目方官号。）, @parano1d_chain（项目主网已上线约 4 个月，代币 $NOID 已发币并上所，不是极早期仍可参与。）, @0x_in4nn（这是个人 KOL 或推广号，原推以转推为主，只替 TapeOut、$BEM 造势，没有自己项目官号，也没有发行。）, @cryptolution101（这是新闻或链上分析类的个人 KOL 号，只发行情新闻并推广别人的代币，不是项目官号，也没有自己的发行。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3830)：ufNext=2411, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
