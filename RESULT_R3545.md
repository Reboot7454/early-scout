# RESULT R3545

- 时间：2026-12-27 03:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 113（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 42）
- GetXAPI: balance_total 113.422 -> 113.414 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 629 -> 679 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=14 nonNft=13 | keywordSentToDs=11 | nonKwSentToDs=10 (probed=26)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=419, bytes=3001637)

## 新收录 (3 张)

- trilogue-nft｜INKTRILOGUE｜@trilogue_nft｜打新｜focus:false｜links.x=https://x.com/trilogue_nft｜项目官号官宣 Ink 链 AI 评委选画 NFT 活动，白名单/候补参与方式明确，仍可 0.00055 ETH 入场，属极早期可参与新收录。
- mak10707mobile｜Robins On Hood｜@Mak10707mobile｜打新｜focus:false｜links.x=https://x.com/Mak10707mobile｜项目官号与官网明确 Robinhood Chain 上 15,000 个 Robin NFT 首发（850 免费、14K 售 $3.50），极早期仍可参与，符合新收录两条。
- cyborgcoincyb｜CyborgCoin CYB｜@CyborgcoinCYB｜挖矿｜focus:false｜links.x=https://x.com/CyborgcoinCYB｜项目官网（官号）确认节点注册已正式开放、10 万 CYB 空投任务即将公布，仍可参与，符合新收录口径。

## 观察 / 拒绝

- watch (2): @0xwillypicky（本号只是替 @robi20app 派发 GTD 名额的第三方账号，官号本身未在此核实，先观察不建卡。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官网（官号）确认 DogeOS 测试网全面开放、可立即创建并交易代币，属极早期发射台且仍可参与。）
- reject (16): @OfficialZeroFi（跨链桥/封装资产基础设施，zXMR 已在 Uniswap、Hyperliquid 交易、节点质押运行，ZFI 早已流通，属已上线老项目非新打新。）, @celar_cc（机密计算基础设施公司，推文为纽约/吉隆坡展会与圣诞活动，无代币、无 mint 或白名单参与入口。）, @corgil（个人 KOL 号（CorgiCalls 站长），内容为空投/项目点评，非项目官方推特。）, @Kore313xo（个人创意/造型师账号，内容为派对与日常，与加密打新无关。）, @dawidbogusz0（个人号，内容为波兰股票指数权重分析，非加密项目官号。）, @0xLurpis（个人中文 KOL 号，推文为 AI/行业评论与日常，非项目官方推特。）, @NFTNovaHQ（个人 CM/合作推广号，内容为替他人项目做 GTD 抽奖，非项目官方推特。）, @lakzonevn（第三方每日 mint 日历/alpha 聚合号，只整理转发他人项目，并非项目自己官网（官号），无自身发行。）, @DebotZHT（Debot 的中文子账号，主产品已上线运营并接入多条链与发射台，属已上线老项目而非新发行。）, @Debot_Official（2021 年即成立的老牌链上交易工具，UNI 钱包已上线，属工具/基础设施类已上线项目。）, @Riderlxx（个人 KOL/alpha 分享号，内容为行情吐槽与空投复盘，自身未发行任何项目。）, @DefinitiveFi（2022 年成立、产品已在 14+ EVM 链与 Solana 上运营的成熟交易终端，非极早期项目，也不属于 Elysium 生态。）, @EMPEROR158519（个人加密分析师/社区成员号，主要是转推和宣传 TapeOut 生态项目，非项目官网（官号）。）, @madebyshun（创始人个人号，其 $quadra 已发币上线（无预售，全供给入池），属已发币上线且非官网（官号）账号。）, @xing8047（个人观点型 KOL 号，仅转发 TapeOut/晶体管叙事，非项目官网（官号），也无发行信息。）, @0xCat_Crypto（这是 Debot 生态个人推广账号，内容为 DEX 钱包功能宣传与抽奖，非新项目官号、无 mint/预售事件，不属于打新候选。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3546)：ufNext=679, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
