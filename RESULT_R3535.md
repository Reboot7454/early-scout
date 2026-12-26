# RESULT R3535

- 时间：2026-12-26 22:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.702 -> 113.695 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 129 -> 179 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=32 nonNft=28 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=426, bytes=3008928)

## 新收录 (1 张)

- inkquorum01｜InkQuorum｜@inkquorum01｜打新｜focus:false｜links.x=https://x.com/inkquorum01｜Ink 链极早期官方号，Free INKFISH 免费 NFT 仍在放行 mint，12-29 截止。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号宣布 testnet 已开放可创建代币，仍可参与。）, @_PandaFinancial（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方推特，仍可参与的Panda Pass挖矿积分玩法和PANDA代币首发极早期项目。）
- reject (31): @0xRohitz（个人 Alpha KOL，Velcorians NFT 已上线并开质押，非极早期新项目。）, @notkaifx_（内容为免费流媒体/AI 工具羊毛分享，与加密打新无关。）, @UnderDogXmm（中文 Meme 叙事 KOL 个人号，无自有项目或开盘。）, @0xPerth_（个人号为 fomo 服务，内容为日常与交易吐槽，非新项目。）, @AdamKnees（Snowflake 数据/AI 从业人员，AI 播客内容，非加密项目。）, @mynameisyahia（context.dev 创始人，明确拒绝发币，与加密打新无关。）, @wenhaocha1（AI 研究/量化交易实验内容，无链上发行或打新。）, @ArthurConmy（Anthropic AI 安全研究员个人号，与加密打新完全无关。）, @didi_xbt（AI 提示词引流 + 交易所返佣链接 KOL，无自有早期项目。）, @quotrons404（ERC-404 NFT 已上线并持续二级成交，属已发币老项目，非极早期打新。）, @tenoninfra（稳定币支付基础设施公司，非打新/发射台，且已与 GMGN 等合作上线。）, @lakzonevn（第三方 NFT mint 日历聚合号，非项目官号。）, @ThalerFinance（Solana 收益金库产品，已私有测试运行，非打新/发射台。）, @based_elnen（个人 KOL/建设者账号，Delulu NFT 已 mint 完，非项目官号。）, @myrenfinance（Tempo 链支付产品已上线，非打新/发射台。）, @0xldb（中文 meme 交易 KOL 个人号，非项目官号。）, @octocore_ink（Ink 链挖矿 NFT 已上线并大量 mint，属已发币老项目。）, @clanker_world（成熟代币发射台，已大规模运营，非极早期。）, @CanaryFunds（老牌机构的数字资产ETF发行商，已上线多只ETF，不属极早期打新。）, @hashdex（2018年成立的老牌加密ETF/指数发行商，非极早期打新项目。）, @cruelhandeth（Ink 基金会成员个人号，内容为 Ink 生态宣传，非项目官号。）, @tapexo_app（已上线的X抽奖工具，非极早期未开盘打新项目。）, @bitcoin2themars（KOL个人号，内容为TapeOut生态宣传，非项目官号。）, @J72MeDia（足球视频剪辑媒体号，与加密打新无关。）, @YessahBlessahCC（已发币($YESSAH/$BLESSAH)的meme投资个人号，非未发币极早期项目。）, @andrealopezuria（0粉空投狩猎号，推广旧项目($AGE/$BCAT)，无官方极早期预告。）, @itzweezyFbaby（Canton生态KOL/营销号，推广已发币$YESSAH/$BLESSAH，非新项目官号。）, @Avimanyutwt（个人号，内容以分享免费 AI 额度和零散吐槽为主；没有官号级别的项目，也没有打新预告，而且自称的 stealth 项目没有官网、合约或任何 mint 信息。）, @3d_punk（这是 NFT 艺术家的个人号，已售出 2000+ 作品；近期原创推文只有 4 条，且多为转推。唯一一次 whitelist 活动在 10 月，是老活动，因此不构成新的极早期打新。）, @web3lgx（这是 TapeOut 生态的 KOL/内容号，发布 TapeTalk、火学小课堂等节目内容，属于媒体和访谈性质，并非项目官号，也没有打新参与入口。）, @zakk_okx（这是 OKX Wallet / X Layer 负责人的个人号，$OKX、X Layer 都是成熟项目；账号内容是公司级公告和个人表态，不是仍可参与的极早期打新官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3536)：ufNext=179, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
