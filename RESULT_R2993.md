# RESULT R2993

- 时间：2026-12-15 11:25 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 19.966 -> 19.78 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1082 -> 1132 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=47 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=374, bytes=2813951)

## 新收录 (2 张)

- orbitalxyz｜Orbital｜@Orbitalxyz｜打新｜focus:false｜links.x=https://x.com/Orbitalxyz｜官号发布whitelist.orbitalhq.xyz白名单入口与预告视频，仍可参与，符合收录条件。
- hey-its-doodoo｜Doodoo (두햄빠)｜@hey_its_doodoo｜台子/Meme｜focus:false｜links.x=https://x.com/hey_its_doodoo｜极早期韩系 meme 项目官号，简介自述「即将上线（곧 출시！）在以太坊」，有独立官网和 TikTok 流量入口，fwing=0。

## 观察 / 拒绝

- watch (2): @uselystra（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号12-15新建、51粉，产品与$LYSTRA刚上线预热，属极早期仍可参与项目。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方正在建设 Bitcoin RGB 原生发射台 Tolly RGB；12-10 发布，12-14 v1.3 已上线 signet 测试网并开放领水，属于极早期、仍可参与的发射台，因此按新门槛收录。）
- reject (24): @leeveetrade（$LEVEE已上线Robinhood Chain并公布CA，14个保险市场已开跑，属已发币上线项目，不再收录。）, @epayelysium（$EPAY拍卖已结束并在Oxley开启交易，属已发币上线项目。）, @nodecompute（已有NODE代币经济与线上产品，属Solana计算基础设施，非早期可参与打新标的。）, @Oliver6768（ConvergeAI CEO个人号，发布AI视频产品展示，无打新标的。）, @0xhimark（个人灌水号，仅发milady梗图，无任何项目或参与入口。）, @realfi_co（RealFi稳定币USDrf已运行且EVM已接入，属成熟上线项目。）, @velvetcomputer（$VVET已在Robinhood Chain上线并连续销毁，团队已市场回购，属已发币上线。）, @nado3capital（个人交易分析KOL，仅发$zec/$btc/$sol行情观点，无项目或发行。）, @bitflow（2022 年即上线的 Stacks 老牌 DEX，$BFF 已发币、产品成熟，本轮只是上线限价单和赏金公告，非极早期新收录对象。）, @crypto_ninjas（纯加密新闻/研究媒体，近期内容为 CAS20、量子安全等资讯解读，按规则媒体科普号不收。）, @pantheonvaults（Creator Index Vaults 已上线 90 个并完成 Solana/Base/Robinhood 多链互通，属成熟运营项目，非极早期新发行。）, @GraniteBTC（2023 年即运营的比特币抵押借贷协议，产品已上线、points 计划早已推出，非极早期新收录对象。）, @VelarBTC（2023 年项目、$VELAR 早已发币，且近期 PerpDEX 池遭攻击、损失 LP 资金，风险与成熟度均不符合极早期新收录。）, @one_bns（2023 年起运营的 Stacks BNS 域名与身份服务，早已上线发币，非极早期项目。）, @ArkadikoFinance（2021 年上线的 Stacks 稳定币协议，产品成熟、$DIKO 早已流通，属明确老项目。）, @PinkBrains_io（DeFi 创作者工作室/研究媒体号，输出周报与研报，不是项目方官号，无发行或参与动作。）, @perptools（2024 年已上线的 DEXTools 官方永续 DEX，本轮只是接入 LayerZero ATLAS 的版本更新，并非新发行；其自称 LayerZero 生态，但尚未核验。）, @stx（STXTools 已改名 Tenero 且已上线运营多年，老项目非极早期打新。）, @rober（0 推文、无简介无官网，个人空号，无项目主体。）, @robertjfclarke（个人号（Satflow/Qbit 创始人），非项目官号且无新发行。）, @unlostmoney（资金找回服务已在运营（zkSync Lite 追回 730 万美元），非新发行打新。）, @xing8047（个人 KOL 号，仅转发并推广 Tape 游戏充值招募，非项目官号。）, @DX_VAI_（自我简介为 KOL、接合作，发布 Tape Out/BEM 解说视频，非项目方官号。）, @EMPEROR158519（bio 自述 Crypto Analysts，属个人分析号，转发解读 Tape 生态，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2994)：ufNext=1132, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
