# RESULT R3450

- 时间：2026-12-25 02:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.993 -> 114.993 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2113 -> 2163 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=423, bytes=2986459)

## 新收录 (5 张)

- bubbletrade-io｜bubbletrade.casino｜@bubbletrade_io｜台子/Meme｜focus:false｜links.x=https://x.com/bubbletrade_io｜Elysium 上抗捆绑发射台，官号刚发布预告且仍可参与，属极早期打新。
- frackstudio｜Fracks｜@FrackStudio｜打新｜focus:false｜links.x=https://x.com/FrackStudio｜Ink 上艺术科技工作室，官号仅1条推文发 Coming soon 预告，极早期。
- squinkgents｜Squinkgents｜@Squinkgents｜打新｜focus:false｜links.x=https://x.com/Squinkgents｜Ink 上 6666 个 NFT 项目，官网称 OpenSea 公开 mint，极早期仍可参与。
- generanetwork｜Genera Network｜@GeneraNetwork｜打新｜focus:false｜links.x=https://x.com/GeneraNetwork｜AI 自主经济网络，官号宣布 waitlist 开放、testnet 前极早期，仍可参与。
- xrplmind｜xrplmind (XMIN)｜@xrplmind｜打新｜focus:false｜links.x=https://x.com/xrplmind｜官号自建极早期项目，明确发布 whitelist open 与 coming soon，XRPL 铭文 AI agent 铸造仍可参与，无具体钟点不影响收录。

## 观察 / 拒绝

- watch (0): 无
- reject (29): @RektInk（Ink 上首个 NFT 项目，已发币上线且为老项目，非极早期打新。）, @PlayInkfront（Ink 上链上策略游戏，属游戏类，按规则不收。）, @inkfast_trade（Ink 上交易市场，已发币 $IFA 上线，非极早期打新。）, @inkgentic（Ink 上 Agentic 金融基础设施，已上线主网，属基础设施类不收。）, @deepenfi（Ink 上流动性协议，已发币 $DEEPEN 上线交易，非极早期打新。）, @Everything_Alt（加密内容创作者/KOL 号，非项目官号，按规则不收。）, @amiasmg（QED 合伙人个人号，转发为主，谈 fintech/VC 观点，非项目官号。）, @MynerBtcMine（代币 MBTC 已在 Solana/Raydium 上线交易，属已发币项目，且为买币喊单式营销。）, @QEDInvestors（QED 风投机构官号，内容为 fintech 报告与 IPO 观点，非打新项目。）, @EtchytheAlpaca（Etchy 发射台吉祥物 memecoin，10 月已上线，现为持续喊单持币，非极早期。）, @DogiDrc20（DOGI 为 2023 年 3 月首个 DRC20，老项目已上线流通，现为行情与社区运营。）, @zodl_app（Zcash 官方开发团队出品的成熟手机钱包，已发布 3.24 版本，属基础设施老项目。）, @Bakxys（LayerZero Labs CBO 个人号，内容为公司/ATLAS 观点与转发，非项目官号。）, @LayerZero_Labs（LayerZero 官方机构号，内容为用金库买入 ZRO 的公告，属老牌基础设施。）, @blakecduncan（Alchemy 工程师个人号，讨论智能账户与以太坊升级，非项目官号。）, @kaepora（密码学者个人账号，讨论密码学/Zcash 审计，非项目官号且无打新动作。）, @LoopScale（已上线多时的 Solana 借贷协议（SMB 金库等成熟产品），非极早期、无仍可参与的 mint。）, @HalseyHuth（个人账号（Moonpay/Paybox 成员），主要转 KOL 内容，本身非项目官号。）, @commonwarexyz（区块链基础设施（密码学/共识组件库），属排除类别且推文仅贴链接，无打新动作。）, @PayBox（已有 4.5 万粉丝的成熟产品（iOS/Android/Web 多端上线），非极早期且无 mint/预售。）, @kleffew94（个人账号（x402 联合作者、前 Coinbase/Replit），分享观点与个人投资，非项目官号。）, @caleb_banister（LayerZero 联创个人号，推文为碎片化短句与转推，非项目官号且无新项目动作。）, @Dialectic_Group（加密风投机构账号，DeFi Bench 为已上线演示，无打新或早期可参与入口。）, @arilitan（个人账号（前 LayerZero COO、前 The Athletic CPO），原创极少且为用户转发，无项目预告。）, @hryhorii77（个人创业者账号推广已上线的 afterbook（Base 代币化股票借货），无 mint/预售与早期入场口。）, @PairSync（美股与加密永续配对交易数据 API，已长期运营，无代币发行、mint 或白名单等可参与环节。）, @omniriskio（AI 加密风险情报分析号，推文为观点型内容营销，无代币发行或可参与窗口。）, @RGBMap_（RGB 资产开放声明与注册协议，属基础设施类；无 mint、白名单或公开发行，按门槛不收。）, @kaleidoswap（RGB/Bitcoin Layers 跨层兑换工具，浏览器扩展 1.0 已开源上线，属已落地基础设施而非极早期打新。）
- 404/失效 (2): @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3451)：ufNext=2163, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
