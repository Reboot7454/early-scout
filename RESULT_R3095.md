# RESULT R3095

- 时间：2026-12-17 14:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 142.231 -> 142.062 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3065 -> 3115 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=79 nonNft=78 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=2915870)

## 新收录 (7 张)

- playdgreed｜Dungeon of Greed｜@PlayDGreed｜打新｜focus:false｜links.x=https://x.com/PlayDGreed｜官号极早期（fwing 18），Beta 免费注册开放、Summon at launch 预告明确，仍可参与。
- postquantumgame｜Post Quantum｜@postquantumgame｜打新｜focus:false｜links.x=https://x.com/postquantumgame｜官号极早期（fwing 2），Solana P2E 游戏已上线可玩，质押挖矿奖励开放参与。
- playlootsol｜Loot｜@PlayLootSol｜打新｜focus:false｜links.x=https://x.com/PlayLootSol｜官号极早期（fwing 3），浏览器 FPS 已上线可玩，Coming Soon 预告后已开放参与。
- bitbeanies｜bitBeanieBabies｜@bitBeanies｜打新｜focus:false｜links.x=https://x.com/bitBeanies｜官号极早期（fwing 1），Solana NFT 铸造已 LIVE，仍可参与。
- actualcompute｜Actual Compute｜@actualcompute｜打新｜focus:false｜links.x=https://x.com/actualcompute｜官号极早期（fwing 6），RL 交易模型 Perp 已上线主网，可加入训练参与。
- reaperman78｜Reaper Project｜@ReaperMan78｜台子/Meme｜focus:false｜links.x=https://x.com/ReaperMan78｜官号持续预告 Genesis NFT 与 NFT Launchpad，计划 2027 年 1 月启动，仍在建设期可参与。
- kivotoken｜Kivo Network｜@kivotoken｜挖矿｜focus:false｜links.x=https://x.com/kivotoken｜官方号极小且仍可免费挖矿参与，属早期挖矿奖励生态，并预告新功能。

## 观察 / 拒绝

- watch (1): @Mizd1r（个人 Solana dev 号，提及自建 Runefi 但为个人号且无官号确认铸造时间。）
- reject (26): @smolemaru（个人艺术家/KOL 号，非项目官号，仅提及他人项目 Primordia。）, @4rdiansyahh（Web3 KOL/内容创作者个人号，非项目官号。）, @EvilPanda（个人交易/LP 博主号，非项目官号。）, @tastelabs（AI 基础设施/搜索 API 项目，非打新资产，属基础设施不收。）, @perptools（2024 年创建且 Season 2 已上线、有代币与质押，属已上线老项目，非极早期打新。）, @blockrailHQ（已 live 的 RPC/行情数据/代理工具，属基础设施而非早期打新项目。）, @HBARSoot（已发币并运营两年的 meme 项目，属老项目且无早期参与空间。）, @crypto_ninjas（加密新闻与研究媒体号，不是项目官方打新账号。）, @extendedapp（已发 XTEN、上线永续 DEX 与质押回购，属成熟上线项目。）, @pacifica_fi（已在 Arbitrum 上线永续、Print 等产品并有活动，属已上线项目非极早期。）, @OndoPerps（Season 2 已运行、交易量超 100 亿美元，属已上线成熟永续平台。）, @dYdX（老牌去中心化永续协议，已上线并社区治理，非早期打新项目。）, @edgeX_exchange（已上线永续合约 DEX，$EDGE 空投此前已发放，当前仅为 Mystery Box/复制交易等存量运营，非极早期打新。）, @tradeparagon（产品已在 Hyperliquid 上线交易各类合成永续并持续上新市场，无 mint/预售或早期可参与窗口。）, @popdex_（已运行三个月、持仓量 $120M+ 并累计返利 $2M+，属成熟运营平台，非极早期打新。）, @risextrade（2023 年创建、已上线股票与外汇永续并持续空投 RISE 积分的成熟平台，非极早期项目。）, @PhoenixTrade（Solana 上老牌永续 DEX，已上线多类资产交易与年终活动，无 mint/预售等早期参与机会。）, @bulktrade（已上线运营的 24/7 永续交易平台，当前仅预告新增原油基准与 OLP 池，属存量产品更新。）, @DecibelTrade（已在 Aptos 上线且累计交易量 $10B 的成熟链上交易所，无预售或早期参与机会。）, @Poly_Perps（Polymarket 官方永续产品已上线并每日推新标的，属成熟平台的产品扩展而非早期打新。）, @QFEX（已上线 24/365 股票永续并提供亏损退款活动的运营中平台，无 mint/预售窗口。）, @Canborsa_DEX（2021 年创建、累计永续交易量 $100M 的 Canton 生态 DEX，属成熟老项目，非极早期。）, @MonacoTrading（已上线运营的 frontier markets/perp 平台，自报 $1 亿成交量、999 人 Telegram 已近满，属成熟产品而非极早期可参与打新，官号仅预告「new markets」功能，不是 mint、预售。）, @ekidenfi（Canton Network 上机构级 perp 平台，V2 已上线交易并有 XP 与抵押品合作更新，非极早期；「手机版 coming soon」只是 App 预告，不能作为新卡收录理由。）, @Hertzflow_xyz（主网已上线，测试网收官并自报 21.9 万用户、$46 亿成交额，四万余粉，明显不属于极早期；「Genesis Vault 绑定 X」是上线后绑定向导，不是仍可参与的早期首发。）, @repponet（代币已在 Base 上线并有回购销毁、$381K 年化收入与节点奖励，属已发币成熟项目，官号「more updates coming soon」只是产品迭代，不符合极早期仍可参与收录条件。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3096)：ufNext=3115, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
