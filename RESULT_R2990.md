# RESULT R2990

- 时间：2026-12-15 09:55 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 20.717 -> 20.514 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 932 -> 982 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=71 nonNft=64 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=373, bytes=2815653)

## 新收录 (1 张)

- stillslats｜Stills｜@Stillslats｜打新｜focus:false｜links.x=https://x.com/Stillslats｜Base 上代币化股票抵押借 USDC 与消费的新应用，12-13 全流程上线，用户仅数十个、仍可参与。

## 观察 / 拒绝

- watch (3): @AddPolynium（Robinhood Chain DLMM协议技术细节丰富，但官号未发布任何mint/预售/白名单预告，仅产品开发进展。）, @launchfog（Solana隐私路由项目，官号0推文无任何预告，仅bio描述，暂列观察。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号发布 Bitcoin 原生 RGB 代币发射台 Tollypad，测试网已上线并开放水龙头可参与，属极早期新发射台。）
- reject (28): @halcorHQ（已发币$HALC并持续销毁，属已上线项目而非极早期打新。）, @realfi_co（2024年老项目，sUSDrf已上线并有$3.2M市值，非极早期。）, @Oliver6768（个人CEO账号，推广AI视频产品，非项目官号打新。）, @0xhimark（个人号，内容为milady图片与闲聊，无项目发行信息。）, @Jun__Yoo（研究员个人号，内容为AI agent行业评论，非项目官号。）, @AliHamza3389（KOL个人号，推广已上线meme代币与挖矿，非极早期官号。）, @CoralCore_（NFT DAO账号，仅欢迎成员加入，无代币发行或打新预告。）, @AB_geniuss（Web3 KOL个人号，推广多个项目，非项目官号。）, @LayerZero_Labs（LayerZero Labs 官方公司号，ZRO 已发币上线，仅发财库增持公告，非极早期。）, @bitflow（2022 年老项目，Stacks 上 DEX 已上线多时并持续运营，非极早期。）, @Poqum_wallet（开源后量子比特币钱包，已上主网与测试网，属钱包基础设施且无 mint/预售可参与动作。）, @QasedNetwork（$QSD 已于 12-12 在 Solana 上线并发起上所申请，不再极早期且为 L1 基础设施。）, @caleb_banister（个人号（LayerZero 联创），无项目预告与可参与动作。）, @GraniteBTC（2023 年借贷协议，产品与积分计划已运行多时，非极早期。）, @arilitan（个人号（前 LayerZero COO），无项目预告与可参与动作。）, @pantheonvaults（Pantheon 已上线 90+ Creator Vault 并多发代币，非极早期。）, @amiasmg（这是 QED Investors 合伙人的个人号，不是项目官方账号，也没有任何打新或预售可参与信息。）, @QEDInvestors（全球 fintech 风投机构官方号，发布的是行业报告与观点，不是可参与的加密打新项目。）, @VelarBTC（Velar 是已发币并上线多时的 Bitcoin DeFi 老项目，近期还发生了 PerpDEX 被盗事件，不符合“极早期仍可参与”的门槛。）, @Bakxys（这是 LayerZero Labs CBO 的个人账号，不是项目官方推特，也不是打新标的。）, @one_bns（BNS One 是 Stacks 上已运营的 Bitcoin 身份层老项目，属于基础设施号，既非极早期，也没有新的打新或预售可参与信息。）, @blakecduncan（该账号是 Alchemy 工程师的个人账号，讨论 Post-Quantum 签名等领域话题，不是项目官方账号，也没有打新信息。）, @ArkadikoFinance（Arkadiko 是 Stacks 上自 2021 年运营至今的稳定币老协议，已经上线，属于成熟老项目。）, @LoopScale（Loopscale 是 Solana 上成熟的借贷信用市场项目，已上线运营，并且近期还发生过安全事件，不属于极早期可参与项目。）, @HalseyHuth（这是 Moonpay/Paybox 团队成员的个人账号，内容为 AI 与行业漫谈，不是项目官方推特，也没有打新信息。）, @PayBox（PayBox 是已经上线多平台（iOS、Android、Desktop、Web）的 AI Agent 钱包，属于已上线的成熟基础设施产品，不是极早期可参与项目。）, @omniriskio（AI行情风险解读类媒体号，官号仅发市场观点，无代币发行、mint或任何可参与的早期入口）, @ryanzarick（LayerZero 联合创始人个人号，LayerZero/ATLAS 已上线属老项目，非可打新早期项目）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2991)：ufNext=982, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
