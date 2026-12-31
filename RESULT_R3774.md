# RESULT R3774

- 时间：2026-12-31 23:34 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.354 -> 108.344 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2728 -> 2778 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=402, bytes=3009321)

## 新收录 (3 张)

- latchquantum｜Latch｜@latchquantum｜打新｜focus:false｜links.x=https://x.com/latchquantum｜X Layer 后量子签名/加密协议官号，极早期且已上线可参与，符合极早期官号收录。
- offbook-xlayer｜Offbook｜@offbook_xlayer｜打新｜focus:false｜links.x=https://x.com/offbook_xlayer｜X Layer 后量子 P2P 场外托管协议官号，极早期且已上线可参与，符合收录。
- inkbratsfun｜INKBRATS｜@inkbratsfun｜打新｜focus:false｜links.x=https://x.com/inkbratsfun｜官号明确FREE MINT+GTD白名单+Launchpad已上线，极早期且仍可参与。

## 观察 / 拒绝

- watch (3): @hootrgb（官号零推文，仅有简介定位，无任何预告或可参与信息。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号 confirmed 空投 Season 1 进行中（mid January 截止）、closed beta 可加入、TGE 定在 Q1 2027，仍可参与且未发币。）, @DohmFinance（官号自推债券周已于10/1关闭、主网未上线，当前无任何可参与窗口，暂列观察。）
- reject (28): @Leanboysol（已发币上线主网并有 CA，属已上线项目，非极早期打新。）, @L0STE_（个人 KOL 号，非项目官方号。）, @mdp_sec（个人漏洞赏金 KOL 号，非项目官方号。）, @Raedchen_（个人号，内容为内容系统/账号运营，非打新项目。）, @azgog（个人 KOL 号，内容为 Solana 新闻与 NFT 推广，非项目官号。）, @ZORI4354（Normies NFT 衍生个人 agent 号，非独立项目官号。）, @saputraaaa1q（个人漏洞赏金 KOL 号，非项目官方号。）, @MynerBtcMine（MBTC 已上 Raydium 主网交易并已在 CMC/DexScreener 收录，属已发币上线项目，不属于可参与的极早期项目。）, @Treggs6（个人账号，仅发表行业观点并推广 Seedplex 的 Launch to Seed，无代币发行或可参与时刻。）, @swarmiumio（AI Agent 编排基础设施，产品已 live 且运行于 dry run，无代币发行与 mint/空投入口，属基础设施类不收。）, @amiasmg（QED Investors 合伙人的个人号，属 VC 个人身份，非项目官方推特。）, @StarknetBro（Starknet 生态社区/梗图账号，无自有项目、代币或可参与发行。）, @ResatoshiRST（RST 已主网上线并在三家交易所交易，且已发生硬分叉升级，属已发币上线项目。）, @RadarDexHQ（Solana 代币筛查工具，官号明确声明无 token、无 CA，属工具型产品，非打新机会。）, @QEDInvestors（老牌风投机构官号，仅发行业研究报告，与打新无关。）, @bestinslotxyz（BRC20 维护方与 BISDEX 交易所项目，已成熟且无新发行，属老项目与基础设施。）, @StarkMoustache（$STACHE 已于10月在Starknet上线流通、175持有者，属已发币上线项目而非极早期可参与打新。）, @BOCCHI_GDL（日本偶像团体官号，与加密打新无关，推文全为巡演与周边。）, @Bakxys（LayerZero Labs CBO 个人号，且ZRO已上线，属个人号+老项目。）, @LayerZero_Labs（LayerZero Labs财库号，ZRO早已上线，属老项目官方号。）, @Ducatstable（主网已于12/16上线、金库与UNIT借贷可直接使用，属已上线产品非极早期。）, @pium__official（日本服饰品牌官号，推文为门店与新品发售，与加密无关。）, @blakecduncan（Alchemy工程师个人号，仅有技术讨论，非项目官号。）, @LoopScale（Solana成熟借贷协议，产品与代币均已上线，非极早期打新。）, @HalseyHuth（个人KOL号，内容为x402、AI代理和MCP的观察与转评，不发新项目预告，也不提供可参与的mint或预售。）, @PayBox（产品已在iOS、Android、Desktop和Web全面上线，属于成熟的基础设施应用，没有mint、预售或等待名单等早期参与入口。）, @kleffew94（个人账号，主要是转发和模型、代理接口观点，不发布任何项目发行或参与信息。）, @caleb_banister（LayerZero Labs联合创始人个人账号，长期以回复和转推为主，没有新项目或早期参与入口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3775)：ufNext=2778, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
