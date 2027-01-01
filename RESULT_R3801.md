# RESULT R3801

- 时间：2027-01-01 13:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 157（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 107.754 -> 107.752 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 961 -> 1011 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=75 nonNft=71 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=3 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2997522)

## 新收录 (1 张)

- straxisxyz｜Straxis｜@straxisxyz｜打新｜focus:false｜links.x=https://x.com/straxisxyz｜极早期官号（发推22、关注51）亲自宣布 $TRAX 上线 X Layer，持币可免费 mint AXIOM，仍可参与。

## 观察 / 拒绝

- watch (1): @InkBoundsNft（零推文、无官网，仅bio描述1000个Inkbound，无官号预告，暂列观察）
- reject (31): @PantheonInc（机器人/物理AI研究机构，非打新项目，无代币或mint预告。）, @BearGrizzzy（个人KOL号，推文为转发mint链接与空投推广，非项目官号。）, @GeneralWeigs（个人KOL号，内容为NFT收藏与转发他人mint，非项目官号。）, @Digtownxyz（浏览器小游戏项目，已发币上线并relaunch，属游戏类不收。）, @conesdotfun（无任何推文与简介，无法确认项目定位或官号预告。）, @collectible（个人交易KOL，内容为Pumpfun喊单与返佣推广，非项目官号。）, @Phil_Holland（个人号，内容为Grok/个人web app与日常，非打新项目官号。）, @coleJJ3（韩语AI创作者个人号，内容为AI视频制作，非加密打新项目。）, @alexandrafted（个人KOL号，内容为日常与身高互动，非项目官号。）, @dougen_btc（个人Ordinals收藏者，内容为转发与个人观点，非项目官号。）, @leftclickbuynft（成熟NFT艺术家/项目方，已发多期免费claim，非极早期新打新）, @lean（无任何推文、无官网、无项目信息，无法判断为极早期项目）, @Treggs6（个人KOL号，讨论Launch to Seed等话题，非项目官号）, @sonsofsatoshi0（Bitcoin Ordinals老项目，2024年创建，已上线，非极早期）, @clanker_world（成熟代币发射台，已上线运营，非极早期）, @luciaprotocol（已发$LCI空投、TGE Q1 2027，属已上线/老项目，非极早期）, @TheAntAcademy（NFT教育/研究KOL号，非打新项目官号）, @BOCCHI_GDL（日本偶像团体官号，与加密打新无关）, @jialol1（中文交易员KOL个人号，分享行情与项目解读，非项目官号）, @feeldotcash（股票/预测交易 App 已全平台上线运营一年，属成熟产品，非极早期打新机会。）, @ZimbabweReview（津巴布韦经济/税法新闻媒体账号，与加密打新无关。）, @cournotprotocol（已上线的 AI 预言机基础设施，有 1.47B 名义规模数据，无新代币/mint 可参与。）, @goldskyio（区块链索引基础设施，且近期披露安全事件，非极早期打新项目。）, @alliumlabs（机构级链上数据平台，产品成熟，无任何打新或早期参与机会。）, @deBridgeFinance（账号简介明示已迁移至 @debridge，为废弃号，且项目成熟上线。）, @squidrouter（成熟跨链路由项目（2022 年至今），仅提到 2027 年 App 计划，无代币/mint 可参与。）, @privy_io（钱包基础设施服务商，2 亿账户规模，属成熟基础设施，非打新标的。）, @pimlicoHQ（智能账户基础设施服务商，产品已上线多条链，无早期参与入口。）, @QuickNode（成熟区块链基础设施平台，非极早期打新项目）, @chainstackhq（成熟节点服务商，非极早期打新项目）, @cantinasecurity（安全审计基础设施公司，非极早期打新项目）
- 404/失效 (1): @MayanFinance
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3802)：ufNext=1011, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
