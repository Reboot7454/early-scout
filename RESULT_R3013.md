# RESULT R3013

- 时间：2026-12-15 21:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 14.708 -> 14.511 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": ["DOG SOCIENTY (@DogSocienty) · 22:40 CST"]}
- ufCursor: 2082 -> 2132 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=398, bytes=2838506)

## 新收录 (9 张)

- rejectbunnies｜Reject Bunnies｜@RejectBunnies｜打新｜focus:false｜links.x=https://x.com/RejectBunnies｜官方推特今日刚建、有独立官网并明确 Robinhood Chain 4,336 个 NFT 定位，属极早期仍可参与项目，无 mint 钟点不构成不收录理由。
- hoodpixelpunks｜Hood Pixel Punks｜@hoodpixelpunks｜打新｜focus:false｜links.x=https://x.com/hoodpixelpunks｜官号极早期（fwing 3）已发带图预告「First Hood Pixel Punks are coming」，建设于 Robinhoodapp × OpenSea，符合极早期官号预告收录。
- vidichain｜vidi（VIDI Chain）｜@vidichain｜挖矿｜focus:false｜links.x=https://x.com/vidichain｜极早期 GPU PoW 公平发射 L1，官号确认 12-17 12:00 UTC 创世，预挖与预售均为 0，仍可参与
- dogsocienty｜DOG SOCIENTY｜@DogSocienty｜打新｜focus:false｜links.x=https://x.com/DogSocienty｜Robinhood Chain NFT 官号已确认 12-15 分阶段开 mint（GTD 免费），仍可参与
- bnbguardianz｜GuardianZ｜@bnbguardianz｜打新｜focus:false｜links.x=https://x.com/bnbguardianz｜官号已发 GuardianZ 预售 mint 预告，日期与价格均待定，属极早期仍可关注参与
- fairpropxyz｜FairProp｜@FairPropXYZ｜打新｜focus:false｜links.x=https://x.com/FairPropXYZ｜HyperEVM 链上 prop 挑战平台，测试网已上线，whitelist 开放，FAIR 主网尚未发行
- santaboo-nft｜SantaBoo｜@Santaboo_nft｜打新｜focus:false｜links.x=https://x.com/Santaboo_nft｜官号确认 12-25 在 Robinhood Chain 免费 mint 2,500 个 NFT，开始前仍可参与
- buidlandbuidl｜Buidlers｜@BuidlAndBuidl｜打新｜focus:false｜links.x=https://x.com/BuidlAndBuidl｜BNB Chain 极早期 NFT 首发，官号明确 coming soon 并开放钱包登记，仍可参与。
- thestitchedcats｜The Stitched Cats｜@thestitchedcats｜打新｜focus:false｜links.x=https://x.com/thestitchedcats｜Robinhood Chain 极早期 NFT，官号明确 whitelist open 并开放登记，仍可参与。

## 观察 / 拒绝

- watch (5): @QBITradar（极早期（12-15 新建）以太坊 10,000 枚量子生物 hunt 项目，但官号 0 条推文、无官网，缺少官号自己的预告或参与路径，暂列观察。）, @Matrixdotapp（为已有 1.6 万粉的新金融/钱包基础设施产品，公告首个 DeFi 模块下周上线，但无代币或铸造参与路径，基础设施类暂列观察。）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain 首个后量子 NFT 发射台，官号确认 12-18 13:00 UTC Genesis 免费 mint，WL 开放中）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台官号，已发预告视频并明确即将上线，仍可参与。）, @outrun_market（官号无原创内容，仅转推，无法确认项目自身预告。）
- reject (20): @moonlandershq（定位为以太坊像素月球殖民地游戏（land、mine、earn ETH），属游戏类，按门槛游戏不收。）, @Mal0www（个人 KOL 号，内容为链上土狗分析点评并挂 pump.fun 个人页，非项目官方推特，按规则不收个人号。）, @mlmabc（内容为比特币休眠地址/巨鲸转账的链上新闻跟踪，属新闻媒体型 KOL 号，无自有项目或打新标的。）, @0xZerah（个人 meme 交易 KOL，bio 明示收付费群（1sol/月起），内容为晒单 call，非项目官方号。）, @salamorXBT（个人推广号，转发 trychaos 的 Elysium launchpad 链接并分发「前 125 个地址」，非项目官方推特，按个人号规则不收。）, @doohambba（韩国 IP/角色内容与周边号，官号已公开声明未发行任何 NFT 或代币并与相关账号无关，非打新主体。）, @EkuboProtocol（Starknet 上自 2023 年运行的成熟 DEX，已上线，不属于极早期打新）, @WhaleWatchSTX（为已上线 Stoxes 代币做链上数据警报的追踪工具号，无新发行非早期项目）, @crypto_ninjas（加密新闻媒体号，只发资讯与标准解读，不是可参与项目）, @vesuxyz（Starknet 上自 2024 年运行的成熟借贷协议，已上线，不属于早期）, @trovesfi（已上线老项目，且近期发生漏洞事件，非极早期打新。）, @Use_Strike（Elysium 生态 perp/合成期权产品，按规则硬排除。）, @paprwarriors（游戏类项目，按规则不收。）, @plether_fi（已主网上线并开放交易，非极早期项目。）, @noahsafu（个人 KOL/投资号，非项目官号，按规则不收。）, @TomatooKingdom（老项目多链 NFT 已发行，非极早期打新。）, @baltexio（已上线运营的跨链隐私兑换产品（个人账户、返现、Nymis 路由均已 live），官号无任何 mint/预售/白名单预告，不属极早期打新。）, @CryptoWax_NxS（内容为 BTC 行情日报、区块里程碑播报并导流周边纪念品商店，官号无自家 mint/预售/白名单预告，属媒体+商店号非极早期打新。）, @PinkBrains_io（DeFi 研究型创作者工作室/KOL 号，只发周报与长文转载，非项目方也无任何 mint/预售动作。）, @perptools（DEXTools 旗下永续 DEX 官号，交易平台与 LayerZero Atlas 集成均已上线运营，属成熟已上线项目而非极早期打新。）
- 404/失效 (2): @1, @TheBruhers
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3014)：ufNext=2132, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
