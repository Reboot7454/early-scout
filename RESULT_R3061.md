# RESULT R3061

- 时间：2026-12-16 21:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 148.785 -> 148.612 | spendUsdEst≈0.1540
- smartFollow: {"calls": 18, "newHits": 11, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1365 -> 1415 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=77 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=410, bytes=2871310)

## 新收录 (3 张)

- zenithperps｜Zenith｜@zenithperps｜打新｜focus:false｜links.x=https://x.com/zenithperps｜这是项目官方推特，只有 7 条推文并创建于 2026-11-25；官号已发布产品预告并开放 waitlist，首批邀请正在发放，仍可参与。
- gomotionxyz｜Motion｜@gomotionxyz｜打新｜focus:false｜links.x=https://x.com/gomotionxyz｜这是项目官方推特，2026-06 创建且互关仅 22，处于极早期；产品已上线、可实际做多做空参与，并有持续视频预告。
- timegpt-io｜TimeGPT｜@timegpt_io｜打新｜focus:false｜links.x=https://x.com/timegpt_io｜这是项目官方推特，只有 24 条推文、互关数为 0，处于极早期；官号已预告 API 即将开放，并持续发布研究进展和图片，按官号预告照常收录。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期可编程代币发射台官号（37 粉、25 推、11 月新建），社区已开放、测试网阶段仍可参与。）
- reject (30): @ForestBai1（这是 Foresight Ventures 联创的个人号，内容以 Mojo 站台和个人观点为主，因此不属于项目官方推特。）, @jonnabutija（这是韩国个人生活号，内容为晒娃、期权心得和 AI 试用，既不是项目官号，也没有任何预告。）, @moonboy666___（这是个人娱乐号，发布梗图、视频和随想，既没有官号性质，也没有可参与的早期项目。）, @pingucharts（这是行情 KOL 号，只附带宣传其个人项目 Zenith；项目官号为 @zenithperps 且已单独收录，因此不重复收录。）, @rassiebrah（这是个人艺术家号，The Stoned Rat JPEG Cult 已在 OrdX 开盘且基本售罄，因此不再符合极早期且仍可参与的条件。）, @yfazar22（这是印尼个人短视频号，内容为 Facebook/YouTube 创作与 ChatGPT 试用，与加密打新完全无关。）, @smolemaru（这是艺术家个人号，背后 $zaibatsu/@ZaibatsuWagies 已发币上线，推文只是随口提到想在 ink 上做点新东西，没有官号式的开盘预告。）, @SpiderPool_com（成熟比特币矿池（约占全网 8% 算力、已推进 NYSE 合并），属老项目/基础设施，并非极早期可参与打新。）, @Jeissca_M（个人 KOL 号（Anome 高级合伙人），推文为生活/言论内容，非项目官方打新号。）, @UnityLabs_Tech（区块链开发代理公司号，$YIN 代币规划在 2027 年 Q1，当前无任何可参与的极早期窗口。）, @crypto_ninjas（加密新闻媒体号（5.7 万粉、7.7 万推），纯新闻解读，按规则媒体/KOL 不收。）, @MetaDAOProject（Solana 上成熟发射台（2023 年起、4.5 万粉、多轮 ICO 已完成），属老平台非极早期项目。）, @CamilaQuirinoMH（中文个人 KOL 号，内容为 AI/Web3 深度拆解与日常，非项目官号。）, @OctoPeepsNFTs（2022 年的成熟 NFT 项目（6.9 万推），已有二级市场与工具产品，属老项目非早期。）, @Tapekoala（TapeOut 生态个人建设者/评论号，讨论 BEM 与 Tapetape，并非某新项目官方发售号。）, @InterLinkDropsX（空投/挖矿推广聚合号，多项目对比与邀请链接，非任一极早期项目官方号。）, @Dog_Planet_ERC（已发币上线且为游戏/NFT 老项目，非极早期可参与打新。）, @gmharryyy（个人 KOL 号，讨论 TapeOut 生态与行情，非项目官号。）, @NftNoss（长期无更新且无任何新项目预告，非极早期可参与项目。）, @baltexio（已上线运行的隐私跨链兑换产品，非极早期打新。）, @ZombabieZ_nft（老 NFT 项目，近期仅周边商店与免费小游戏，非新铸造。）, @Companeons（Phase 2 预售已开且为老项目，非极早期可参与。）, @solskypilots（老 NFT 项目，MystiKeys 奖励已上线，非新铸造。）, @repponet（已发币上线并有收入/回购，属成熟项目非极早期。）, @93bitmap（个人 KOL 号，讨论 BEM 矿机与 TapeOut，非项目官号。）, @OnchainBridges（已上线运行的互操作性基础设施，非极早期打新。）, @UniFy_io（2023 年已上线的成熟 D-commerce 建店平台，近月仅 3 条原创抽奖、无新 mint/预售预告，非极早期。）, @GoatzNFT_（2022 年多链 NFT 老项目，四周年仅办抽奖与 NFT 迁移至 VeChain，无新 mint，非极早期。）, @perptools（DEXTools 官方永续 DEX，产品已上线并进入 Season 2 积分，perp 类项目硬排除。）, @ShiniRealms（2023 年 NFT 项目，近期仅与 Primals 等做抽奖/合作，无官号新 mint 预告，非极早期。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3062)：ufNext=1415, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
