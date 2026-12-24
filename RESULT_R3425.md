# RESULT R3425

- 时间：2026-12-24 12:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 115.468 -> 115.468 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 863 -> 913 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=55 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2938124)

## 新收录 (5 张)

- grid-compute｜Grid｜@Grid_Compute｜打新｜focus:false｜links.x=https://x.com/Grid_Compute｜极早期官号(tw=2/fwing=0)有独立官网与明确去中心化算力定位，首条 Introducing 视频/图文预告浏览 3000+，按极早期官号预告收录。
- thekrakenonink｜Kraken｜@thekrakenonink｜打新｜focus:false｜links.x=https://x.com/thekrakenonink｜极早期官号(tw=1/创建 2026-11-25)有官网并明写「Soon on @inkonchain」，Discord #alpha-1 捕获，按极早期官号预告收录。
- inkwell-trading｜Inkwell｜@Inkwell_trading｜台子/Meme｜focus:false｜links.x=https://x.com/Inkwell_trading｜创建于 2026-12-23 的全新官号、定位 Ink 链交易终端且 Discord #alpha-1 捕获，属仍可参与的极早期项目。
- zeevcoin｜Zeevcoin｜@zeevcoin｜挖矿｜focus:false｜links.x=https://x.com/zeevcoin｜极早期 PoW 后量子链，官号预告 2027-03-01 genesis，仍可参与挖矿
- mistcash｜MIST.cash｜@_mistcash｜打新｜focus:false｜links.x=https://x.com/_mistcash｜官方号，项目极早期且仍可参与：STARK/Stwo 后量子隐私支付，Sepolia 测试网已上线可立即试用。

## 观察 / 拒绝

- watch (1): @brokonbitcoin（自称比特币上的超级智能，但推文全是比特币论坛史长篇叙事，无任一代币、mint 或参与入口预告。）
- reject (26): @Official_Axil（RWA 收益金库 Axil Pot 已上线 Binance Wallet，属已运营 DeFi 收益产品并办创作大赛，无新发行或可参与打新窗口。）, @Lizardcoin_ETH（$LIZ 已在以太坊发币交易并烧币、重复提交 CMC/CoinGecko 收录申请，属已上线老持仓项目。）, @lockstep_eth（已运营产品：基于 Derive 期权对冲的资金费率金库已在推广使用，属成熟 DeFi 策略台而非打新。）, @AzzleAI（代币已在 Base 上线并单小时 +670%，项目转为上市公司式公告营销，属已发币上线项目。）, @max_romana（个人 YouTube AI 视频创作者，简介明确写 NO cryptos，与加密打新无关。）, @Mazrul8（2012 年老号个人喊单刷币，仅喊某个已流通代币，无项目官号属性与新发行信息。）, @maestrobots（成熟多链交易机器人，已上线多链，非极早期打新项目）, @Testnetly（测试网聚合媒体/工具号，非项目官号，不收）, @DragonXchain（已上线 PoW 隐私币，老项目，非极早期）, @unseendotmoney（已发币上线并运行多市场，非极早期）, @pocketcoded（吉祥物/个人号，非项目官号）, @SOCKETProtocol（成熟跨链路由基础设施，老项目，非极早期）, @mayan（成熟跨链桥项目，老项目，非极早期）, @TacBuild（已上线主网并发生桥安全事件，老项目，非极早期）, @misaENFP（OKX 品牌经理/KOL 个人号，非项目官号）, @zakk_okx（OKX Wallet/X Layer 负责人个人号，发产品动态，非独立极早期项目。）, @hetzerLin（AI 视频/剪辑 KOL 个人号，参与者社群的日常内容，无新项目。）, @nodemonkes（2023 年比特币 Ordinals 老项目，已上线交易，非极早期。）, @PledgyLive（已主网上线并公布 $PLEDGY 合约地址，1 小时窗口已于 12-23 结束，不再是极早期可参与阶段。）, @Cokobar（尼日利亚线下演出活动主办方，与加密打新无关。）, @ray_mingyuan（中文 KOL 个人号，讨论 Ordinals 与行情，非项目官号。）, @Mrl_Ling（实体手办/周边预售个人店铺号，非加密项目。）, @LUIZ000100k（葡语个人交易号，晒 meme 币与生活，非项目官号。）, @EShoreSpaceflt（航天爱好者/博主，发 Neutron 着陆小游戏，非加密项目。）, @nodemonkesbot（仅为 NodeMonkes 销售播报机器人，项目 2023 年已上线的比特币 Ordinals 老合集，非极早期新打新）, @bitcoin2themars（个人 KOL 号（火星人Ryan），多转述与喊单 TapeOutWorld，非项目官方、非极早期可参与发行）
- 404/失效 (2): @https, @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3426)：ufNext=913, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
