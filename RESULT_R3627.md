# RESULT R3627

- 时间：2026-12-28 20:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.573 -> 111.563 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1612 -> 1662 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3047699)

## 新收录 (2 张)

- voiddotrent｜Void.rent｜@Voiddotrent｜打新｜focus:false｜links.x=https://x.com/Voiddotrent｜极早期项目官号（仅 3 条推文）发布「VOID IN，仅一次机会」高热度预告并开启官网，窗口在当日结束、仍可赶末班，符合新收录两条要求。
- btcterminal｜BTC Terminal｜@BTCTerminal_｜台子/Meme｜focus:false｜links.x=https://x.com/BTCTerminal_｜官号同日密集发布并首次公开 pump 后缀 CA「CA added to web soon」，属极早期、仍可参与的新币首发，按新收录门槛予以收录。

## 观察 / 拒绝

- watch (6): @Glen_Ignix（偏创始人个人观点号，仅泛提 Ignix「数款新品即将 ship」，未见 mint、候补或参与入口，暂列观察。）, @autarksxyz（官号零推文、仅 17 关注，虽有独立官网与「以太坊链上 AI 代码艺术」定位，但无任何 mint/白名单或参与信号，暂列观察。）, @SingulantChain（主体为 AI Agent 安全层基础设施，.ai4 名称铸造是长期开放的命名 NFT，并非极早期首发打新窗口。）, @AfterkeyVault（Ink 上极早期继承金库产品已上主网、官号真实在建设，但无代币、无 mint 与激励入口，暂不入卡。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期模块化代币发射台，官号自宣测试网全开、可直接创建并交易代币，仍可参与。）, @OpalDeskApp（Solana 私密报价成交工具，官号仍极早期，目前仅 Devnet，无代币/mint，观察主网与代币）
- reject (26): @Onchainhuntz（自称 NFT 收藏/Alpha 猎人的第三方赠奖号，发的是合作项目 GTD/WL 抽奖（如 Hijabi Lady），并非项目自有官方账号的发行主体。）, @SHGFees（2021 年即存在的老牌 NFT 收藏/粉丝号，转推与点评 LT3 等成熟藏品，非新项目官方发行账号。）, @kryptochay（2014 年老 NFT 投资者个人号，正在做第三方（Suited Apes/Miami Nights）免费 mint 抽奖，非项目自有官号首发。）, @perpimons（已发币（pump 合约地址）且产品与实盘交易均已上线，属已发币上线项目，不符合极早期先建新卡条件。）, @nicholasjgannon（Google DeepMind 研究员的个人技术评论号，内容为 AI/具身智能话题，与打新发行无关。）, @0xRajeev（以太坊安全专家 Rajeev 的个人账号，发布安全观点与转发，非项目官号且无打新参与机制。）, @tD_0101（自称「monkey quant」的个人链上侦探号，只发批判性分析与调侃内容，不是任何项目的官方账号。）, @UnobservedHQ（隐私币链上数据与安全新闻播报号，无自有项目、无 mint/预售，不属打新标的。）, @Oringold_（MEME/CAS20 科普解读型 KOL，仅发观点和 Meme 地址，无自有项目与可参与入口。）, @BruceBlue（TapeOut 生态社区基金会个人号，已长期覆盖，无新 mint 或开盘窗口。）, @ethnimbus（以太坊客户端基础设施团队官号，2019 年老项目，仅发版本发布公告。）, @extendedapp（Perp DEX 已发币上线，XTEN 空投签名窗口与回购销毁均在推进，属已上线项目。）, @Jackie1101081（TapeOut 生态个人开发者与 KOL，内容为 AI 游戏/创作点评，无自有 mint 或开盘。）, @TapeOut_X（TapeOut 生态官推，已在雷达长期覆盖，内容为生态宣传与投票，无新 mint 或开盘窗口。）, @miningchamp（2017 年老号，PoW 矿池数据聚合工具；不是代币发行，属基础设施不收）, @tickerspring（其代币已上线，为 Robinhood Chain 生息协议，非极早期打新）, @xiaozhanyangx（TapeOut 生态个人开发者/KOL 账号，非项目官方号）, @cbspears（Blockspace 媒体人/播客个人号，非项目官方发行号）, @longbowlend（Robinhood Chain 借贷协议已上线运行，无代币/mint，非极早期打新）, @bitcoin2themars（个人 KOL 号，TapeOut/BEM 生态支持者，非项目官方发行号）, @spongemochi（TapeOut 生态个人开发者号，非项目官方号）, @pairdotfund（多池发射台的官方主代币已在 Robinhood Chain 上线，属已发币项目，非极早期）, @zakk_okx（OKX 官方团队个人号，推动 X Layer/OKX Wallet，非独立早期打新项目）, @_itzsammy（原创仅 4 条全是医保、税收等政治吐槽，与加密项目无关，无官号预告或打新信息。）, @maksimmoon（个人号，DOGE MOON 游戏已在 DogeOS Chikyū 测试网上线，属已上线游戏且非新开盘，非本轮打新标的。）, @UtamitaMemories（VOCALOID 翻唱投稿活动官方号，属日本线上文化活动，与加密、打新无关，无 mint/预售。）
- 404/失效 (2): @mountkoya_, @Pq402dev
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3628)：ufNext=1662, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
