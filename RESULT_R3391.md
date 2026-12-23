# RESULT R3391

- 时间：2026-12-23 19:12 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.96 -> 115.959 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2280 -> 2330 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=30 nonNft=28 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=365, bytes=2891960)

## 新收录 (2 张)

- agentc-20｜agentc-20｜@agentc_20｜打新｜focus:false｜links.x=https://x.com/agentc_20｜项目自有官号在极早期阶段宣布在 Base 上免费 mint agentc-20（21,000 铭文/$AGTC），仍可参与。
- chaingreets｜ChainGreets｜@chaingreets｜挖矿｜focus:false｜links.x=https://x.com/chaingreets｜项目官号自办多链打卡活动，免费 mint 灵魂绑定卡 + 150 USDC 奖励，1/2 前仍可随时参与，属极早期

## 观察 / 拒绝

- watch (2): @openhagenai（极小号仅发论文解读线程，无任何 mint/白名单/参与入口，4 月后长期停更，暂列观察）, @ProprXYZ（已成熟运营的 perps prop 平台（$7.5M+ 收入），新 prediction 板块仅开放 waitlist，非极早期新项目）
- reject (30): @andybids（内容围绕 @fomo 品牌周边（帽衫、筹码）和“出货”话题，没有发行代币或 NFT 的预告。）, @pixonme_（该账号是 NFT 项目的合作经理兼 KOL，内容以 Web3 圈八卦和合作管理为主，不是项目官方账号。）, @AzzleAI（Base 上的代币已上线交易并在一小时内上涨 670%，属于已经发币上线的 AI agent 支付基础设施）, @dupsyofficial（该账号主要发布“每日 NFT mint 汇总”和转推项目，身份是 NFT 项目的合作经理，不是项目官方账号。）, @Fxmoontrading（该账号发布外汇、黄金交易信号，与加密打新无关。）, @cocoedasf_（该账号是内容创作者的个人生活类账号，与加密打新无关。）, @icryptan（该账号是 AI 视频工作室 Animora 的媒体和测评内容账号，不是代币或 NFT 的发行官方账号。）, @Machiz（该账号是 Lightspeed 首席营销官的个人账号，讨论 VC 和网站营销，不是发行项目的官方账号。）, @PlayAstrocade（该账号是 AI 游戏创作和游玩平台的官方账号（Astrocade），属于游戏类不接受。）, @Auto_Router（AI 路由基础设施产品，非打新/发射台，无代币或 mint 预告。）, @Uni_Hexa（已上线运行的 BTC 原生资产 DEX，属老项目/基础设施，非极早期打新。）, @ZKGraph（代币已上线（Solana/Starknet），属已发币老项目，非极早期。）, @halmoslabs（AI 科研基础设施公司（YC F26），无代币/mint 预告，非打新。）, @heypcbai（AI PCB 硬件设计工具，非加密打新项目。）, @Testnetly（测试网任务聚合平台，属工具/基础设施，非极早期打新发射台。）, @Peplord（PulseChain 生态 KOL/媒体号，非项目官号，无打新动作。）, @blankbio_（RNA 生物医药 AI 公司（YC S25），非加密打新项目。）, @OndoPerps（Ondo 旗下永续合约交易平台，已上线运营，非极早期打新。）, @CrusherHODL（PulseChain 生态 KOL/分析师个人号，非项目官号。）, @dr_pegger（PulseChain/HEX 宏观观点 KOL，个人号，无自发项目或参与入口）, @VexicanHexican（HEX/PulseChain 社区粉丝号，个人立场贴文，非项目官号）, @DeFiTriggs（PulseChain KOL，21 推中 19 转推，仅为个人持仓喊单号）, @yourfriendSOMMI（4.2 万粉行情/情绪类大 KOL，个人号，无项目动作）, @TheDinoVox（2021 年起的 MultiversX 老 NFT 项目，已有市场/DEX/抽奖，非极早期）, @EShoreSpaceflt（航天摄影/3D 建模爱好者账号，与加密打新无关）, @web3lgx（TapeOut 社区中文日报/布道者个人号，非项目官号，无参与入口）, @TapeAfeng（TapeOut 社区个人布道号，发的是长文科普与社区叙事，没有项目官方身份，也没有可参与的新 mint）, @EMPEROR158519（个人分析号，围绕 TapeOut 生态与 TapeWiki 做内容，既非官号也无 mint、打新动作）, @xing8047（个人号仅有 3 条原创，一条是充值进群拉人的游戏推广，属游戏拉新；按规则游戏不收）, @SuperRare_Bears（2021 年上线的老 NFT/DeFi 项目，$RARE、$HYPE、$FEDUP、$BATES 均已发币流通，非极早期新收录标的）
- 404/失效 (2): @lev_sats, @BruceBlu
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3392)：ufNext=2330, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
