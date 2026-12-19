# RESULT R3217

- 时间：2026-12-20 04:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 127.379 -> 127.225 | spendUsdEst≈0.1410
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2931 -> 2981 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2947047)

## 新收录 (5 张)

- inkulecat｜Inku｜@inkulecat｜打新｜focus:false｜links.x=https://x.com/inkulecat｜极早期官号（tw=10、fwing=5）有独立官网 inku.space 与多条视频/图片预告，$INKU 持币可获即将完成的 NFT 集合资格，仍可参与。
- inkquests｜InkQuests｜@inkquests｜打新｜focus:false｜links.x=https://x.com/inkquests｜极早期 Ink 生态官号自己预告即将发行自家 NFT 系列，早期活跃用户可获权益，仍可参与。
- inkscore｜Inkscore｜@Inkscore｜打新｜focus:false｜links.x=https://x.com/Inkscore｜Ink 链钱包评分官号明确预告 TGE（Q1 2027）与通过 launchpad 发币、给 NFT 持有者空投，仍可注册参与。
- revdriverapp｜REVDRIVER｜@REVDRIVERAPP｜打新｜focus:false｜links.x=https://x.com/REVDRIVERAPP｜官号明确预告 $REVCOIN 明年 1 月在 pump.fun 首发，仍处于早期，可以提前布局。
- battlebrosclub｜Battle Bros Club｜@BattleBrosClub｜打新｜focus:false｜links.x=https://x.com/BattleBrosClub｜官号确认 12 月 25 日（圣诞节）进行 Skrinchmas Mint，并已开放首轮 5 SOL 抽奖，仍可参与。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台官号，官网/社区已开、仍可参与，符合发射台收录口径。）, @MEFOlabs_（@MEFOlabs_ 是 Solana NFT 项目官方账号，项目已上线并有 Magic Eden 二级市场，MEFOSPIN 已可用积分/FREE spin 参与；本轮没有新的铸造，不算极早期，先放入观察。）
- reject (27): @alteperfect（个人 KOL/收藏号，发体育与买入 NFT 吐槽，无自有项目或可参与打新。）, @Ojboy2001（Web3 研究员/CM/KOL，只推广他人项目（@meetmotes 等）并抽奖，非项目官号。）, @protap67（GTD 抽奖/GTD 放号类 KOL，只推他人 NFT，无自有项目。）, @mihalisdefi801（交易员/CM/KOL 个人号，发推广码与买入截图，非项目官号。）, @mcquonalds（$MCQ 代币已上线并有合约交易，属已发币项目，非极早期未开盘。）, @A_cRyPtIc_one（KOL/早期发现类个人号，只点评他人项目（@Inkubit_nft、@PlayIdleAcres）并放 WL 抽奖，无自有项目。）, @gtfu_n_grind（Twitter Space 主持/抽奖合作号，只分发他人项目 WL 名额，无自有产品。）, @Voice1258383（中文个人短线交易日记号，记录盈亏与心态，非项目官号。）, @DeGuLa5（中文个人交易者/KOL 号，发自己的操作总结与 gmgn 邀请码，非项目官号。）, @ManekiaiX（AI 交易代理产品已上线并持续发 demo，属工具类基础设施，无 mint/预售或可参与的新发行。）, @perptools（DEXTools 官方 perp DEX，2024 年已上线并运行 Season 2 积分，非极早期且无新发行。）, @INJ_Pass（Injective 生态 Agent 钱包已上线运营，免费 mint 是 7 月旧事，当前无新发行或可参与窗口。）, @axcess_finance（链上私募信贷协议已上线（DefiLlama 超 100 万美元活跃贷款），属成熟 DeFi 基础设施，无发行预告。）, @1gateway_dev（面向 AI Agent 的付费 API 网关已上线并有主网结算统计，属基础设施工具，无极早期发行机会。）, @hypecasinocc（Hyperliquid 链上赌场已发行 $HYPEC 并上线开盘（登上 DEXScreener 榜首），属已发币上线项目。）, @Sei（该号为撞名普通账号，bio 写明与加密无关，且无任何官号原创内容。）, @ohalo（@ohalo 是美国农业生物科技公司（杏仁/草莓育种），与加密打新无关。）, @nairaprop（尼日利亚 CFD/合成资产自营交易公司官方号，属传统金融促销，不是加密打新。）, @spockwoz（@spockwoz 是个人号，发布 Corpus 项目进展，属 AI agent 基础设施；无官号铸造或发行预告。）, @SoftSyncAI（AI CRM SaaS 产品号，刚在 Product Hunt 上线，与加密打新无关。）, @PrimalsNFTx（@PrimalsNFTx 是 Solana NFT 项目官方账号，推文显示已铸造并有质押进化机制，不是新铸造；本轮仅由 MEFO 提及。）, @Nuddies_（@Nuddies_ 是已上线的 Solana NFT 集合，当前仅在圣诞抽奖送已发售 NFT，无早期铸造可参与。）, @DecentricNFT（@DecentricNFT 的 Solana NFT 已发售，推文只催拉地板价和促销，无早期铸造。）, @ThePandarianz（Solana 已上线 NFT 老项目（GEN0 已发，8391 推），近期只宣传持币者交易黄金 XAU 的效用，无新 mint、白名单或可参与动作，属老项目不收。）, @xing8047（个人中文 KOL 号，推文为 tapeout 观点转发与 tapegame 游戏返佣拉群招募，非项目官号，无首发/白名单/mint 可参与。）, @yoi_doge（个人布道号（项目官号为 @packswap_xyz），推文均是 DogeOS 科普宣传，自述在做 DEX 聚合器属基础设施，未公布 mint/白名单/首发。）, @speeddialtv（纯科技访谈播客账号（YouTube/Spotify 周更，De'Longhi 赞助），与加密打新、mint 或代币首发毫无关系。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3218)：ufNext=2981, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
