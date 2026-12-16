# RESULT R3079

- 时间：2026-12-17 06:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 159（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 145.35 -> 145.179 | spendUsdEst≈0.1570
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2265 -> 2315 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=80 nonNft=77 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2886675)

## 新收录 (1 张)

- fermitrade｜Fermi Trade｜@FermiTrade｜挖矿｜focus:false｜links.x=https://x.com/FermiTrade｜Fermi 是 Solana 上的永续 DEX，官方推特很早期（仅 89 条推文、11 关注），已官宣 Season-1 积分与约 20% 代币空投份额，且积分与 LP 金库仍可参与，符合「极早期、仍可参与」的两条要求。

## 观察 / 拒绝

- watch (2): @tradetheflow_（个人号，但提到Caracal DEX即将上线（nearly ready），非官号且无具体时间，列观察）, @samuel_vvvv（个人号推广Genius.fun，无官号确认的mint/预售预告，列观察）
- reject (31): @swissjack888（个人号，时间线全为转推无官号原创，无项目预告）, @KambingBasih（个人LP交易日志号，无项目/发射台/代币首发，非打新对象）, @mmmeijiii（个人KOL/大使号，无项目官号或打新预告）, @RayLiuApeHK（个人号，内容为推荐链接与空投领取，无项目官号预告）, @Ape1926（个人NFT收藏者号，无项目官号或打新预告）, @stefan_contiero（艺术家个人号，作品已在Art Blocks上线，非极早期打新）, @JanRobertLeegte（艺术家个人号，无打新/发射台预告）, @johnzettler（Kraken产品负责人个人号，推广已上线产品，非极早期打新）, @SpiderPool_com（2014年创建的老牌BTC矿池，已宣布与NYSE:OTAI SPAC合并，属成熟基础设施而非早期打新。）, @crypto_ninjas（加密新闻科普媒体号（7.7万推文），纯资讯解读，非项目官方且非早期。）, @extendedapp（Perp DEX已上线且XTEN已发币并回购销毁，属已发行成熟平台。）, @pacifica_fi（Perp DEX已在Arbitrum正式上线并开放交易，属已上线交易台。）, @OndoPerps（Ondo支持的股票/商品永续平台已上线运营，Season 2进行中，非早期。）, @dYdX（成熟去中心化永续协议官方号，社区治理运行多年，绝非早期。）, @edgeX_exchange（永续交易平台已上线并完成$EDGE空投分发，进入活动运营期。）, @tradeparagon（基于Hyperliquid的宏观/股票永续台子已运行多时，正在下线结算旧标的，非早期。）, @popdex_（永续DEX已上线三个月，成交量与奖励发放规模大，进入成熟运营期。）, @papertrade_xyz（Hyperliquid上的链上永续交易台，主网交易正待开放，属交易基础设施而非代币打新。）, @risextrade（RISEx 已在 risechain 主网稳定运行，积分发放到第21周、单一活动周成交 $2.71B，属已上线成熟永续平台而非极早期可参与项目，不收。）, @PhoenixTrade（Phoenix 是 Solana 上已上线运营的永续交易所，上线 100+ 资产并在做年末送礼活动，属成熟产品不是极早期打新。）, @plether_fi（Plether 主网费用分成已上线、Immunefi 审计完成并开始赔付，已是运行中的美元指数永续 DEX，不属于仍可参与的极早期打新。）, @bulktrade（BULK 已上线多资产永续并公布做市 OLP 池，唯一新动作是周五上线原油基准，属日常上新而非极早期打新/预售。）, @DecibelTrade（Decibel 累计成交已达 $10B 并上线 BTC/APT 抵押借贷，是在 Aptos 上稳定运行的全链上交易所，远非极早期项目。）, @Poly_Perps（Poly_Perps 是 Polymarket 已上线的永续产品线，正持续推送私募/算力 perp 行情，属成熟品牌已运行产品，无极早期参与窗口。）, @QFEX（QFEX 已是 24/7 运行的股票/指数/商品永续交易所，本期仅新增 $APP 标的并做亏损返还活动，非极早期打新。）, @perptools（PERPTools 是 DEXTools 官方永续且已上线 LayerZero ATLAS、开启 Season 2 积分，属成熟平台运营，不是极早期可参与项目。）, @Canborsa_DEX（Canborsa 已在 Canton 网络累计 $100M 永续成交并做创作者激励与节日赛，属已上线成熟 DEX，非极早期打新。）, @MonacoTrading（0xMonaco 已披露 $100M 累计成交并开放文档与 Telegram 社区，是运行中的前沿市场 perp 平台，非极早期打新/预售。）, @ekidenfi（Ekiden 已在 Canton 主网上线 V2 并正常运营，其 XP 积分只是既存产品内的积累，无新代币发射或空投的官方确认，不属于极早期、仍可参与的打新机会。）, @Hertzflow_xyz（HertzFlow 已完成 Seasons 1–3 并上线股票与永续交易主网，属于运营中的成熟平台；Genesis Vault 绑定只是既存积分活动，不构成极早期打新机会。）, @repponet（Reppo 已在 Base 发币上线并持续回购销毁，推理产品已商业化（$381K ARR），属已发币的运营中老项目，不是极早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3080)：ufNext=2315, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
