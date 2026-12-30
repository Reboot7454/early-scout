# RESULT R3705

- 时间：2026-12-30 12:47 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.357 -> 109.354 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2395 -> 2445 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=453, bytes=3067806)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上的极早期发射台，官号活跃且平台已可参与，符合发射台收录。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM上极早期发射台，官号预告mainnet临近且公开beta可参与）
- reject (32): @quantperp（已发币并有二级市场交易与累计成交额，属已上线项目，非极早期。）, @PippinwareLLC（游戏引擎/游戏开发商，属游戏类，按规则不收。）, @INKpawnFi（已发币($PAWN)并上线借贷产品，属已上线项目，非极早期。）, @yydsbubble（个人KOL号，内容为行情点评与喊单，非项目官号。）, @onchainbeliever（个人号，内容为日常闲聊与行情，非项目官号。）, @y2kappa（Kamino 联合创始人个人号，内容为安全与行业评论，非新项目官号。）, @77Saunas（桑拿房定制商个人号，与加密无关。）, @poiThePoi（个人求职/生活号，与加密项目无关。）, @ssailaukan（机器人研究者个人号，内容为技术分享，非项目官号。）, @Treggs6（个人KOL号，讨论代币经济与Launch to Seed，非项目官号，无自身打新动作）, @OnChainGm（已上线多链聚合工具/水龙头平台，非极早期打新项目）, @RealFinOfficial（已发币$ASSET并上线ApeBond销售，属已上线老项目）, @luciaprotocol（已发$LCI并开启Season1空投，TGE定Q1 2027，属已上线项目）, @ZeroScanNet（LayerZero Zero链的第三方浏览器/数据号，非项目官号且非打新）, @Elyon_Chain（$ELN已审计并上线DEX，上市推迟至2027，属已上线项目）, @FX100Perp（永续合约平台已上线公开测试网并运营20周，非极早期打新）, @0xOBSlDlAN（个人KOL号，发布宏观与行情资讯，非项目官号）, @dogdamassa（$DOG社区老项目，已发币上线，非极早期）, @ianai_lab（个人KOL号，只做$DOG/Runes认知科普与安全提醒，无自有打新项目或可参与额度。）, @TangoTango（$DOG社区个人号，近20条中19条为转发，无自有项目或新发行线索。）, @Jova_Beta（$DOG代币喊单个人号，重复推广已上线Solana桥接$DOG，无新项目或早期机会。）, @BMCryptoSwe（个人数据号，追踪已上线$DOG（Rune 840000:3）持仓与交易数，无新发行线索。）, @zkcodex（多链钱包追踪/积分任务工具，产品已上线运营多年，属成熟基础设施，非极早期新项目。）, @etherfuse（RWA稳定债券发行方，2016年创建、产品已在墨西哥/Stellar上线并完成多轮合作，属成熟项目。）, @CCPiggy_（中文链上KOL个人号，内容为饭局、直播解说与行情随感，无自有项目及可参与发行。）, @Duderichy（个人评论号，话题为AI/能源/生活随想，与早期发行完全无关。）, @gmharryyy（个人号，正就X Layer黑客松评奖维权发长文，AlephTape为既有部署项目，无新发行或可参与额度。）, @AstraCoreGlobal（多链钱包/交易基础设施官号，2023年创建已长期运营，近期仅推广第三方Call Dog白名单，非自身早期发行。）, @cryptolution101（其为 YouTuber/链上数据 KOL 媒体号，内容以新闻解读和 $DOG、$LOBO 等 meme 宣传为主，并非项目官号，也不是极早期仍可参与的项目，故不收录。）, @bitcoin2themars（个人 KOL 号（火星人Ryan），推文仅为 $BEM/TapeOut 布道与哲理感悟，并非项目官方账号，也不属于极早期仍可参与的项目，故不收录。）, @ponsdesk（该账号是个人 meme/deg领袖号，发布 $STARXU、$ONE 等代币推广，并转发 caissonone launchpad；它并非项目官号，也没有官方极早期预告，故不收录。）, @AnubisLayer1（Anubis Chain 为 EVM L1 基础设施，已上线主网，不属于极早期仍可参与的新项目，也没有 mint/预售机会，故不收录。）
- 404/失效 (1): @giwa
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3706)：ufNext=2445, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
