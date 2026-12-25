# RESULT R3495

- 时间：2026-12-26 02:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.36 -> 114.357 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1246 -> 1296 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=32 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2989204)

## 新收录 (3 张)

- abyssalsink｜Abyssals｜@AbyssalsInk｜打新｜focus:false｜links.x=https://x.com/AbyssalsInk｜这是 Ink 链上的全链 squid NFT，共 1,000 只；官号 12-25 新建，只有 2 条原创推文，且包含图文预览（浏览 1332），并明确写出 hatching on Ink 的参与路径，因此属于极早期、仍可参与，应予以收录。
- marvoloart｜Occultalis｜@marvoloart｜打新｜focus:false｜links.x=https://x.com/marvoloart｜这是艺术家官号；前作 @VeileyesNFT 已售罄，新作 @Occultalis 的 allowlist 正在发放（持有 5 个以上 Veileyes 可获白单），属于极早期且可参与的 NFT 首发，因此予以收录。
- jellminefun｜Jellmine｜@jellminefun｜台子/Meme｜focus:false｜links.x=https://x.com/jellminefun｜极早期 Solana 发射台官号，已发平台唯一 CA 并预告上 DEX，仍可参与

## 观察 / 拒绝

- watch (3): @pressinknft（该账号定位为 Ink 链上的 onchain pressing game，建立仅 1 天、tw=0，且没有任何官号推文、官网或参与入口；等官号首次发布预告后再按极早期收录，而非因为缺少具体钟点。）, @encryptedzec（该账号建立于 12-23，只有 3 个关注、0 个粉丝和 0 条推文，bio 只写了 Coming soon，没有链名、入口或项目细节；等官号首次发布预告后，再按极早期项目判断是否收录，现在待观察。）, @redactpad（自称 private token launchpad 的极早期官号，但 0 推文、无官网无预告，需观察）
- reject (28): @ShinraHQ_（这是 2022 年的旧号，内容以喊单和互相调侃为主，完全没有新项目的预告或参与入口，不属于极早期项目。）, @Marvolo（该账号是 2007 年的个人号，推文只有色情内容和互推短链，没有任何项目内容。）, @jcspinell（该账号是 CollabFund 的 GP 个人号，内容围绕 LP 和创业观察，没有项目预告或参与入口。）, @RyanMWexler（该账号是 Signalfire 的 VC 个人号，推文讨论 AI 和公司观点，没有新项目的早期参与信息。）, @arpanpunyani（该账号是 GarudaVC 合伙人的个人号，内容为投资组合新闻，没有自身项目的发行或 mint 信息。）, @christine_tsai（该账号是 500 Global 的 CEO 个人号，内容为生活随拍和转推，没有项目预告。）, @TheCryptoPills（2021 年老牌 NFT 项目已上线 OpenSea，仅二级展示更新，非极早期）, @deadpouule（个人运营号，主项目 Hookit 已在 Ink 上线并发行代币）, @AnubisLayer1（L1 主网已于当年 4 月上线，非极早期且属基础设施）, @Zibitechfun（Solana 后量子安全基础设施，已发币并宣布 live，属基础设施）, @ApexRisingio（多链 DEX/Perps 平台已上线、$APEX 已发行，非极早期）, @clanker_world（成熟 token 发射平台，37k 粉长期运营，非极早期）, @Rafacampos271（$DOG 社区个人粉丝号，非项目官方，$DOG 为老 meme）, @Megalodon9491（个人 KOL 号，推广 Canton 上已上线 meme，非项目官方）, @nullsetswap（$NULLSET 已在 Raydium LaunchLab 上线并公布 CA，属已发币项目，非极早期可参与打新。）, @Multisea_io（跨链 NFT 聚合/桥协议已运营多月并上线多链，属老项目基础设施，非极早期打新。）, @MichaKlein1（个人艺术家账号，非项目官号，且 CryptoPills 为已发行老 NFT 系列。）, @Jova_Beta（$DOG 社区 KOL 个人号，非项目官方推特，且 $DOG 为已上线老币。）, @ThaCryptoSaiyan（加密说唱/内容创作者个人号，非项目官号。）, @J72MeDia（足球视频剪辑媒体号，与加密打新无关。）, @Avimanyutwt（个人增长/AI 内容号，无项目官号或打新预告。）, @3d_punk（NFT 艺术家个人号，仅转推行情，无项目官号打新预告。）, @misaENFP（OKX 品牌经理/KOL 个人号，非项目官号，无打新预告。）, @Jiajia_OKX（OKX 社区大使/品牌经理个人号，非项目官号，无打新预告。）, @orxyne（多链Launchpad索引API/MCP基础设施，$ORX已发CA上线，非仍可参与的极早期打新）, @EMPEROR158519（个人KOL/分析师账号，非项目官方，无打新/铸造入口）, @xing8047（个人KOL/社区宣传号，非项目官号，无新资产或铸造预告）, @HandlesLink（支付/身份基础设施已上线产品，无代币发行或铸造参与窗口）
- 404/失效 (1): @handle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3496)：ufNext=1296, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
