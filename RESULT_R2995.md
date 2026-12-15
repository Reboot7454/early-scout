# RESULT R2995

- 时间：2026-12-15 12:25 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 19.418 -> 19.229 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1182 -> 1232 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=53 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=377, bytes=2818301)

## 新收录 (3 张)

- bruceonpump｜Bruce｜@BruceOnPump｜台子/Meme｜focus:false｜links.x=https://x.com/BruceOnPump｜极早期官号（tw17、fwing0）已发 $BRUCE 合约与多张预热图/视频，仍可参与。
- nodecompute｜Node² Compute｜@nodecompute｜打新｜focus:false｜links.x=https://x.com/nodecompute｜极早期官号（tw29、fwing0）已公布 Solana 主网代币经济与飞轮，仍处早期。
- runesharefun｜Runeshare｜@runesharefun｜台子/Meme｜focus:false｜links.x=https://x.com/runesharefun｜今天刚上线的比特币 Runes 慈善发射台官号，仅 21 粉丝、9 条推文，官网可直接发币，属于极早期且仍可参与。

## 观察 / 拒绝

- watch (4): @clankerterminal（官号仅发拟人化文案，无项目定位、官网或任何 mint/上线预告，暂列观察。）, @uselystra（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号（tw14、fwing2）已公布 $LYSTRA 与 Robinhood Chain 定位，产品开放可参与。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布推出 Tolly RGB——比特币原生 RGB 发射台，现已在 signet 测试网上运行并开放水龙头领取测试币、邀请社区测试，仍可参与，但尚未主网开盘。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 官方 L2 的官号，测试网仍在运行、主网自述未上线，属于极早期且仍可参与的生态基础设施。）
- reject (22): @BitshiftEnt（游戏/娱乐工作室账号，2024 年创建，非打新项目。）, @Oliver6768（个人 CEO 账号，推广 AI 产品，非项目官号打新。）, @0xhimark（个人号，内容为 milady 图片与闲聊，无项目打新线索。）, @realfi_co（已上线稳定币产品（sUSDrf 市值 $3.2M），非极早期打新。）, @leeveetrade（$LEVEE 已上线并公布合约、完成销毁，非极早期可参与阶段。）, @epayelysium（$EPAY 拍卖已结束并上线交易，非极早期可参与。）, @bitflow（2022 年起运行的 Stacks 上比特币 DEX，产品已上线且官方推特 7506 条，属于老项目。）, @crypto_ninjas（加密新闻与研究媒体账号（cryptoninjas.net），非项目方官号。）, @pantheonvaults（Pantheon 已运营多时，90 个 Creator Index Vaults 已上线、代币在交易，非极早期项目。）, @GraniteBTC（Trust Machines 旗下比特币借贷协议，Gate/Points 计划自 2025 年 8 月已运行，属成熟老项目。）, @VelarBTC（2023 年起的比特币 DeFi（永续/DEX），已发币并发生被攻击事件，属老项目。）, @one_bns（Stacks 上的 BNS 域名项目，2023 年即运营且代币已流通，非极早期。）, @ArkadikoFinance（2021 年起的 Stacks 稳定币协议，已成熟运营，属老项目。）, @PinkBrains_io（DeFi 内容工作室/KOL 研究号（Ignas 等创办），非项目方。）, @perptools（DEXTools 旗下永续/现货 DEX，已长期上线并接入 LayerZero ATLAS，属成熟产品。）, @stx（这是已改名迁移到 @tenero_io 的老项目 STXTools，当前账号只发旧域名下线通知和转发，已不属于早期打新。）, @Icp_chinese（个人 KOL 账号，仅转发并推广 TapeOut 生态和 TAPELIQUID 群链接，不是项目官号。）, @a_lmbi（个人 KOL 的闲聊账号，内容为 TapeOut 和 $BEM 的情绪表达和日常，不构成项目收录。）, @LaunchOnPod（$POD 已发行并流通、产品已上线且进入治理投票阶段，属于已发币项目而非早期打新。）, @xing8047（个人 KOL 账号，用推广链接拉新游戏玩家充值返利，不是项目官号，且属游戏类。）, @DX_VAI_（个人 KOL 账号，内容为 TapeOut 生态与 $BEM 的二创视频氛围稿，不是项目官号。）, @EMPEROR158519（自称 Crypto Analysts 的个人或社区账号，主要转述 TapeOut 生态项目（Tape Stream、TapeFly），不是官方账号。）
- 404/失效 (1): @1
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2996)：ufNext=1232, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
