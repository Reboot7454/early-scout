# RESULT R3864

- 时间：2027-01-02 20:40 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 121（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 96.485 -> 95.646 | spendUsdEst≈0.1170
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 994 -> 1044 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": false, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=72 nonNft=66 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=387, bytes=3012597)

## 新收录 (9 张)

- callmeinks｜Call Me Ink｜@callmeinks｜打新｜focus:false｜links.x=https://x.com/callmeinks｜项目官号仅4条推文、极早期，666 供应 Call Me Ink 已在 Ink 链开mint，仍可参与。
- onchainbsc｜Bored Monkey / Bored Smart Club｜@onchainBSC｜打新｜focus:false｜links.x=https://x.com/onchainBSC｜官号仅3条推文、极早期，公开开放 Free mint 250 GTD 名额，仍可参与。
- believein-bsc｜Believein｜@believein_bsc｜台子/Meme｜focus:false｜links.x=https://x.com/believein_bsc｜BNB Chain CAS20 极早期发射台，官号已发预告视频并持续更新，仍可参与
- eonproof｜EonProof｜@eonproof｜挖矿｜focus:false｜links.x=https://x.com/eonproof｜极早期 PoW 项目，官号确认主网 1 月 3 日 18:15 UTC 启动，仍可参与测试网挖矿
- qedemnetwork｜Qedem｜@qedemnetwork｜打新｜focus:false｜links.x=https://x.com/qedemnetwork｜极早期抗量子 EVM 链，官号确认公共测试网 1 月 1 日开放，仍可参与
- verticalstrade｜Verticals｜@VerticalsTrade｜打新｜focus:false｜links.x=https://x.com/VerticalsTrade｜极早期 Solana 项目，官号确认 Season 0 交易竞赛 1 月 11-24 日，仍可参与
- bnbrunes｜bRunes｜@bnbrunes｜打新｜focus:false｜links.x=https://x.com/bnbrunes｜极早期官号（tw=21、fwing=0）有独立官网与产品演示视频，BNB Chain↔Bitcoin Runes 桥接/发射工具，仍可参与测试。
- phaseprotocol42｜PhaseProtocol42｜@PhaseProtocol42｜台子/Meme｜focus:false｜links.x=https://x.com/PhaseProtocol42｜极早期官号（tw=3、fwing=7）有官网与视频，X Layer 后量子发射台，官号明确 launchpad coming soon，仍可参与。
- agentpado｜TimeMint｜@AgentPadO｜台子/Meme｜focus:false｜links.x=https://x.com/AgentPadO｜TimeMint 是 BNB Chain 上极早期的时间加权发射台，合约已部署，$TMT 创世预售定于 1/4 且仍可参与

## 观察 / 拒绝

- watch (2): @OceanSkyio（官号确认 Ocean Spark NFT 于 1/2 22:00 CST 开mint，但主体 $OCN 已多所上线属已发币项目，按规列观察不建卡。）, @nftcirclexx（NFT 社区/聚合号，多为合作与转发他人项目，非自身极早期项目官号）
- reject (23): @jiaodu668（中文MEME角度KOL个人号，只谈热门梗与“可以做币”的想法，非项目官号、无官网/合约。）, @Leco（2007年注册的个人生活号（加利西亚语），40粉，零加密内容，与打新无关。）, @smart_leco（Alpha/抽奖KOL号，只替别人项目发WL giveaway，自身无项目、无mint。）, @marinafsea（个人交易/撸空投账号，晒 Manta 持仓与 Ink 链meme，非任何项目官号。）, @MintsOnchain（Web3社群/互推号，内容全是与别人的合作公告和Discord抽奖，自身没有mint或代币。）, @iwazaruh（个人号，发BTC日线仪表盘与随笔，无项目、无mint。）, @0xwindy7（个人KOL生活号，发随笔、晒照并推广打狗插件，非项目官方账号。）, @LayerZero_Labs（LayerZero 官方账号，已发币上线，非极早期打新项目）, @DogiDrc20（DRC20 老项目，已发币上线多年，非极早期）, @caleb_banister（LayerZero 联合创始人个人账号，非项目官号）, @RogueInfra（Zcash 矿池基础设施服务，非极早期打新项目）, @arilitan（LayerZero 前 COO 个人账号，非项目官号）, @JKaranDAO（NFT 社区/合作推广号，非项目官号，无自身打新或发射台。）, @HODLBurger（自动化定投工具（基础设施类），非打新/发射台，且仅测试网。）, @WorkChainHQ（自由职业者托管支付基础设施，非打新/发射台，仅测试网。）, @amiasmg（个人号（QED Investors 合伙人），非项目官号。）, @lumeLend（借贷/收益协议，属基础设施类，非打新/发射台。）, @QEDInvestors（传统 fintech 风投机构号，非加密打新项目。）, @usequillock（X Layer 上后量子私信收件箱，属基础设施工具，非打新/发射台。）, @Bakxys（个人号（LayerZero CBO），非项目官号。）, @blakecduncan（Alchemy 工程师个人号，只分享技术观点，不是项目官号，也没有可参与的打新动作）, @QT_Swap（蜻蜓Flap 发射台已经上线运营并上线 178 个项目，且平台已有代币，属于非极早期，也没有新的打新窗口）, @LoopScale（Loopscale 是已上线且运行中的 Solana 订单簿借贷协议，由成熟团队和机构支持，不是极早期打新项目）
- 404/失效 (2): @marygooneratne, @Algogun_fun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3865)：ufNext=1044, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
