# RESULT R2861

- 时间：2026-12-12 17:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 4.514 -> 4.356 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 716 -> 766 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=27 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=431, bytes=3014006)

## 新收录 (2 张)

- labsbnboficial｜LabsBNB｜@labsbnboficial｜台子/Meme｜focus:false｜links.x=https://x.com/labsbnboficial｜BSC 生态极早期 Launchpad，官号自 12 月起连发 Coming soon 与 Genesis in Progress 预告，仍处可参与阶段。
- marketdotpad｜market.launchpad｜@marketdotpad_｜台子/Meme｜focus:false｜links.x=https://x.com/marketdotpad_｜place-backed 代币发射台官号，v3 holders beta 已开放可连接钱包参与，属极早期且仍可参与。

## 观察 / 拒绝

- watch (2): @galenlowkey（个人号发高杠杆perp构想推文，无项目官号与参与入口）, @xlayer（该账号没有推文、网站和简介，只有一个同名的 watch 链接，无法确认是项目官号，也不满足极早期官号预告条件，因此只列入观察、不建卡。）
- reject (28): @z0network（主网已于12月12日上线，属已发币上线项目，非极早期可参与打新）, @Hector001X（个人NFT爱好者号，仅转推他人白名单，无自有项目）, @morenatiyahh（个人艺术家生活号，与加密打新无关）, @yaowenjiaozi_（KOL/CM个人号，内容为游戏与NFT体验分享，非项目官号）, @CalypsoMeme（$CALYPSO已在Solana pump.fun发币上线，非极早期可参与）, @IMDK312（交易员/KOL个人号，内容为行情与已发币喊单，非项目官号）, @ittaia（研究者个人号，发布密码学博客，非项目官号）, @Graham_008（个人号讨论已发币$PAYAI，非极早期项目官号）, @Mcatxmr（$MCAT已在Stonkfun发币上线，非极早期可参与）, @0xEnki_（项目创始人个人号，发布的是开发日志而非项目官方发行信息，个人号不收录。）, @BreathOfEstova（像素 MMORPG 已开公共 Alpha 并多次发版本补丁，属已上线游戏，非极早期打新。）, @playcambria（$RSGP 已在 Base 上线并在多个平台交易，属已发币老项目。）, @Dogepay_DRC20（2023 年即发行的 Doge DRC-20 代币且持续运营市场，属已发币老项目。）, @NoosProtocol（NOOS 代币已发行并公布排放、燃烧与 DEX 池数据，属已上线项目。）, @hodlquizapp（比特币知识测验 App 仅开放产品 waitlist，无代币或链上发行，不属打新标的。）, @rwaperp（RWA 永续已运行并进入 reduce-only 暂停交易阶段，属成熟产品收缩，非极早期。）, @lakzonevn（每日 NFT mint 汇总的第三方日历/情报聚合号，非项目官方推特。）, @MaHaDi71Dm（免费mint信息聚合KOL，非项目官号，所推均为第三方项目提醒）, @OndoPerps（Ondo旗下perp产品已上线交易，非极早期打新）, @FortySaidIt（娱乐/赌博赞助KOL，非加密项目官号）, @xing8047（Tape生态个人推广KOL，广充值返利，非项目官号）, @STARKPerps（已在STARKPad发币并上线交易，非未开盘极早期）, @DX_VAI_（TapeOut生态内容KOL，非项目官号）, @FindleysFinance（股票与个人理财分析号，与加密打新无关）, @EMPEROR158519（TapeOut/Blonskr生态个人KOL，非项目官号）, @ChipWorksRWA（Base上RWA项目，$CHIPS已发币上线，非未开盘极早期）, @games（2012年老号，零推文无简介，无任何项目信息）, @zh（这是个人开发者账号，内容只有开源的 Rust CLI 钱包和 LLM 教程，没有项目官号预告，也没有 mint 或预售，因此按规则不收录个人账号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2862)：ufNext=766, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
