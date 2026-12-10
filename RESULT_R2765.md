# RESULT R2765

- 时间：2026-12-10 16:42 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 76（UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 40）
- GetXAPI: balance_total 20.804 -> 20.73 | spendUsdEst≈0.0740
- ufCursor: 2150 -> 2200 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=20 nonNft=17
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=476, bytes=3633281)

## 新收录 (1 张)

- pairdfamily｜Paird.Family｜@Pairdfamily｜Elysium 生态｜ecosystem:Elysium｜focus:false｜links.x=https://x.com/Pairdfamily｜links.website=https://Paird.family｜官号明确宣布 Paird 协议与代币明日上线 Enter_Elysium，账号极早期，符合收录标准。

## 观察 / 拒绝

- watch (2): @nooddies_hood（官号有 0 条推文，bio 自述已经 minted/dead，看不到仍可参与的入口，所以只列入观察，不建卡。）, @QwaddlePad（命中 NFT marketplace 基础设施复核规则：R2764 因基础设施列 watch，本周五 Genesis mint 线索来自第三方帖文，官号推文仅附长文链接未直述细节，继续保留 watch。）
- reject (10): @No（这是 2007 年注册的个人号，没有任何项目信息，只做情绪化闲聊，没有打新线索。）, @rizzkola（这是 KOL 线程作者，只评论 Sapling、ZEC 等他人项目，没有自建项目或 mint 预告。）, @Chris_Insights（这是交易员个人号，只评论 Elysium 生态代币行情，没有自己部署项目，也没有官号发售。）, @BruceBlue（这是个人号，也是 TapeOut 社区基金会成员，内容以命理、量子、活动随笔为主，没有新 mint 或可参与入口。）, @DogiDrc20（这是 2023 年已经发币的 DRC-20 老项目，当前只有社区与 DAO 运营，不是新的打新。）, @AkdoganCoin（这是个人开发者号，Qwaddle 的 Genesis mint 预告归官号 @QwaddlePad，个人号不建卡。）, @SirYura_（这是德语个人 OSINT 号，内容围绕私人纠纷与日常，与加密打新完全无关。）, @bitcoin2themars（个人KOL兼TapeOut活动赞助者，非项目官号，无任何可参与的mint/打新动作）, @Daveilorah（个人开发者/黑客松选手，做的是别人项目的提交作品，非自身项目官号发起的打新）, @IfYouMissFidel（个人meme交易KOL，非项目官号，且Elysium未证实具体部署，硬排除）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2766)：ufNext=2200, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
