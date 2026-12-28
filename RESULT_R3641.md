# RESULT R3641

- 时间：2026-12-29 03:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.941 -> 110.931 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2312 -> 2362 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=441, bytes=3041098)

## 新收录 (2 张)

- quanpegart｜Quanpeg｜@QuanpegArt｜打新｜focus:false｜links.x=https://x.com/QuanpegArt｜官号发布 coming soon 预告并已上线 $QPEG 合约与交易，属极早期可参与项目。
- kinkon-ink｜KINK｜@KINKon_Ink｜打新｜focus:false｜links.x=https://x.com/KINKon_Ink｜官号确认 FCFS 已结束、Public Mint 开放中，属极早期仍可参与的 Ink 链 NFT 打新。

## 观察 / 拒绝

- watch (4): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台，测试网开放仍可参与，官号持续发布预告）, @crownbitnft（官号零推文，仅bio称Ink上像素RPG免费mint，无任何官号预告证据）, @HumanBehindArt（官号零推文，仅官网与简介，无任何预告或可参与信息，暂列观察。）, @inkbitsv4（官号零推文，仅简介称 Ink 链收藏品 v4，无预告与参与入口，列观察。）
- reject (28): @albusxyz（个人KOL/社区建设者账号（6535条、2021年起），介绍的Mavericks DAO为个人社区项目，无官方打新/铸造，非项目官号。）, @jravise332（12关注、55条、空bio的个人号，仅零散转评，无项目定位、官网或打新预告。）, @uniqtrace（已上线的Telegram CA提醒机器人，多链AutoBuy已live，属工具/基础设施且非打新项目。）, @BagWorkersHQ（创作者/平台TheMintPlug账号，内容为粉丝图与Primals NFT抽奖，非自身打新/发射。）, @mimcoinbtc（$MIM为2021年已发币老项目，现仅预告在Ink分享历史与teaser，非极早期可参与打新。）, @Aki_DesRois（AI动漫同人短片YouTube频道，与加密打新无关。）, @Lotion_joe（个人交易KOL，内容为行情与代币观点，非项目官方号也无首发打新。）, @Bandit_IRL（个人KOL吹@dphnAI/$VVV并贴base合约，非项目官号且代币已上线交易。）, @0xLamps（个人账号，内容为AI/社会随笔，无项目官方定位与打新动作。）, @distopyian（个人号围绕pumpfun $snape meme喊单，非项目官方号且已上线交易。）, @Oringold_（中文MEME叙事KOL，非项目官号，无自有发行或可参与打新）, @CyreneAI（已上线运营的Solana资本基础设施平台，非极早期新项目）, @HODLonAnubis（$HODL已发币并上线CoinGecko，属已上线老项目）, @ethnimbus（以太坊客户端基础设施团队，非打新项目）, @AstraCoreGlobal（已运营钱包产品，仅推广他人代币，非极早期新项目）, @Wrinkle_fun（游戏项目，按规则游戏类不收）, @Anubis_Labs（Anubis生态孵化器/资本引擎，已运营，非极早期打新）, @Rocket_Swap_（已运营DEX产品，发布功能更新与社区互动，非极早期打新）, @NeilMoonstrong（XRPL 生态 KOL/评论号，非项目官号，无打新预告。）, @zakk_okx（OKX 官方高管号，非极早期项目官号，属基础设施/大厂。）, @PlayMintXYZ（已发币 $PLAY 并上线交易，属已上线项目，非极早期。）, @VaultBags（已发币 $VAULT 并运行数月，属已上线老项目。）, @JoeLesh4（个人评论号，内容为政治与股票/XRPL 讨论，非项目官号。）, @_itzsammy（个人政治评论号，无任何加密项目或打新预告。）, @web3lgx（中文 TapeOut 社区内容号/KOL，只做日报和火学小课堂，非项目官号，也没有任何 mint 或打新动作。）, @maksimmoon（个人号，作品 DOGE MOON 是 DogeOS 测试网上已上线的游戏，游戏类不收且已上线。）, @rocinante2d（这是伊朗时政评论的中文账号，与加密打新无关，是撞名误入。）, @cielofinance（成熟交易终端（39K 粉）已发币运营多年并官宣关停清算，非极早期可参与项目。）
- 404/失效 (2): @https, @The
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3642)：ufNext=2362, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
