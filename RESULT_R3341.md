# RESULT R3341

- 时间：2026-12-22 18:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 79（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 2、Mentions 2 + 候选复核 38）
- GetXAPI: balance_total 118.045 -> 117.962 | spendUsdEst≈0.0770
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2897 -> 2947 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=10 nonNft=10 | keywordSentToDs=9 | nonKwSentToDs=10 (probed=25)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2870719)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @qshift_ink（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期 Ink 链发射台官号（tw=2、fwing=5），已发带视频的 coming soon 预告，仍可参与。）, @mancomeme（有 manco.meme 域名与电报，但官号仅 1 条原创随感、无任何发售预告，暂列观察。）, @OpenAlmondHQ（账号极新但 0 条原创、无官网无简介，无法确认项目，仅列观察下轮重判。）
- reject (16): @hk4788（无任何原创推文与项目定位，仅个人多链交易者账号，非项目官号。）, @moto_the_shadow（2000/2000 免费 mint 已售罄，进入 reveal 阶段，不再属于极早期可参与。）, @hie_crypto（日本个人持币者 KOL，仅评论 $総 meme，非项目官方账号。）, @SOUCATnnws（明确自称粉丝号，且 $SOU 代币已在 pump 上线，非官号非新项目。）, @BhushitAgarwal（Circle 员工个人号，讨论 AI 与硬件验证，无任何打新项目信息。）, @SpaceSRM（太空遮阳科研机构非营利号，主营研究与周边商店，非加密打新。）, @hotdogbebrave（个人生活故事搬运号，无任何加密或项目信息。）, @perptools（DEXTools 官方永续 DEX，$TOOLS 已发币并申请 CMC 上架，属成熟项目，非极早期可参与打新。）, @voutwallet（比特币 RGB 钱包工具（2023 年至今持续运营），无 mint/首发行预告，属基础设施而非极早期打新。）, @Testnetly（测试网教程聚合平台，每日转发各家 testnet 指南，自身无发行/预售预告，非极早期参与标的。）, @energy_0x（个人 AI/视频创作者号，内容为提示词与互推引流，与加密打新无关。）, @xing8047（中文 KOL 个人号，主推 tapegame 链游分销充值返利，属游戏拉新且非官号。）, @cryptomedics01（Web3 社区经理个人号，推文为日常吐槽与互推，无项目发行或预售信息。）, @EMPEROR158519（个人社区成员号，仅转发 TapeOut 宣传与第三方 Circuit Finance 文章，官号无自有发行预告。）, @xlayer（0 推文 0 关注、2014 年建号的空壳账号，与 X Layer 官方撞名且无任何公告或参与入口。）, @zh（个人开发者技术号（2007 年老号），内容为 AI、Rust CLI 钱包与 XMPP 工具分享，无项目发行线索。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3342)：ufNext=2947, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
