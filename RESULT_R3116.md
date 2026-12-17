# RESULT R3116

- 时间：2026-12-18 01:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 138.233 -> 138.079 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 998 -> 1048 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=86 nonNft=79 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=432, bytes=2925405)

## 新收录 (6 张)

- octlets｜Little Depths: Octlets｜@Octlets｜打新｜focus:false｜links.x=https://x.com/Octlets｜Ink 链 2,000 枚 Octlets NFT 项目官号，极早期且刚进入 reveal 阶段，官网与视频预告齐全。
- dribblefamily｜Dribble｜@DribbleFamily｜台子/Meme｜focus:false｜links.x=https://x.com/DribbleFamily｜Robinhood Chain 上极新发射台 Dribble，官号 2026-12-16 才建、链上数据公开，自营做市代币与发射台机制仍可早期参与。
- zenoranetwork｜Zenora Network｜@ZenoraNetwork｜挖矿｜focus:false｜links.x=https://x.com/ZenoraNetwork｜芬兰团队 EVM L1 官方号，手机端挖矿已开且 Zenora App 早期访问向 NFT 持有者开放，仍可参与。
- faction-tribe｜Faction｜@Faction_Tribe｜台子/Meme｜focus:false｜links.x=https://x.com/Faction_Tribe｜极早期社区官方号（462 粉），持续为成员拿到 free mint/白名单额度并在 Discord 发放，仍可参与。
- verdotfun｜Ver Launchpad｜@verdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/verdotfun｜极早期官方号（84 粉、17 推）自宣抗 rug 发射台 web/iOS 即将上线并公开招募 20 名 beta 测试者，仍可参与。
- quantnoirfun｜Noir｜@quantnoirfun｜台子/Meme｜focus:false｜links.x=https://x.com/quantnoirfun｜极早期 Solana 后量子发射台官号，tw=9、fwing=27，有官网与预告视频，仍可参与。

## 观察 / 拒绝

- watch (1): @Hansaonelysium（空号：0 条推文、无官网、无简介、4 名关注者，无法验证任何预告或发行，暂留观察。）
- reject (27): @J5jayfive（谷歌 AI 销售高管个人号，发的是股票与 AI 行情评论，不是项目官方推特。）, @GrantBradford（Robinhood 客服人员个人号，11 条全为转推，无任何项目预告。）, @DROPALPHAA（20 条全为转推、无原创内容，无法确认是项目官号，更像 alpha 聚合/转发号。）, @RiolaAdri58499（中文个人生活号，仅 3 条推文谈红包与封号，与加密项目无关。）, @ReemarhRee（NFT KOL/社区 mod 个人号，内容为替别人宣传 mint 清单，非项目官号。）, @miracleinvxker（AI 创始人个人号，主体 HyperOrganic 为 AI 创业网络，无代币/mint/挖矿入口。）, @staycloakedxyz（隐私钱包插件已上线运营，属已上线产品/基础设施，无代币发行或打新动作。）, @freesystemslab（斯坦福 AI 与政治经济学研究机构，发布研究论文与资助申请，非加密项目。）, @crypto_ninjas（加密新闻媒体号（5.7 万粉、7.7 万推），只转发行业新闻稿，非项目官号且无任何可参与发行。）, @perptools（DEXTools 官方永续 DEX，产品早已上线并已进入 Season 2 积分运营，属老项目非极早期。）, @swarmiumio（Elysium 上开源 AI agent 集群运行框架，dry-run 工具类基础设施，无代币或可参与发行，按基础设施规则不收。）, @firstholder_eth（2021 年起运营的捐赠驱动免费 NFT 自动领取号，推文已到 980 万条记录，属老号非新项目。）, @extendedapp（前 Revolut 团队永续 DEX，$XTEN 已发币、有回购销毁与质押验证者，属已上线老项目。）, @DogiDrc20（$DOGI 是 2023 年 3 月发行的狗狗链首个 DRC-20，代币流通、DAO 与市场均已运行，属老项目。）, @rugfreepump（官号已宣布 Solana 主网上线，属已发币上线项目，非极早期。）, @pacifica_fi（已上线 Arbitrum 的成熟 perp DEX，非极早期。）, @Dog_Planet_ERC（老项目多链 NFT/代币生态，已发币上线，非极早期。）, @OndoPerps（已上线运行的股票/商品 perp 平台，非极早期。）, @dYdX（成熟 DeFi 协议，非极早期。）, @edgeX_exchange（已上线运营的 perp DEX，非极早期。）, @tradeparagon（已上线 Hyperliquid 上的 power perp 产品，非极早期。）, @popdex_（已上线三个月、有交易量的 perp DEX，非极早期。）, @risextrade（已上线运行的现货/永续交易平台，非极早期。）, @PhoenixTrade（Solana 上已上线运营的永续合约交易所，100+ 资产可交易，非早期打新项目。）, @bulktrade（BULK 已上线运行的中心化风格永续交易所，正推大宗商品上新，非极早期打新。）, @DecibelTrade（Aptos 上全链交易所，已累计 $10B 成交量，成熟运营项目不收。）, @Poly_Perps（Polymarket 官方永续合约产品，已开放 50x 交易，属成熟平台延伸，非极早期打新。）
- 404/失效 (1): @whalynxyz
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3117)：ufNext=1048, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
