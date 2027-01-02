# RESULT R3867

- 时间：2027-01-02 22:20 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 94.09 -> 93.363 | spendUsdEst≈0.1410
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1144 -> 1194 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=31 nonNft=29 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=395, bytes=3024052)

## 新收录 (3 张)

- setova-xyz｜Setova｜@setova_xyz｜台子/Meme｜focus:false｜links.x=https://x.com/setova_xyz｜官号极早期（15粉/2026-11建号）且 Launchpad 已开放可自建代币启动，两条均满足
- grokcade｜Grokcade｜@Grokcade｜台子/Meme｜focus:false｜links.x=https://x.com/Grokcade｜项目官号自身，Solana 上 Grok 游戏发射台，创建于 01-02 极早期、仍可建游戏发币参与，属极早期发射台。
- calleditgame｜Called It｜@CalledItgame｜打新｜focus:false｜links.x=https://x.com/CalledItgame｜项目官号，预测产品等待名单开放（Join the Waitlist），仍可参与，属极早期。

## 观察 / 拒绝

- watch (7): @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号 2026-12-06 新建，1/2 官宣 X Layer 上首个后量子 NFT 市场上线、1,111 只企鹅免费 mint 且官方代付 gas，仍可参与。）, @ZKProofport（官号原创且极早期，但仅做 GIWA 隐私 ZK 基建，暂无可参与的铸造/发行入口）, @OfficeGreenpi（Pi 生态本地市场测试网活动，仅测试币参与，非代币发行）, @TollyLabs（BTC RGB 打新台仍处 signet 测试，主网未开，暂无参与窗口）, @eidoschain（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号，Genesis Sale 正在进行（接受 ETH/BTC/SOL），主网定于 2027-02-01，仍可参与，属打新。）, @pac_computer（个人 AI 代理电脑产品官号极早期，但尚无代币、mint 或白名单等参与入口，暂列观察。）, @scout_sensei（极早期新站（0 推文、2 粉丝），定位产品免费发布投票榜，未见加密/mint 线索，先列观察。）
- reject (24): @Fw_Credox（个人 NFT 撸毛/KOL 号，只转发抽奖和申请他人项目白单，非项目官方推特。）, @olxlekan（个人 WL 抽奖/KOL 号，连续为 LowBudgetCat、GotInkedNFT 等项目做白单活动，非项目官号。）, @Supertake（金融 AI 平台已于 2026 年上线并在售 2027 观点产品，无 mint/预售或白名单，非极早期打新机会。）, @Dylanbtc1（中文个人 KOL，发言为矿政解读与 C2C 经验、私生活闲聊，无项目与 mint。）, @jiaodu668（Meme 角度 KOL，只搬运抖音/X 热点与代币点子，不是任何项目的官号。）, @0xwindy7（个人生活向账号，内容为随笔、自拍与其他 KOL 互动，无项目官号属性。）, @MintsOnchain（Web3 社区/合作号，内容为与各项目互推抽奖，本身非项目官号也无自身 mint。）, @MartinElKhouri（peaq 生态个人创始人/研究员号，发 2027 预测与生态评论，非新项目官号。）, @david_enim（Olas/Autonolas 联合创始人个人号，发个人 AI 小应用与观点，非新项目官方发行号。）, @DogiDrc20（2023 年已上线的 DRC20 老项目，正处熊市叙事期，非极早期打新）, @PawpularApp（2014年建号的老项目，宠物 App 已运营多年，非极早期新收录）, @patientzero_sol（Solana 模因币已上线并挂出 CA，手续费自动扩散，按已发射不收）, @clankrnations（AI 地缘策略游戏，CA 已上线，按游戏+已发币上线双不收）, @Spawneth（AI 模型自治的游戏 SPAWN 已上线，按游戏类不收）, @interlinkAg（中国大使个人号，非项目官方推特，且为已运行的 $ITLG 挖矿项目）, @xboundai（开源 AI 代理工具/收件箱项目，无代币、无 mint/白名单等参与入口，属基础设施不收。）, @CoinbellAI（AI 行情分析与 BTC 每日喊单内容号，非打新/发射项目。）, @Fire_Goat_Ember（$FGOAT 已于 12-29 公布合约并上线交易，属已发币上线，错过极早期。）, @zakk_okx（OKX 高管个人号，X Layer/OKX Wallet 属成熟大项目，非极早期新项目且非项目官号。）, @0x_in4nn（个人/合作创作者号，转推 TapeOut 与 $BEM 宣传，非项目官号。）, @uncommongoods_（DMT-NAT($NAT) 为已上线多年的比特币老资产，此号为宣传/内容号，非极早期新打新。）, @xing8047（TapeOut 个人粉丝/KOL 号，仅发 Space 与奖励记录，非项目官号、无打新线索。）, @EMPEROR158519（个人分析师/开发者号，其 TapeTape、Fusebox 已上线，无待参与打新，非项目官号。）, @edeldotfinance（代币化资本市场保证金层，Edel Markets 已运营发币/上币，属已上线机构基础设施，非极早期打新。）
- 404/失效 (1): @Algogun_fun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3868)：ufNext=1194, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
