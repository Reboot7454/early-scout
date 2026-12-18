# RESULT R3176

- 时间：2026-12-19 07:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 46（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 22）
- GetXAPI: balance_total 130.818 -> 130.77 | spendUsdEst≈0.0440
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 881 -> 931 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=2 nonNft=2 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=427, bytes=2945836)

## 新收录 (1 张)

- elevensonsol｜Elevens (Elevens & Twelves)｜@Elevensonsol｜打新｜focus:false｜links.x=https://x.com/Elevensonsol｜项目自己的官号（fol 1031、fwing 165、2025-11-29 新建），有独立官网 elevensnft.xyz；官号已发布「ELEVENS MIGRATION COMING SOON」预告，此前没有具体钟点也照样收录。

## 观察 / 拒绝

- watch (0): 无
- reject (11): @cruelhandeth（这是 Ink 生态成员的个人号（bio 写「shipping at @inkfndhq」），并非项目官网号；内容为 Kraken Launch 解读与基金公告，属于个人或 KOL 号。）, @_bankr0bb3r（属于个人或 KOL 号，bio 写「flipping burgers @mcquonalds」，仅分享在 Ink 上发现 scrapcage 的使用体验，并非项目自己的官网号。）, @just_zazi（这是个人号（bio 写「learning daily」），仅分享自己申请 whalespaint 白名单与 Spotify 链接，没有自己的官方项目。）, @MisterMilard（这是个人 NFT 收藏者号，bio 为 eth maximalist 或 MIGGLES GANG，推文内容是「max minted GTD and FCFS」，并非项目官号。）, @KurtG（这是个人号（bio 写「growing @inkonchain, ex-pro @t1」），发布 Ink 生态宣传内容，并非具体发行项目的官号。）, @nft_mint_speed（这是自动化的 NFT mint 追踪机器人或资讯聚合号，逐条罗列 OpenSea 新铸造链接，并非项目自己的官号，也没有自身的发行计划。）, @KarmaWallet_Eco（这是市场信号与研究报告类 KOL 号，bio 写明由独立合作方运营；它只喊单、推动他人 pump，并非项目自己的发行官号。）, @quditlive（项目官号本身极新（fol 68、fwing 4），但 $QUDIT 已在 Robinhood Chain 主网上线流通，CA 已公布且有销毁，并且它属于量子随机或金库类基础设施；按「已发币上线」与基础设施规则均不收录。）, @usevelta（项目为 AI agent 付款或金库基础设施，$VELTA 已在 Robinhood Chain 上线并多次销毁、有 DexScreener 页面；属于已发币上线，而且官号极新又无人监控，因此不收录。）, @StarknetGaming（这是 Starknet 生态游戏或社区账号（Q-Day 网页小游戏），按规则游戏类不收录，并且它只是无代币的活动玩法，不是发行打新。）, @StarknetGaming（Starknet 链上游戏/社区媒体号，免费链上游戏已开放，属游戏类不收，无代币首发或打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3177)：ufNext=931, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
