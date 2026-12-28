# RESULT R3610

- 时间：2026-12-28 11:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 157（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.982 -> 111.977 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 12, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 762 -> 812 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=63 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=422, bytes=3012813)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态早期发币发射台官号，testnet 已全面开放可建币交易，仍可参与。）
- reject (33): @physical_fusion（工业制造增长服务，非加密打新项目，官号仅1条转推无预告。）, @diffusion_labs（为私募股权提供AI系统的企业服务，非加密项目，无官号推文。）, @peripheral_zero（YC孵化硬件类账号，无推文无简介，无任何加密打新线索。）, @VeridienAI（手术机器人训练AI研究，非加密项目，无代币或打新预告。）, @aralabsnet（采购自动化SaaS，非加密项目，仅1条短链推文。）, @Autoinvention（芯片与材料研发AI实验室，非加密项目，无代币或打新预告。）, @EntelechyAI（AI研究账号，仅1条转推无原创，无加密打新线索。）, @agentpicnic（AI agent控制平面SaaS，非加密项目，无推文。）, @liitosai（仅2条转推无原创无简介，无任何加密打新线索。）, @monya_io（广告投放AI agent工具，非加密项目，无打新预告。）, @amiasmg（个人 VC 账号（QED 合伙人），非项目官号，无打新/发币线索。）, @612ceros（行业新闻/KOL 号（交易所联盟推广+行情科普），无项目与打新。）, @perceptroncloud（2023 年创建、上千推文的老平台，且已发 pump 代币，非极早期。）, @Stakinghybrid（自身代币已在 pump 上线并因市值下跌宣告重启，非极早期、风险高。）, @CyreneAI（2025 年创建、近五千推文的成熟 Solana 平台，已上线多个项目，非极早期且非 Elysium 部署。）, @QEDInvestors（老牌风投机构官号，分享行业研究，无打新/发币。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号。）, @Pelagicfyi（Elysium 链上代币安全检测工具（基础设施），无代币/mint/空投参与点。）, @LayerZero_Labs（LayerZero Labs 官号，ZRO 已发币上线，属老项目非极早期。）, @superalesha（个人技术博主号，无项目代币或早期参与入口。）, @blakecduncan（Alchemy 工程师个人号，无项目发行或早期参与信息。）, @LoopScale（已上线成熟 Solana 借贷协议，老项目非极早期。）, @HalseyHuth（个人号（Moonpay/Paybox 员工），非项目官号无打新入口。）, @PayBox（已上线成熟产品（iOS/Android/Web），45k 粉，无早期参与窗口。）, @kleffew94（个人号（x402 合著者），无项目发行或参与入口。）, @caleb_banister（LayerZero 联创个人号，非项目官号，无早期打新入口。）, @arilitan（个人号，早期投资人自述，无项目发行或参与入口。）, @extendedapp（XTEN 已发行并进入回购销毁与申领窗口，非极早期。）, @omniriskio（风险情报内容型账户，2026 年中已活跃，无发行或参与入口。）, @bitcoin2themars（TapeOut/BEM 社区 KOL 个人号（2.1 万推、1.2 万互关），内容为佛学感悟与社区打卡，无任何新项目官号或可参与开盘预告）, @BruceBlue（TapeOut 社区基金会成员个人号，写 GMGM 打卡与行业随笔，非项目官方推特且 TapeOut 已上线，不属极早期）, @JackieWupimc（个人生活/社交号，内容为节日问候与『做的不错』等互动，无项目定位、无官网、无任何发行预告）, @FelixWu88888（TapeOut《一城一桌》线下活动主理人个人号，内容为活动报名与收官回顾，非项目官号且无新发行/开盘）
- 404/失效 (3): @Lift, @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3611)：ufNext=812, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
