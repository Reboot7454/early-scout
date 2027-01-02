# RESULT R3869

- 时间：2027-01-02 23:33 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 92.313 -> 91.391 | spendUsdEst≈0.1430
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1244 -> 1294 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=396, bytes=3025212)

## 新收录 (1 张)

- relicsrascals｜Relic Rascals｜@relicsrascals｜打新｜focus:false｜links.x=https://x.com/relicsrascals｜官方新号 bio 自行预告 Coming soon to Ink，1,012 只石守卫含 17 个 1/1，尚未 mint 仍可参与。

## 观察 / 拒绝

- watch (1): @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 首个后量子 NFT 市场/发射台官号，极早期（30 条推、1 个 follow 其互关）且仍在推进创作者发行，仍可参与。）
- reject (32): @olxlekan（WL 抽奖型个人 KOL 号，代其他项目发 GTD/白名单活动，非项目官号。）, @Fw_Credox（个人 NFT 玩家/大使号，内容为 GM、抽奖与互动，非项目官号。）, @0xwindy7（个人 KOL 生活向账号，内容为日常/情绪与工具安利，非项目官号。）, @jiaodu668（热点/概念挖掘型内容号（抖音、X 热梗→代币点子的讨论），无自有项目与可参与入口。）, @Dylanbtc1（个人行情/时评 KOL 号，内容为行业吐槽、C2C 经验与杂谈，非项目官号。）, @MintsOnchain（社区/抽奖聚合号，内容全为「合作公告 + Discord 抽奖」，无自有发币/发行计划。）, @justpeaceguyeth（$PEACE 已发币上线并在 Dexscreener 挂盘，属已上线老 meme，不再收录。）, @you（非加密项目号（2007 年老号，发布人生感悟式互动提问），无打新或发行线索。）, @OfficeGreenpi（Pi 生态电商测试网项目，非打新/发射台，且已长期运营）, @Aria_sarl（AI 模型 API/云算力平台，已发币上线，非极早期打新）, @ZKProofport（ZK 隐私基础设施项目，非打新/发射台，无代币发行）, @DogiDrc20（已发币上线多年的 DRC20 老项目，非极早期）, @interlinkAg（大使个人号，非项目官方号，且为已运行挖矿项目）, @pionagent（钱包声誉分析工具，非打新/发射台，无代币发行）, @luciaprotocol（营销基础设施项目，已发币并运行空投，非极早期打新）, @TollyLabs（Bitcoin RGB 交易/发射台已上线 signet，非极早期且非新发行）, @patientzero_sol（已发币上线并运行传播机制的 meme 代币，非极早期）, @SimiWallet（钱包产品，非打新/发射台，仅预告 waitlist 但非发行标的）, @Spawneth（AI 游戏项目，按规则游戏类不收。）, @eidoschain（L1 基础设施项目，按规则基础设施不收。）, @xboundai（开源 AI agent 工具，属基础设施/工具类，不收。）, @CoinbellAI（AI 行情分析/预测工具，非打新项目。）, @pac_computer（个人 AI 云电脑产品，属基础设施/工具类，不收。）, @93bitmap（TapeOut 生态 KOL/开发者个人号，非项目官号。）, @xiaozhanyangx（TapeOut 社区开发者个人号，非项目官号。）, @web3kexin（TapeOut 社区个人 KOL 号，非项目官号。）, @susanryanlin（个人生活/读书分享号，与加密打新无关。）, @xing8047（TapeOut 社区个人号，仅转发，非项目官号。）, @blueshirt66（官号零原创推文、0 关注，仅 1 条转发，无项目定位、官网或任何预告，无法判断为打新项目。）, @DennisFurrer（个人 builder 号推广自家 Atlas Arena（PvP 永续合约），属 perp DEX 类，按规则 perpme/branchpoint/outrive 类永续项目硬排除，非极早期打新。）, @bingprog（个人 KOL/写手号，只发 TapeOut 文化长文与心得，非项目官号、无自身代币或 mint 预告，个人号不收。）, @zakk_okx（OKX 高管/官方人物号，宣传 OKX Wallet、X Layer 等已上线基础设施，属大机构老项目，非极早期可参与打新。）
- 404/失效 (2): @RatesExchange, @Algogun_fun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3870)：ufNext=1294, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
