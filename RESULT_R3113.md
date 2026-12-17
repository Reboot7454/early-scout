# RESULT R3113

- 时间：2026-12-18 00:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 138.804 -> 138.647 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 13, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 848 -> 898 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=63 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=429, bytes=2920520)

## 新收录 (2 张)

- runnerdex｜Runner｜@RunnerDEX｜打新｜focus:false｜links.x=https://x.com/RunnerDEX｜Solana 全链上期权 DEX，Colosseum 获奖并开放私测 beta 报名，官号极早期且仍可参与。
- pixellifei1｜Pixel Life｜@PixelLifei1｜打新｜focus:false｜links.x=https://x.com/PixelLifei1｜极早期NFT项目官号，官网已上线并公布约一周后OpenSea开mint及白名单条款，仍可参与。

## 观察 / 拒绝

- watch (5): @VexiProtocol（期权协议处于白名单 beta，但无明确 mint/预售或代币发行预告，暂列观察。）, @supadex_（AI agent 交易聚合器，获 Hyperliquid 生态奖并称「stay tuned」，但无具体 mint/预售，暂列观察。）, @whalynxyz（官号0推文、3粉，仅bio自称Robinhood Chain链上分析，无任何预告或可参与动作，先观察。）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期Elysium生态AI agent swarm基础设施，官号活跃发布demo与开源SDK，仍处dry run可参与。）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期Robinhood Chain后量子NFT发射台，官号确认Genesis免费mint时间(12-18 13:30 UTC)，仍可参与。）
- reject (27): @DribbleFamily（$DRIBBLE 已发币上线并进入交易量榜，属已上线项目，非极早期可参与打新。）, @thijs（个人号，内容为 Epstein 文件还原等非加密项目，非项目官号。）, @GuillaumeLample（Mistral AI 联合创始人个人号，非加密打新项目官号。）, @Perfect（AI 视频生成公司融资新闻，非加密打新项目，且无代币/参与入口。）, @staycloakedxyz（隐私钱包/扩展已上线运营，属成熟产品，非极早期打新项目。）, @miracleinvxker（个人号，内容为个人吐槽与支付投诉，非项目官号。）, @freesystemslab（斯坦福研究实验室，发布 AI 政治经济学研究，非加密打新项目。）, @perptools（已上线运营的perp DEX（DEXTools官方），Season 2积分活动，非极早期打新。）, @crypto_ninjas（新闻/研究媒体号，非项目官号，无打新或可参与动作。）, @Stonkfolio_fi（已正式上线并公布CA的跨链组合平台，属已发币上线项目，非极早期。）, @Hansaonelysium（0推文、0粉丝、无bio无官网，无任何项目信息或预告。）, @extendedapp（已上线运营的perp DEX并已发XTEN代币，非极早期打新。）, @Dog_Planet_ERC（老项目(2021年)多代币游戏/NFT生态，已发币上线，非极早期。）, @pacifica_fi（Pacifica 是已上线 Arbitrum 的成熟永续 DEX，3.5 万粉丝并持续运营，非极早期新项目。）, @OndoPerps（Ondo Perps 依托 Ondo 技术的 24/7 股票永续平台，已上线运营且有 2.5 万粉丝，属老项目。）, @dYdX（dYdX 是知名成熟去中心化衍生品协议（v4/Chain），旧协议早已上线，非极早期。）, @edgeX_exchange（edgeX 是已上线运营的永续 DEX，5 万粉丝且持续发放 $EDGE 空投与活动，成熟平台非极早期。）, @tradeparagon（Paragon² 的 HYPE² 幂次永续已在 Hyperliquid 上线运行，属成熟衍生品台子，非极早期。）, @popdex_（PopDEX 已运行三个月、$120M+ 未平仓、$1B+ 日交易量并持续发奖，属成熟永续台子非极早期。）, @risextrade（RISEx 是 risechain 旗下已上线的现货/永续交易台，Galaxy 支持且运营多市场，成熟非极早期。）, @PhoenixTrade（Phoenix 是 Solana 上已运营的永续交易所，36K 粉丝且持续上线股票永续，成熟台子非极早期。）, @bulktrade（BULK 是已上线 24/7 交易的永续/宏观交易台，宏观数据播报与活动运营成熟，非极早期。）, @DecibelTrade（Decibel 是 Aptos 上已上线全链永续交易所，累计 $10B 交易量且 26K 粉丝，成熟非极早期。）, @Poly_Perps（Polymarket Perps 已上线运营并有成规模交易量，官号以行情与产品导流为主，非极早期、无 mint/预售/白名单可参与环节，不符合新收录两条门槛。）, @QFEX（QFEX 为 24/7 美股/商品永续交易台，已上线并持续做返现活动与线下聚会，团队成熟、非极早期，亦无 mint/预售/白名单开放。）, @Canborsa_DEX（Canborsa 已上线且官号宣布 $100M 永续交易量里程碑并办创作者与交易大赛，属成熟老项目，非极早期、无 mint/预售/白名单可参与。）, @MonacoTrading（Monaco 已上线并披露 $100M 交易量、开放 Telegram 与文档，属成熟永续/前沿市场交易台；虽有「Get ready」预告但无具体 mint/预售/白名单，且非极早期，不予收录。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3114)：ufNext=898, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
