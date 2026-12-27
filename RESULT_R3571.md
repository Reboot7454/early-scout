# RESULT R3571

- 时间：2026-12-27 16:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 133（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 112.894 -> 112.894 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1929 -> 1979 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=20 nonNft=20 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=36)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=403, bytes=2981123)

## 新收录 (1 张)

- vanishnetwork｜Vanish Network｜@VanishNetwork_｜台子/Meme｜focus:false｜links.x=https://x.com/VanishNetwork_｜极早期隐私发射台官号（14 推/90 粉），平台 12-24 刚开放，无痕发币与手续费买回销毁机制仍在迭代，可立即参与

## 观察 / 拒绝

- watch (3): @ArcanusNetwork（Arc 生态隐私协议，处在资助流程与产品内测期，尚无 mint、代币或任何参与入口，暂不建卡）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，测试网已开放可参与，官号持续预告）, @bazingahappy（个人号预告基于 Uniswap V4 hook 的地板价新meme并发布预热页，合约测试中、无独立项目官号。）
- reject (27): @KarstenPalmer（个人开发者号，分享 AI humanizer/字体作品，非项目官号，无打新或挖矿入口）, @Cyberzks（RGB 生态 KOL/研究者个人号，讲 RGB 资产与平台币，并非项目官方推特）, @123_capital（做市商量化机构官号，内容为 BTC 订单簿研究报告，无极早期打新或挖矿参与入口）, @navirafun（Play-to-earn MMO 游戏，属于游戏类，且 $NVR 已在 Solana 上线发币）, @FanAccountPyon（Pyon 粉丝账号（自述 Fan account 非官方），Pyon 代币已在 Solana 上线）, @01Resolved（链上财务数据与研究平台（提交黑客松、发周报），非极早期打新，无 mint 或挖矿可参与）, @catcursormeme（Solana meme 币已发币上线并挂 DexScreener，非盘前极早期项目（官号仅 3 推））, @therealturch（Stripe 稳定币卡业务负责人个人号，发餐厅清单与人事动态，非项目官号）, @paskywallet（自托管钱包已上线并已发币，属基础设施非打新）, @voutwallet（RGB 钱包已上线运营，属基础设施非打新）, @unseendotmoney（隐私交易协议已上线并已发币，非极早期）, @Tokenized99（个人挖矿推广号，非项目官号）, @EaglyFi（Hyperliquid 自营交易平台已上线运营，非打新）, @epayelysium（$EPAY 已上线 Uniswap v4 并完成迁移，非极早期）, @SIMANLABS（孵化/流动性服务公司，非打新项目）, @KLXS1319（个人国学/命理内容号，非项目官号）, @BruceBlue（个人 KOL 号，非项目官号）, @yeerya（个人KOL/生态研究者号，仅发TapeOut每日简报与长文，非项目官方发新，无可参与的新发行。）, @DavidGeorge83（a16z 普通合伙人个人号，仅VC观点贴，非极早期新项目也无参与入口。）, @MeteoraEco（Meteora 官方生态号已成熟（3万推/1.8万粉），非极早期、无具体新盘可参与。）, @RXwhale（AI视觉创作者KOL号，多为替他人项目宣传与转发，非项目官方号、无自身发行。）, @maksimmoon（DogeOS 上 DOGE MOON 游戏个人开发者号，游戏类且个人号不收。）, @bitcoin2themars（TapeOut 生态 KOL/社区人物个人号，「Coming soon」为泛生态情绪，非项目官方新盘。）, @CryptoLoser9（RWA University 创始人、TapeOut 社区投资人个人号，内容为长文/观点，无新发行。）, @EMPEROR158519（普通加密分析师个人号，转发/介绍 TapeOut 生态，低互动，非项目官号。）, @xing8047（个人社区粉丝号，多为转发与零散发言，非项目官方发新。）, @0x_in4nn（个人/社区站台号（TapeOut 支持者），并非新项目官方推特；发文只是为已收录的 TapeOut/$BEM 站台宣传并推广 TapeGame 游戏，没有可参与的新打新机会。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3572)：ufNext=1979, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
