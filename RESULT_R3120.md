# RESULT R3120

- 时间：2026-12-18 03:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 137.516 -> 137.361 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1198 -> 1248 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2924654)

## 新收录 (4 张)

- use-cubs｜Cubs｜@use_cubs｜打新｜focus:false｜links.x=https://x.com/use_cubs｜官号 2026-12-15 新建的极早期项目，自述产品已上线并发布 $CUBS 合约(已验证)、申请 CMC，仍可参与。
- duplexbits｜Duplex｜@duplexbits｜打新｜focus:false｜links.x=https://x.com/duplexbits｜官号 2026-12-16 新建，自述 Solana 主网已上线、EVM 测试中，官号连发多个演示视频，极早期可公测参与。
- longshotpadxyz｜Long Shot｜@longshotpadxyz｜台子/Meme｜focus:false｜links.x=https://x.com/longshotpadxyz｜极早期发射台官号（tw=1、粉丝=1），有独立官网与 Robinhood 链一键发币定位，仍处可参与阶段。
- lucidcomputing｜Lucid Computing｜@LucidComputing｜挖矿｜focus:false｜links.x=https://x.com/LucidComputing｜来源是仍可参与的自有官方号：该号 2026-07 建号、仅 61 推、转发粉丝 19，属于极早期。它刚与 @yukonresearch 发起 TPoW 张量工作量证明公开研究挑战，属 PoW 挖矿方向，仍可参与，符合新门槛。

## 观察 / 拒绝

- watch (1): @OrdDropz（Ordinals 发射台已运营逾一年，本轮 20 条里仅 1 条官号原创，且是推广第三方 BTC LAND 拍卖；官号并未预告自身新发射或开放参与，因此列观察。）
- reject (29): @VieiraWarg（个人加密货币交易员号，20 条全部为转推、零原创，不是项目官号。）, @jareddk（Anthropic 首席科学官的个人号，内容是 AI 与生物研究，与加密打新无关。）, @ReemarhRee（NFT 圈个人贡献者/Mod，转发的是各家第三方 NFT mint 清单，不是自己项目官号。）, @Hasdot313（社区管理员个人号，仅做第三方 mint(@DustBunnies_RH) FCFS 名额抽奖，非项目官号。）, @FreshAlpha_（KOL 喊单号，推文主要是 pump.fun 代币喊单和行情复盘，不是项目官号。）, @amyxlu（个人 AI 生物学研究员账号，内容是科研与读书感想，与加密打新无关。）, @J5jayfive（个人股票/宏观分析师号，讨论 PQC 概念股与美股，非加密项目官号。）, @StatlyHQ（低粉数据号，实际内容为挂 CA 推币的 KOL 式喊单，不是项目官方号。）, @Kill_SwitchSol（Solana meme 币 $KILL 已公布 CA 并上线交易，属已发币项目，不符合极早期、仍可参与门槛。）, @perptools（DEXTools 官方永续 DEX，产品早已上线并接入 LayerZero ATLAS，属成熟项目非极早期打新。）, @Divert_Security（网络安全反侦察平台，仅发布威胁情报与免费 IP 喂料，无代币或打新动作，属基础设施。）, @crypto_ninjas（加密新闻媒体号，只做资讯转载与新闻解读，非项目方官号。）, @LayerZero_Labs（LayerZero Labs 公司主体公告号，ZRO 早已上线，本次仅为财库增持披露，属老项目。）, @EverValueCoin（EVA 是已运行的比特币挖矿背书代币，日常更新 Burn Vault 与锁仓数据，属老项目。）, @DogiDrc20（DOGI 为 2023 年已发行的首个 Dogecoin DRC-20 代币，长期运营，属老项目。）, @caleb_banister（LayerZero 联创个人账号，无任何打新信息，属个人号不收。）, @arilitan（LayerZero 前 COO 个人账号，内容为生活与投资点评，属个人号不收。）, @amiasmg（QED 风投合伙人个人号，仅谈 fintech/AI，无任何项目发行或打新线索。）, @QEDInvestors（老牌 fintech 风投机构官号，只发行业报告与播客，与打新无关。）, @Dog_Planet_ERC（2021 年老项目，DP/DPC/DPS 代币与 DOGEVerse NFT 均已上线，非极早期新发行。）, @Bakxys（LayerZero CBO 高管个人号，只宣传已上线的 ATLAS，非新项目发行。）, @blakecduncan（Alchemy 工程师个人号，谈量子安全与基础设施话题，无任何发行信息。）, @LoopScale（Solana 上已上线的借贷协议，运营已久，无新 mint 或预售可参与。）, @HalseyHuth（MoonPay/PayBox 成员个人号，兼做 Gulfstream 招募，非项目官号。）, @PayBox（AI 钱包产品已上线、覆盖多个平台，有 4.5 万粉丝，无任何 mint、白名单或预售预告。）, @omniriskio（AI 风险分析产品号，推文多为交易箴言，无任何发行或等待名单预告。）, @ryanzarick（LayerZero 联合创始人兼 CTO 个人号，Zero 与 ATLAS 已上线，非极早期发行。）, @SteakhouseFi（属于成熟机构级金库策展方（2022 年建号、1.3 万粉），动态只有合作新闻和工作组参与，无新发射或可参与的打新机会。）, @reservoir_xyz（Agua 收益金库已上线 4 个多月，TVL 超过 2000 万美元，属于成熟 DeFi 收益协议，没有新发射或可参与的打新机会。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3121)：ufNext=1248, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
