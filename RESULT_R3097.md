# RESULT R3097

- 时间：2026-12-17 15:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 141.841 -> 141.682 | spendUsdEst≈0.1440
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 48 -> 98 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=73 nonNft=73 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=436, bytes=2925146)

## 新收录 (4 张)

- tapfunlive｜TapFun Live｜@TapFunLive｜台子/Meme｜focus:false｜links.x=https://x.com/TapFunLive｜BNB Chain 上的极早期街机风发射台，官号发「Opening soon」并通过 @flapdotsh 审计，仍可参与，符合极早期发射台收录门槛。
- memedevai｜MemeDevAI｜@MemeDevAI｜台子/Meme｜focus:false｜links.x=https://x.com/MemeDevAI｜官号连续多帖预告 1 月 21 日正式启动，明确公开 dev 钱包与公平发射规则，属极早期且仍可参与。
- inkfndhq｜INK Foundation｜@inkfndhq｜打新｜focus:false｜links.x=https://x.com/inkfndhq｜官方基金会账号发布 $INK 2027 预览并预告 Q1 2027 上线，属官号自述的早期代币发行预告（无具体钟点不构成不收录理由）。
- qbbamint｜QBBA APE CLUB｜@QBBAmint｜台子/Meme｜focus:false｜links.x=https://x.com/QBBAmint｜官号预告 BNB Chain 发射台 QBBA Launchpad 即将上线，属极早期且可参与的发射台项目。

## 观察 / 拒绝

- watch (3): @TactordAgents（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号（tw=3、fwing=4、创建仅 1 天），有独立官网、项目定位与预告视频，官方明言即将接入 Robinhood，按极早期官号预告必收。）, @smolemaru（艺术家个人号披露 @PrimordiaInk 全链生命 NFT（2,500 世界，起始日 TBA）属早期 alpha，但本项目官号为 @PrimordiaInk，待其自身发声后再建卡。）, @MuseByMonday（Phäros 创始人个人号披露 SZN ONE 将尽可能全链化，但项目官号为 @projpharos，须由官号自身发布预告后再建卡，故列观察。）
- reject (27): @runlayer（企业级 AI 控制层公司刚完成 9000 万美元 B 轮，只有招聘与融资宣传，无任何代币、mint 或可参与入口，属于基础设施类不可打新标的。）, @kalaminus（账号零推文、简介仅为「mir nicht」，2023 年注册却无任何项目信息或官号预告，无法验证为可参与极早期项目。）, @MrYozou（个人 KOL 号，只转发评论 $Envar、$Stax、$ltns、$Zolva 等他人代币，非自身项目官号。）, @4rdiansyahh（Web3 KOL 与接单推广号，内容为流动性池教学视频，明确「paid promotions DMs open」，非项目官号。）, @EvilPanda（Meteora DLMM 流动性个人交易员账号，内容为行情复盘、DCA 心态与自家机器人，非项目官号也无发售行为。）, @gostealth_sh（$STEALTH 已发币并在 PancakeSwap 上交易、买回销毁机制已在运行，打新窗口已过；隐私终端与 perp 虽在建但已不属极早期可参与，按「已发币上线不收」处理。）, @perptools（DEXTools 官方永续 DEX，已上线运营并进入 Season 2，非极早期项目。）, @crypto_ninjas（新闻资讯媒体号，仅做行情与标准科普报道，无自有发行或可参与打新动作。）, @HBARSoot（$SOOT 为上线两年、mint 已结束的存量 memecoin，非极早期且无新参与机会。）, @extendedapp（Perp DEX 已上线，$XTEN 已发放并执行回购销毁与质押，属成熟项目。）, @XRPDemons（XRPL NFT 已发行，时间线多为第三方项目推广贴，非自有极早期打新动作。）, @pacifica_fi（Pacifica 永续 DEX 已上线并登陆 Arbitrum，做活动与日签抽奖，属成熟项目。）, @OndoPerps（Ondo 旗下永续合约平台已上线并有百亿级成交与 Season 奖励结算，属成熟产品。）, @dYdX（老牌成熟永续协议，v4 已运行多年并进入 Arcus 转型，无早期打新或可参与窗口。）, @edgeX_exchange（已上线永续 DEX，EDGE 持币者空投已发放，仅剩复制交易等活动，非极早期可参与。）, @tradeparagon（Paragon² 已在 Hyperliquid 上线多组市场（power perps、国债等），属成熟运行平台，非极早期。）, @popdex_（PopDEX 已运行三个月、成交超十亿美元、位列 DefiLlama 第九，成熟运营非极早期。）, @risextrade（RISEx 由 Rise Chain 支持，已上线大量多资产永续并有积分体系，属成熟项目。）, @PhoenixTrade（Solana 链上老牌永续交易所，已上线 100+ 资产，无早期可参与窗口。）, @bulktrade（BULK 已上线 24/7 多市场交易，属成熟永续平台，非极早期。）, @DecibelTrade（Decibel 已上线 Aptos 主网、十个月成交百亿美元，处成熟运营，非极早期。）, @Poly_Perps（Polymarket 官方永续产品，已上线运营并持续挂出市场，非早期新项目。）, @QFEX（QFEX 已上线 24/7 永续交易并持续做返还活动，属成熟平台，非极早期。）, @Canborsa_DEX（Canton 上的成熟永续 DEX，交易量已破 1 亿美元且代币/积分活动在跑，属已上线老项目，非极早期可参与打新，官号也无新开盘预告。）, @MonacoTrading（前沿市场永续平台，主网与文档早已上线、累计交易量 1 亿美元，属成熟产品；官号「Get ready」仅指新市场创建功能，不是 mint/预售类极早期机会。）, @ekidenfi（Canton 上机构级永续，V2 已上线、trUSD 等抵押品与 XP 体系运转中，属已上线项目；「coming soon to your phone」是移动端预告，非代币发行或可参与的极早期打新。）, @Hertzflow_xyz（主网已上线、测试网逐步关停并完成三季激励，累计测试量 $4.6B、用户 21.9 万，属已上线成熟项目；后续仅「关注下一步」，无官方确认的 mint/开盘。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3098)：ufNext=98, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
