# RESULT R3860

- 时间：2027-01-02 18:33 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 133（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 99.618 -> 98.868 | spendUsdEst≈0.1290
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 794 -> 844 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=380, bytes=3001172)

## 新收录 (3 张)

- warexepf｜WAR.exe｜@WARexePF｜打新｜focus:false｜links.x=https://x.com/WARexePF｜极早期官号（tw=3、fwing=0）发布预告视频并已上线 pump.fun 合约，符合极早期官号预告收录。
- bootpcxyz｜Boot｜@BootpcXYZ｜台子/Meme｜focus:false｜links.x=https://x.com/BootpcXYZ｜极早期发射台官号（tw=6、fwing=3），官号自述 coming soon 且仍可参与
- playcrunchip｜Crunchip｜@playcrunchip｜挖矿｜focus:false｜links.x=https://x.com/playcrunchip｜项目官号于 12 月底新建、只有 13 条推文和 171 个粉丝，极早期；像素工厂挖 CRUNCHIP、每日产出每 30 天减半，官号预告 soon on X Layer、Next stop: mainnet，仍可参与。

## 观察 / 拒绝

- watch (2): @IdleDotFun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号（tw=5、fwing=3）发布预告视频，DePIN 带宽共享已在 Solana 主网上线，符合收录。）, @1417_Paradigma（账号以新闻、随笔为主，只发过一条自建 GIWA Sepolia 测试网 launchpad「Liberty」已上线，这是测试网产品、没有打新窗口，先列观察。）
- reject (29): @Spawneth（AI 游戏项目，按规则游戏类不收。）, @bigmeekkk_（NFT 合作/KOL 个人号，非项目官号，且非打新。）, @pronouncenectar（已发币上线（pump 合约）的老 meme 号，非极早期。）, @RONIN_MASTERLES（已发币上线的老项目（$RONIN），非极早期。）, @CreateMeAGame（AI 生成游戏平台，属游戏类，且已发币上线。）, @igmarinelli（个人号，非项目官号，且已发币上线。）, @topfloormoorf（个人号，内容为 meme 币喊单，非项目官号。）, @nocturneprivacy（隐私研究/基础设施项目，官号明确声明永不发币，非打新。）, @LayerZero_Labs（LayerZero 官方机构号，已发币上线，非极早期打新标的）, @sonsofsatoshi0（Ordinals NFT 系列已上线二级市场，非极早期可参与项目）, @D3lMundos（NFT 系列已发行并做 RWA 拍卖，属成熟项目非极早期）, @DogiDrc20（2023 年已公平铸造的 DRC20 老项目，非极早期）, @Klarheitfi（X Layer 上已上线运行的收益金库，KLAR 已发币，非极早期）, @Paryxdotfun（$PARYX 已上线交易，发射台已开盘，非极早期可参与）, @TheSuitedApes（NFT 系列与钱包已上线，属成熟项目非极早期）, @caissonone（X Layer 发射台已运行并完成多轮回购销毁，$ONE 已发币，非极早期）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号）, @arilitan（LayerZero 前高管个人号，近半年无原创，非项目官号，不收。）, @amiasmg（QED 投资人个人号，基本只转推金融科技内容，非项目官号。）, @QEDInvestors（老牌风投机构官号，仅发布行业报告与播客，不是打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号，不收。）, @blakecduncan（Alchemy 工程师个人号，仅以太坊与 AI 技术评论，非项目官号。）, @LoopScale（Solana 上已上线的订单簿借贷协议，规模成熟、非极早期打新。）, @HalseyHuth（Moonpay/PayBox 团队成员个人号，非项目官号。）, @PayBox（AI Agent 钱包产品，已上线且成熟，有 4.5 万粉丝、57 万用户，不是极早期打新。）, @omniriskio（AI 加密风险情报工具，2026-03 创建、6 月后停更，无发行或任何可参与活动，非极早期打新。）, @ryanzarick（LayerZero Labs 联创兼 CTO 个人号，谈论的 Zero/ATLAS 均已上线，属个人号+老项目，无早期打新窗口。）, @OrdDropz（Bitcoin Ordinals 发射台，2025-11 已运营一年多为老项目，近 21 条仅 1 条原创且为推荐他人拍卖，官号无自身新预告或可参与 mint。）, @SteakhouseFi（2022 年成立的机构级稳定币收益与金库基础设施，属老项目/DeFi 收益工具，无打新或早期参与入口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3861)：ufNext=844, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
