# RESULT R3012

- 时间：2026-12-15 21:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 14.955 -> 14.772 | spendUsdEst≈0.1320
- smartFollow: {"calls": 18, "newHits": 18, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2032 -> 2082 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=76 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2828327)

## 新收录 (13 张)

- hegemonprotocol｜Hegemon｜@hegemonprotocol｜挖矿｜focus:false｜links.x=https://x.com/hegemonprotocol｜极早期抗量子PoW隐私币官号，官宣12月18日主网上线，仍可参与挖矿
- robin-hoodrats｜RobinHoodrats｜@Robin_Hoodrats｜打新｜focus:false｜links.x=https://x.com/Robin_Hoodrats｜Robinhood Chain 上 1,111 个 Robin Hood 主题 NFT，官方号正在发放 GTD 与免费 mint 名额，仍可参与。
- pepe404rh｜PEPE404 RH｜@pepe404RH｜打新｜focus:false｜links.x=https://x.com/pepe404RH｜Robinhood Chain 上 4,040 个 PEPE404 免费 mint，游戏解锁 WL/GTD 名额，官方声明唯一账号。
- rhizomarket｜Rhizomarket｜@Rhizomarket｜打新｜focus:false｜links.x=https://x.com/Rhizomarket｜Kaspa 上 AI 辩论预测市场，官方宣布 testnet 已上线运行、主网将至，仍可参与测试。
- kinwild-1｜Kinwild｜@Kinwild_1｜打新｜focus:false｜links.x=https://x.com/Kinwild_1｜极早期 NFT，官方宣布迁至 Robinhood Chain、供应 444 免费 mint，仍处白名单参与阶段。
- crimebossrh｜Crime Boss｜@CrimeBossRH｜打新｜focus:false｜links.x=https://x.com/CrimeBossRH｜极早期官号视频预热 Robinhood Chain 像素黑帮 NFT/$BOSS 项目，仍处预告阶段。
- aevionlabs｜AEVION LABS (ZENESIQ)｜@aevionlabs｜台子/Meme｜focus:false｜links.x=https://x.com/aevionlabs｜极早期 Solana 发射台 ZENESIQ 官方号，发布开发日志与视频预告，devnet 已测试尚未上线。
- goblersrh｜Goblers｜@GoblersRH｜打新｜focus:false｜links.x=https://x.com/GoblersRH｜Robinhood Chain 极早期 NFT 官号，明确 FREEMINT 且仍可交 EVM 参与。
- memehash-rh｜MemeHash｜@MemeHash_rh｜挖矿｜focus:false｜links.x=https://x.com/MemeHash_rh｜Robinhood 生态极早期 PoW 挖矿+NFT 官号，已开放 launch list 候补。
- barbarianguys｜Barbarian Guys｜@barbarianguys｜打新｜focus:false｜links.x=https://x.com/barbarianguys｜Robinhood 极早期 NFT 官号，12 月 17 日免费 mint 且白名单开放。
- audiofundotfun｜AUDIO｜@AUDIOFUNDOTFUN｜台子/Meme｜focus:false｜links.x=https://x.com/AUDIOFUNDOTFUN｜今日新建的Solana发射台官号，首推视频公布「5秒链上音频发币」定位，极早期仍可参与，符合收录两条门槛。
- mr-impossible10｜Mr Impossible (MI)｜@mr_impossible10｜打新｜focus:false｜links.x=https://x.com/mr_impossible10｜官号明确预告BNB免费mint（coming on BNB with Freemint）并持续放预览图，仍可参与，按新门槛收录。
- gowakshq｜Gowaks｜@GowaksHQ｜打新｜focus:false｜links.x=https://x.com/GowaksHQ｜官号自说「OGs Free mint coming soon @RobinhoodCrypto」并收EVM地址互动，无钟点也按新门槛收录。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期模块化代币发射台官号，官网与视频已出、即将上线。）, @QBITradar（极新账号仅有简介，0 推文、无公告或参与入口，暂列观察。）
- reject (19): @casparschwa（以太坊基金会研究员个人号，非项目官号，无打新预告）, @LikeMJ5（个人KOL号，仅讨论ZEC/Hyperliquid行情，无项目预告）, @tetonotsorry（个人设计师号，无项目打新预告）, @dg_goens（个人号，Zora持仓展示，无项目预告）, @johnlilic（投资人个人号，仅转发/评论Hegemon，非项目官号）, @RossAngeles（Solana Mobile市场负责人个人号，无打新预告）, @iphelix（安全研究员个人号，讨论密码学威胁，无项目预告）, @MattFiebach（Entropy Advisors个人号，讨论Arbitrum/Elysium收入，非项目官号）, @UTUUUUTUUUUTUUU（个人号，仅一条Hello，无项目信息）, @WhaleWatchSTX（BNB Chain 上 Stoxes.fun 的数据告警机器人/看板，非新项目发行，无 mint 或预售。）, @LayerZero_Labs（LayerZero 官方号，$ZRO 已上线属老项目，仅发布国库增持公告，非早期打新。）, @EkuboProtocol（Starknet 上成熟 DEX/AMM 协议，2023 年已上线运营，非极早期打新。）, @crypto_ninjas（加密新闻资讯媒体号，纯行情与项目解读，非项目方发行方。）, @caleb_banister（LayerZero 联创个人号，非项目官号，无新项目或打新预告。）, @xyz_pingan（个人中文 KOL/段子手账号，非 Tape 项目官号，不收录。）, @arilitan（LayerZero 前 COO 个人号，无任何项目打新信息。）, @baltexio（多链隐私兑换平台已上线并有个人账户，非极早期打新项目。）, @moonlandershq（以太坊上的像素月球殖民游戏，按规则游戏类不收。）, @CryptoWax_NxS（运营一年、近千条推文的每日行情/区块新闻播报加周边商店，属媒体KOL号而非极早期可参与项目。）
- 404/失效 (1): @TheBruhers
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3013)：ufNext=2082, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
