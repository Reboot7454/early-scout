# RESULT R3131

- 时间：2026-12-18 08:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 135.58 -> 135.426 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1748 -> 1798 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=74 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=434, bytes=2930889)

## 新收录 (2 张)

- proteustrade｜Proteus｜@proteustrade｜打新｜focus:false｜links.x=https://x.com/proteustrade｜项目官号建号次日即被 Discord alpha-1 捕获，有独立官网 proteus.trade，尚未发币也无开盘，故属可参与的极早期项目
- zunesdotfun｜Zunes Launchpad｜@zunesdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/zunesdotfun｜极早期 LayerZero EVM 发射台官号，发布预告视频，仍可参与

## 观察 / 拒绝

- watch (3): @nftsupply（账号由 Discord alpha-1 捕获，关注数极少，但无官网、无简介、无任何推文，无法判断项目形态，先列入观察，本轮不建卡）, @Yucagg（由 Discord alpha-1 捕获的极早期项目，官网 yuca.gg 已上线，但发的是黑客松数据分析（MEV Atlas），并非打新标的，暂列观察）, @WithPNL（账号由 Discord alpha-1 捕获，已有域名 withpnl.com，但简介空白、零推文，疑似 PnL 数据工具而非打新标的，暂列观察）
- reject (29): @RiolaAdri58499（中文个人号，发的是“新号别被封”的红包闲聊，与打新无关）, @clipsbyaditi（个人剪辑号，搬运播客访谈切片，不是项目官号，也没有打新线索）, @kboysen（个人 comms、公关顾问账号，内容是科技公司评论与生活吐槽，非项目号）, @griffinjack（这是个人投资人和早期基金合伙人的账号，发的是观点长文，不是项目官号）, @VieiraWarg（个人交易员账号，20 条全是转推，没有原创内容，也不是项目官号）, @jareddk（Anthropic 联合创始人个人号，发 AI 科研内容，与加密打新无关）, @DEFADE_（已上线运营的信号扫描工具，非极早期可参与打新项目）, @perptools（已上线永续 DEX，非极早期项目）, @pandorfsol（个人开发者号，非项目官号）, @Tokenized99（Pi 挖矿 KOL 号，非项目官号）, @crypto_ninjas（新闻媒体号，非项目官号）, @influencebyYe（个人 KOL 号，非项目官号）, @robtmb1（个人主播号，已发币 meme，非极早期）, @MynerBtcMining（已发币上线 Raydium，非极早期）, @ApyPulsePro（DeFi 收益数据媒体号，非项目官号）, @DogiDrc20（DOGI 是 2023 年已上线并发币的 Dogecoin DRC-20 老项目，有 1.1 万+ 持仓、DAO 治理与二级行情，非极早期可参与阶段。）, @Bcrypto00（个人喊单/开发者的 meme 推号（BabyCate 等），发的是 pump 合约地址与「DEX IS PAID」拉盘话术，无官方项目与极早期参与入口。）, @faceofsol（7.2 万推的个人 meme/KOL 号，虽有「COMING SOON」但对象是其个人网站 mihaopfps，非项目官号且无官方 mint/预售信息。）, @0rxbt（aixbt 生态已成熟项目成员号，主要转推并演示 @ubik_gold 工具，无极早期可参与的发行或预售。）, @dumbnamenumbers（EIP-8182 作者、0xFacet 联合创始人的研究性个人号，内容是隐私提案与 AMA，属基础设施研究，非极早期发行项目。）, @fiveoutofnine（知名 Solidity 开发者个人号，推文为生活与数字怀旧，无项目官方发行、mint 或预售动作。）, @punk4464（Nouns DAO 成员个人号，推文是 NFT/治理评论，且最近更新停在 5 月，非极早期可参与项目。）, @tarrence（Cartridge 联合创始人的成熟项目个人号，推文是日常与跨链体验，无极早期发行或 mint。）, @wighawag（个人号预告其自主世界游戏 Conquest「coming soon」，但属游戏方向且是开发者个人号，按规则游戏不收。）, @weretuna（个人游戏开发者号，内容是自制小游戏与玩笑站点，属游戏方向且无官方发行、mint 或预售。）, @peripheralist（个人开发者号，内容为 Juicebox 生态讨论与审计筹款，无新项目、无早期可参与的 mint/预售，不属于打新标的。）, @w1nt3r_eth（BasePaint 核心成员个人号，项目已运行多年属老项目，无新 mint/预售预告，不符合极早期新收录两条。）, @ponderware（Ponderware/codelawless 为已发行并在售的链上 NFT 老项目，近期仅有 Space 预告，非极早期可参与打新。）, @Hashlipsnft（HashLips 为艺术家/教育者，近期内容是 World of Dias 世界观更新与创作者聚会，无早期可参与 mint 或预售，且非项目发射官号。）
- 404/失效 (1): @0xacme
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3132)：ufNext=1798, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
