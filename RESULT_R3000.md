# RESULT R3000

- 时间：2026-12-15 14:56 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 18.1 -> 17.902 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1432 -> 1482 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=62 nonNft=56 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=377, bytes=2816966)

## 新收录 (3 张)

- solanadefai｜DefAI｜@solanadefai｜打新｜focus:false｜links.x=https://x.com/solanadefai｜极早期官方账号（tw=1、fwing=3、关注7），官号用视频说明项目定位，按纯视频预热的早期官方账号必须收录规则收录；没有 mint 钟点不影响收录。
- roguesyndicate｜Rogue Syndicate｜@RogueSyndicate_｜打新｜focus:false｜links.x=https://x.com/RogueSyndicate_｜官方账号于 12-08 创建，仍处极早期；官号自发布 free mint coming soon、在 OpenSea、Robinhood 上发售、白名单现已开放，仍可参与；没有具体钟点，也不影响收录。
- erafun｜era.fun｜@erafun_｜台子/Meme｜focus:false｜links.x=https://x.com/erafun_｜极早期官号发布 Day Zero 预告，官网已上线，Robinhood Chain 新项目可参与关注。

## 观察 / 拒绝

- watch (2): @clankerterminal（官方账号于 12-14 创建，一天内发布 57 条神秘 AI 人格短句；没有官网、产品说明或任何 mint、白名单线索，也没有媒体预热的证据，因此先列入观察（下轮重新判断）。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Tolly Labs 推出 Bitcoin RGB 发射台，Signet 测试网 v1.3 已上线且可参与试用。）
- reject (29): @0xhimark（个人账号，发 milady 梗图、launchpad 吐槽和 sanko quest 互动，没有自有项目的官号预告或参与入口。）, @realfi_co（已上线并运行多时的项目（USDrf、sUSDrf 市值 320 万美元、EVM 上线、APY 10.5%），不属于极早期可参与打新。）, @BitshiftEnt（这是体素风游戏与 NFT 工作室，内容是游戏美术与周边，按规则游戏项目不予收录，且没有打新参与入口。）, @iiamjeph（个人 KOL 与 AI 内容账号，发布 AI 工具清单、Grok 视频作品与提示词比赛，没有项目官方账号的预告。）, @jpomie（这是 PayPal 支付高管的个人账号，发布的是 agentic commerce 行业评论，不是项目官方账号。）, @robertjfclarke（这是创始人个人账号（@QbitDotOrg、@Satflow），内容为 Ledger taproot 安全事件评论，无新项目官方账号的预告。）, @divikkk1（个人开发者账号，已自行在 pumpfun 发行 $LAST（合约 5o84…pump）并锁了 dev 钱包，属于已发币上线，按规则不收。）, @LayerZero_Labs（LayerZero 已发币上线，属成熟项目主体账号，非极早期打新。）, @bitflow（Stacks 上成熟 DEX，已上线运行多年，不符合极早期。）, @Se_gunMM（个人挖矿/推荐链接账号，非项目官方号。）, @crypto_ninjas（加密新闻媒体号，非可参与打新项目官号。）, @pantheonvaults（Creator Index Vaults 已上线并超90个金库，非极早期项目。）, @caleb_banister（LayerZero 联创个人账号，非项目官方号。）, @GraniteBTC（Granite 借贷协议已上线并运行积分计划，非极早期。）, @arilitan（LayerZero 前高管个人账号，非项目官方号。）, @PinkBrains_io（DeFi 研究与媒体账号，非项目方，既无代币发行，也无任何 mint、预售或 whitelist 预告，因此不符合新收录条件。）, @amiasmg（QED 风投投资人个人号，内容为 fintech、AI 观点，无项目发行，也不符合新收录条件。）, @QEDInvestors（老牌 fintech 风投机构官号，只发布行业报告与播客，无任何代币或打新动作。）, @VelarBTC（2023 年起的老项目，$VELAR 已流通，刚经历 PerpDEX 被攻击事件，无新的早期打新机会。）, @Bakxys（LayerZero Labs CBO 个人号，ATLAS 已上线，个人观点贴无极早期发行线索。）, @one_bns（Stacks 上 BNS 身份域名社区，2023 年起运营且名称与代币体系已存在，属于成熟老项目。）, @blakecduncan（Alchemy 工程师个人号，内容围绕后量子、政策与基建研究，无项目发行。）, @ArkadikoFinance（Stacks 上 2021 年就存在的稳定币协议，产品与代币早已上线，属于成熟老项目。）, @LoopScale（Solana 借贷协议，已上线运营多年，近期有 API 攻击与金库暂停事件，不是极早期新项目。）, @HalseyHuth（Moonpay 与 PayBox 相关个人号，内容为 AI agent 工具讨论，无项目发行或打新线索。）, @PayBox（2024年已上线的AI Agent钱包/支付产品，45K粉且开放下载，属成熟基础设施，无代币/铸造/白名单等极早期参与入口。）, @omniriskio（AI 加密风险分析产品，3565 条推文且多为旧内容营销，无代币发行/mint/白名单等极早期可参与信号。）, @MaHaDi71Dm（个人 KOL 聚合号，仅搬运免费 mint/空投任务与返佣，非项目官方账号，按规则个人号不收。）, @ryanzarick（LayerZero 联合创始人个人账号，ATLAS/Zero 已上线，属个人号且非新发行，按规则不收。）
- 404/失效 (3): @marygooneratne, @RobinhoodCrypt, @Segunmm
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3001)：ufNext=1482, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
