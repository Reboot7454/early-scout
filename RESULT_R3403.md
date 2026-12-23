# RESULT R3403

- 时间：2026-12-24 01:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.76 -> 115.758 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2880 -> 2930 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=77 nonNft=76 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2926753)

## 新收录 (7 张)

- driftersrh｜Drifters｜@Driftersrh｜打新｜focus:false｜links.x=https://x.com/Driftersrh｜极早期项目官号（t=12-20、tw=13、fwing=5），官号自述 5,555 个像素 Drifters、白名单即将开放，仍可参与。
- yucatzorigins｜Yucatz Origins｜@YucatzOrigins｜打新｜focus:false｜links.x=https://x.com/YucatzOrigins｜极早期项目官号（t=12-19、tw=6、fwing=2），官号已开启 whitelist 并预告 OpenSea freemint。
- xukoproject｜XUKO｜@xukoproject｜打新｜focus:false｜links.x=https://x.com/xukoproject｜官号极早期（tw12/关注12），自有官网，Base上1,000枚像素建造者NFT且官号自宣Mint date soon，仍可参与。
- oclock-ink｜Oclock｜@Oclock_ink｜打新｜focus:false｜links.x=https://x.com/Oclock_ink｜极早期官号（tw=1、fol=4），官网明确「Burn OCLOCK, mint FREE, 512 weavers, Soon on @inkonchain」，官号预告 free mint，符合收录门槛。
- paintrot｜PAINT ROT｜@PaintRot_｜打新｜focus:false｜links.x=https://x.com/PaintRot_｜极早期官号（tw=2、fol=20），官号明确「3,000 rotten faces, FREE mint on OpenSea, soon」，符合官号预告 free mint 收录门槛。
- 3amclub｜3AM CLUB｜@3amclub_｜打新｜focus:false｜links.x=https://x.com/3amclub_｜Ink 链极早期 NFT 项目，官号自宣 whitelist open，并发布免费 mint 预告，官方渠道可参与；没有具体 mint 时间不影响收录。
- growyourmolt｜Molt｜@GrowYourMolt｜打新｜focus:false｜links.x=https://x.com/GrowYourMolt｜极早期 Solana/Bitcoin 双链像素蛾 NFT，官号已公布 Burn to Mint 机制并称 mint 临近，仍可参与。

## 观察 / 拒绝

- watch (1): @InferaPad（Solana 上 AI 推理/链上数据工具平台，官号仅发产品更新，无 mint、白名单、waitlist 等可参与动作，先列观察。）
- reject (26): @OwlLfg（个人 alpha caller/KOL 号，只发他人项目的 WL 表单与观察名单，非项目官号。）, @itsmepris0ner（个人交易员/KOL 号（Alpha Caller、NFT Collector），无项目发行。）, @pilldotdev（AI 智能体编排工具（基础设施类），官号 0 条推文，无 mint/白名单等任何参与动作。）, @AntiHerdtrader（个人交易员号，且推文推广的 App 已带 Solana 平台币合约，属已发币/老项目。）, @snappai_（体育赛事模拟/AI 下注辅助消费应用（a16z 系），非加密发行项目，无 mint 或代币参与路径。）, @uncensoredlab（AI 对话/研究工作区工具，官号只发功能上线进度，无代币或 mint 参与动作，属产品基建。）, @autobrik（个人研究者账号（建 @muroboticsai 的机器人学者），无项目代币或 mint 发行。）, @DAMM_Capital（量化DeFi机构，ARGt已上Morpho且引入RWA，产品成熟无新代币/mint，不属极早期可参与打新。）, @Auto_Router（AI模型路由工具，功能已上线并提供企业benchmark试点，属基础设施非打新，LayerZero自称未核验。）, @Testnetly（测试网指南聚合号，内容为每日测试网教程，非项目官号也不涉极早期首发，不予收录。）, @ZKGraph（跨链发射协议已在Solana与Starknet上线并发币，含8.13%供应锁至2028，非极早期新盘。）, @nadoHQ（Kraken团队打造的现货/永续/借贷交易所已在Ink上线并跑交易赛，属成熟平台非极早期。）, @flipithq（LitVM原生发射台已上线并运行400+代币、128个毕业，非仍可参与的极早期未开盘项目。）, @tydroHQ（Aave驱动的Ink借贷市场已上线且规模破10亿美元并接入Kraken Pro，属成熟协议非极早期。）, @DenariaFinance（Arbitrum上永续合约平台已上线并持续办Human vs AI交易赛，属成熟产品非极早期打新。）, @Peplord（PulseChain行情/资讯KOL号，非项目官号，无代币发行或mint线索，不收。）, @heypcbai（AI PCB 设计工具，属基础设施/工具类，非打新项目，无代币或 mint 预告。）, @CrusherHODL（PulseChain 生态 KOL/分析师个人号，非项目官号，无 mint 或发射预告。）, @AscensionOnHL（Elysium 生态募资上币项目，属 GO 盘/资金池模式，且非打新发射；按规则硬排除。）, @OndoPerps（Ondo 旗下永续合约交易平台，已上线运营，属成熟产品/基础设施，非极早期打新。）, @dr_pegger（PulseChain 生态个人分析师/KOL 号，非项目官号，无 mint 或发射预告。）, @InkNameService（Ink 链域名服务，已上线运营一周，属基础设施/成熟产品，非极早期打新。）, @ProprXYZ（Hyperliquid/Polymarket 自营交易平台，已运营且有营收，属成熟产品，非极早期打新。）, @VexicanHexican（PulseChain/HEX 生态个人 KOL 号，非项目官号，无 mint 或发射预告。）, @DeFiTriggs（这是 PulseChain 个人 KOL 号，只有行情和社区调侃内容，没有自有项目可以参与。）, @yourfriendSOMMI（这是个人宏观行情 KOL 号，有 12.8 万条推文，只有观点和行情内容，没有项目可以参与。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3404)：ufNext=2930, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
