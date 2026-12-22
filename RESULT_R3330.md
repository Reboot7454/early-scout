# RESULT R3330

- 时间：2026-12-22 12:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 106（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 3、Mentions 0 + 候选复核 68）
- GetXAPI: balance_total 119.159 -> 119.048 | spendUsdEst≈0.1040
- smartFollow: {"calls": 17, "newHits": 5, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2347 -> 2397 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=37 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2869108)

## 新收录 (11 张)

- pumplingapp｜Pumpling｜@pumplingapp｜台子/Meme｜focus:false｜links.x=https://x.com/pumplingapp｜极早期官号（tw=3）已上线AI agent发射台并发布产品预告，仍可参与
- torquetrade｜Torque｜@TorqueTrade_｜台子/Meme｜focus:false｜links.x=https://x.com/TorqueTrade_｜极早期官号，Base主网杠杆金库已上线，仍处早期可参与
- useharmoniq｜HARMONIQ｜@useharmoniq｜台子/Meme｜focus:false｜links.x=https://x.com/useharmoniq｜极早期官号（tw=6），Robinhood Chain上后量子证明发射台，代币刚上线
- brcappdotfun｜brcapp｜@brcappdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/brcappdotfun｜极早期官号（tw=8），pump.fun一键发射工具已上线，仍处早期可参与
- neoncapsule8｜Neon Capsule｜@neoncapsule8｜台子/Meme｜focus:false｜links.x=https://x.com/neoncapsule8｜Solana 上的角色币发射台，零上线费且 15 分钟对战机制新颖，12-21 刚上线仍处极早期、可直接参与。
- backstopcash｜Backstop｜@backstopcash｜台子/Meme｜focus:false｜links.x=https://x.com/backstopcash｜官号自述 12-19 新建且明示 CA 与官网将同帖发布，尚未开盘，属仍可参与的极早期发射台。
- cloakpad-io｜Cloakpad｜@Cloakpad_io｜台子/Meme｜focus:false｜links.x=https://x.com/Cloakpad_io｜Starknet 上的 memecoin 发射台，测试网已上线并公开招募测试者，12-19 新建仍处极早期、可直接参与。
- launchonunipad｜Unipad｜@LaunchonUnipad｜台子/Meme｜focus:false｜links.x=https://x.com/LaunchonUnipad｜官号自述 opening soon 并发布预告视频与机制，尚未开盘、仍可参与，但域名与合作声明风险极高。
- blockzerorun｜BlockZero｜@blockzerorun｜台子/Meme｜focus:false｜links.x=https://x.com/blockzerorun｜Solana 上的 PoW 代币发射台，官号多次发布 Coming soon 与机制演示，12-18 新建极早期、仍可参与。
- waveedotfun｜Wave｜@WaveeDotFun｜台子/Meme｜focus:false｜links.x=https://x.com/WaveeDotFun｜官号自述 Soon 并发布双模式预告，Raydium 支持的 Solana 发射台，12-19 新建仅 6 条推文，仍可参与。
- n0keyfun｜n0key (nOkey)｜@n0keyfun｜台子/Meme｜focus:false｜links.x=https://x.com/n0keyfun｜项目官号极早期（22 粉、6 fwing、仅 3 条推），12-21 明确预告次日登陆 Solana 主网、仍可参与，按新门槛（无具体钟点不影响）收录。

## 观察 / 拒绝

- watch (3): @inkprotocolamm（Ink L2 发射台已运行 94 次发射且 $INKY 已上线销毁，属已上线运营项目，无新增打新窗口。）, @bumbleworksxyz（配对市场发射台虽极早期（12-9 新建），但 $BUMBLE 已在 pump.fun 发币上线，无新增打新窗口，先列观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（28 粉、7 推、12-08 新建），Starknet 无许可 NFT 发射台已上主网且 Genesis 仍可铸造，符合极早期可参与收录；无具体钟点不影响。）
- reject (20): @Nodaltracesi（$NODAL 已于 12-21 上线 Robinhood Chain 并登上 DexScreener，属于已发币上线，且为基础设施，不是极早期仍可参与的窗口。）, @TryNineNet（$NINE 已在 flap 上线交易，属于已发币上线，现仅为产品更新期，不是极早期打新。）, @MiraiFi（$MIRAI 代币与 creator fee 分润已运行，属于已发币上线，不是极早期打新。）, @earendilworks（AI/agent 基础设施公司，仅公布 Pi Roam 公测 alpha 与种子轮，无代币发行，不属于打新。）, @appllamaio（AI 应用开发工具（MCP/Skill），无代币发行，属于基础设施，未形成打新机会。）, @SachinHMx（个人研究/KOL 号，内容为 DeFi 项目梳理，不是项目官方号，也无代币发行。）, @robin_linus（个人号（BitVM 作者），关注比特币扩容与隐私技术，并非项目官方打新号，并且无代币发行。）, @liameagen（个人号（ShieldedCSV 联创），发布研究/技术进展，非项目官方打新号，无代币发行。）, @therealyingtong（个人号，参与 idealgroup/ShieldedCSV 研究，非项目官方打新号，无代币发行。）, @zerosync_（比特币证明系统基础设施（ShieldedCSV/BitVM），老项目且无代币，并非极早期打新。）, @catchback_cards（实体卡牌拆包平台，已运营成熟并与Gate合作，非极早期打新）, @cultdot_fun（$CULT已正式上线，白名单已关闭，非仍可参与的极早期项目）, @deadstock_app（实体收藏卡拆包平台，公测已上线且运营成熟，非极早期打新）, @MattD18612280（个人号，非项目官方账号）, @TiltRips（实体卡牌拆包平台，已成熟运营，非极早期打新）, @UnderdogRips（实体卡牌拆包平台，已成熟运营，非极早期打新）, @ArenaClub（2022 年创建、8k 粉、3300+ 推文的成熟实体卡拆包平台，非极早期项目。）, @BlockRips（7400+ 推文、RIPS TGE 分配检查器早已上线的成熟拆卡平台，非极早期。）, @voutwallet（2023 年至今的成熟比特币 RGB 钱包与内建 Launchpad 产品线，属已上线老项目/钱包基础设施，非极早期打新机会。）, @TheInsumerModel（已运营一年的 x402 签名预言 API 基础设施（按次计费），非打新/发射台且无早期参与窗口，属基础设施不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3331)：ufNext=2397, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
