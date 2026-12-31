# RESULT R3777

- 时间：2027-01-01 01:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.282 -> 108.279 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2878 -> 2928 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=28 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=404, bytes=3013185)

## 新收录 (3 张)

- stonedchiclets｜Stoned Chiclets｜@Stonedchiclets｜打新｜focus:false｜links.x=https://x.com/Stonedchiclets｜Solana NFT 项目官号，mint 正在进行且仍可参与，属极早期可参与标的。
- nastysphynxnft｜Nasty Sphynx｜@nastysphynxnft｜打新｜focus:false｜links.x=https://x.com/nastysphynxnft｜官号明确宣布 GTD 免费 mint 与公售已开放、仍可参与，属极早期 NFT 首发。
- lowbudgetcat｜Low Budget Cat｜@LowBudgetCat｜打新｜focus:false｜links.x=https://x.com/LowBudgetCat｜极早期官号（tw 12、fwing 2）自曝 WL 已截止、GTD 已发并预告 adoption day 前仍有新机会，仍可参与。

## 观察 / 拒绝

- watch (1): @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 上 AI agent swarm 基础设施，官号已上线控制台并参加 Elysium 黑客松，极早期可参与）
- reject (30): @JasonKCornelius（国防科技公司 CEO 个人号，非加密项目，无打新或代币计划。）, @pounddz（品牌流量营销个人号，非加密项目官号，无任何打新动作。）, @callin_io（2013 年老账号且 0 推文，电话自动化旧项目，与加密无关。）, @dmlsol（零原创、仅转推的小号，简介指向他人主号，非项目官号。）, @Debayomuch（NFT 收藏/转发抽奖型个人 KOL 号，非项目官方账号。）, @isbaniaz（个人 NFT 收藏 KOL，发帖均为他人项目 WL 抽奖，无自有项目。）, @CGX0122（个人中文交易 KOL 号，只为项目做任务/空投分享，无自有项目。）, @Treggs6（个人号，非项目官号，仅讨论代币与投资观点）, @StarknetBro（Starknet 社区 meme/内容号，无项目或打新预告）, @luciaprotocol（已发币 LCI 并开启 Season 1 空投，TGE 定于 Q1 2027，属已上线项目）, @bestinslotxyz（BRC20/BRC2.0 老牌基础设施维护方，已上线 DEX，非极早期打新）, @StarkMoustache（$STACHE 已上线交易 82 天，属已发币 meme 项目）, @DohmFinance（DOHM 债券周已结束、主网临近，属已过参与窗口项目）, @Ducatstable（主网已上线并开放金库，属已上线项目）, @GleyoApp（Zcash 社区增长/任务平台，已运营多期活动，非打新项目）, @noir_wallet（隐私钱包已上线多版本迭代，属已上线产品）, @EudemoniaCC（OKX 员工个人号（无官号预告），内容为 X Layer/OKX DEX 推广与个人随笔，非极早期项目官号。）, @Astraluna66（占卜/投资类个人 KOL 号，内容为行情感想与 OKX 广场创作，无任何项目或 mint。）, @liuxiaolin（2 粉丝、仅 1 条「working」推文，无项目定位、无官网无预告，非有效官号。）, @ZingoLabs（Zingo 钱包已上线 App Store 多版本迭代，属已运营成熟基础设施，无早期限额 mint 或预售参与窗口。）, @vizorwallet（Vizor 为已上线桌面/移动端的 Zcash 钱包，内容为版本更新与生态治理，非极早期项目。）, @LitetheX（个人 KOL 账号，只转发并为他人项目发 GTD 抽奖，不是项目自有官号。）, @Shillz_Official（Shillz 平台与 $Y2K/$TROLL 等分币活动均已上线运营并产生支付，属已上线项目且无预售或早期限额入口。）, @ZcashCommGrants（Zcash 社区资助委员会治理账号，属组织治理号，非项目方、无打新机会。）, @StarknetDegenz（$DEGENZ 社区币已发币上线并在二级市场交易，属已上线老项目，非极早期可参与额度。）, @InvestAmerica24（美国政策/立法倡导类账号（Trump Accounts），与加密项目打新无关。）, @RGBAssociation（协议协会/机构官号，内容为漏洞赏金政策、峰会与生态展望，无新项目 mint 或预售，非极早期可参与打新。）, @ZecHub（Zcash 开源社区教育/资讯号，长期运营，仅做指南、钱包目录与生态摘要，无新项目发行或可参与打新。）, @bitcoin2themars（个人 KOL 号，推文多为问候、表情与转发互动，无独立项目、无 mint/预售，非极早期打新官号。）, @Fantoumi（创作者/艺术家个人号，所涉 Shibu 代币与 Doge Puppets 已发行上线（2020 年即建号），非极早期新项目，无 mint 或预售可参与。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3778)：ufNext=2928, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
