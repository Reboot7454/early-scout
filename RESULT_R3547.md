# RESULT R3547

- 时间：2026-12-27 04:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 120（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 48）
- GetXAPI: balance_total 113.384 -> 113.38 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 729 -> 779 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=16 nonNft=14 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=30)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=409, bytes=2987898)

## 新收录 (1 张)

- tecitez｜SovereignCats27｜@TECitEz｜打新｜focus:false｜links.x=https://x.com/TECitEz｜该账号是 @SovereignCats27（Robinhood 链）创始人发布的官方内容：正在审核 allowlist，仍有参与入口，mint 尚未开始；它属于极早期 NFT 打新

## 观察 / 拒绝

- watch (3): @gloamlabs（这是极早期官号（tw=12、fwing=4、官网 gloam.trade），但当前只发布 Pleat 研究预览和 Raspel 白皮书，属于隐私基础设施，尚无公开 mint、测试网或申请入口可供参与）, @phasmdotfun（该账号是 2026-12-26 新建的极早期官号，bio 明确说明 AI agent 付费，但当前 0 推文，也没有官网链接、白名单或参与入口，本轮无法核实可参与路径）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期模块化发币基建，官号已确认测试网全面开放、可创建并交易代币，仍可参与。）
- reject (20): @salekper（个人号，该账号是 Sterlinglabs 创始人，本轮两条全是转推，无任何项目预告或可参与动作）, @Kore313xo（这是造型师、创意人的个人号，推文内容为派对和个人生活，与加密打新无关）, @dawidbogusz0（这是波兰股票、指数分析的 KOL 个人号，推文全是 mWIG40、WIG20 行情测算，非加密项目官号）, @0xLurpis（这是个人 KOL 号，内容是行业评论与 AI 失业话题；提到的 Bifrost、Faroo 已是上线项目，无新打新动作）, @NFTNovaHQ（这是社区经理、合作抽奖号，发的是 GTD、FCFS 抽奖转发，不是项目自身官号的极早期预告）, @pyopyopyo410（这是 PYO 插画、meme IP 个人风格号，NFT 已发放，目前仅做圣诞赠品，无新 mint 或预售预告）, @IQIM_Caltech（这是 Caltech 量子物理研究所的学术机构号，发布物理科普内容，非加密项目）, @ApexRisingio（已发币上线并持续运营的老项目（$APEX、DEX/永续/借贷套件均已 live），不符合极早期新收录门槛。）, @firstholder_eth（自动化免费 mint 收藏/捐赠账号，非项目官号且无自身 Token 或开盘可参与。）, @J72MeDia（足球集锦剪辑媒体号，与加密打新完全无关。）, @Debot_Official（已上线多时的链上交易工具（Web/TG/App 全端运行），非极早期打新机会。）, @zakk_okx（OKX 高管个人号，内容为 OKX Wallet / X Layer 基础设施动态，非新打新项目。）, @fibonacki（KOL 个人吐槽号，仅讨论 Meme 行情，无项目或开盘可参与。）, @Avimanyutwt（个人号，内容为 Devin 免费额度等杂项搬运，无自有项目或可参与开盘。）, @DefinitiveFi（2022 年即上线、27k 粉的跨链交易平台，产品成熟，非极早期项目（且非 Elysium 部署）。）, @EMPEROR158519（自称加密分析师的社区成员号，仅转述 TapeOut 生态项目，非项目官号。）, @Kelvinoyibo（个人NFT/打新KOL号，只做观点评论与免费mint吐槽，本身不是项目官号也无自营发售）, @JITUI_Bnb（个人交易员KOL，发二级选币与叙事的个人观点，非项目官号）, @xing8047（个人KOL号，只转推TapeOut生态内容，非项目官号）, @0xCat_Crypto（Debot团队成员/推广号，Debot为已上线成熟产品，属基础设施非早期新盘）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3548)：ufNext=779, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
