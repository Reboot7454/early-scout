# RESULT R3755

- 时间：2026-12-31 14:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.636 -> 108.636 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1778 -> 1828 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=31 nonNft=30 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=content_filter) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=3012920)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @degenscenes（NFT阿尔法策展号，非项目官号，仅提供ALAN等早期线索。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上的极早期发射台（建号 1 个月、仅 23 推、fwing 6），基于 Uniswap v4 做一键发币与锁仓流动性，创作者仍可参与。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Pre-TGE 空投 Season 1 正在开放报名（120 万 $LCI，TGE 定于 Q1 2027），closed beta 仍可申请，属可参与的打新标的。）, @syntral_（建号仅 1 周、17 推、粉 48 的极早期 AI agent 目录官网，但产品已上线且无代币/预售/白名单动作，暂列观察。）
- reject (30): @RubboInk（$RUBBO已于Ink链发币上线并公布CA，属已发币meme，不属极早期打新。）, @RAIZ_75（全部为转推、无官号原创，bio挂gmgn返佣链接，属个人交易号。）, @seenaNFT（个人像素艺术家号，仅在推广他方项目@OtherkingdomNFT。）, @thenrthfox（粉丝数/关注比异常、原创0条全转推，个人艺术家号。）, @UdyHighs（个人KOL号，讨论已发行代币$STONK/$EMU，非极早期项目。）, @hiiinternet（个人生活/职业号（FonziAI招聘），无项目打新内容。）, @BitImmortal（十年老牌加密内容创作者/行情分析号，非项目方。）, @olamhi006（小体量个人号，推文仅为Web3感想与BlindKnock闲聊。）, @MatthewSchrager（传统金融从业者个人号，讨论AI与自动化，与加密打新无关。）, @FOMOportal（Hedera 上的游戏项目，$FOMO 代币与 NFT 已上线并运行全年开奖/派奖，属已发币上线的游戏盘，非极早期。）, @Treggs6（个人 KOL/从业者账号（谈论 Seedplex、Launch to Seed 等），非项目官方推特。）, @SimiWallet（钱包类基础设施，靠发帖刷量换 $SIMI，无 mint/预售/空投规则，属基础设施且低质量营销号。）, @newgodev（个人安全研究员账号，仅开源自用工具与闲聊，非项目官方推特。）, @zksecurityXYZ（密码学审计公司官号，发布 zkao、VLean 等研究/产品，属安全服务与基础设施，无代币或募集。）, @noir_wallet（隐私钱包产品（工具/基础设施），仅做版本更新与黑客松，无 mint、预售或空投规则。）, @0xTugg（个人工程师账号（讨论 ESP32、喊话 Vlad 吃梨），仅附带提及个人在做的 pair.fund，非项目官号。）, @AnubisLayer1（主网已于4月上线、已有大量链上交易与DEX量，属已上线老项目，非极早期可参与。）, @ZeroScanNet（LayerZero Zero链的第三方区块浏览器/数据看板，属基础设施工具，非打新项目。）, @SelyraLumina（个人号，内容为Web3增长策略与社区管理服务推广，非项目官号。）, @mfanyu17（个人行情分析KOL，内容为BTC/SOL/ZEC观点，非项目官号。）, @EMPEROR158519（TapeOut社区成员/内容创作者，非项目官号，无发行动作。）, @Fantoumi（个人艺术家号，内容为Shibu Doge Puppets周边与慈善，非项目官号。）, @And116633（政治时评类个人号，与加密打新无关。）, @xing8047（个人KOL号，内容为TapeOut/$BEM观点与随笔，非项目官号。）, @redemptionarcc（个人交易KOL，内容为Solana meme币喊单，非项目官号。）, @Bijon_BB（个人内容创作者，内容为行情与活动回顾，非项目官号。）, @Chinedux8ia（尼日利亚个人/地方话题号，推文只谈 Enugu 财富与生活，无任何加密项目、代币或 mint 信息。）, @0x_in4nn（自称 TapeOut/$BEM 社区成员的个人宣传号，原创极少且以转推为主，非项目官号也无自有 mint 或预售。）, @Tesla_Malaysia（特斯拉马来西亚官方账号，内容为 FSD 上线与门店展示，实体车企非加密项目。）, @AstraCoreGlobal（多链钱包+DEX 基础设施产品已上线多年运营，自身无 mint/预售或发币计划，仅借势他项目白名单。）
- 404/失效 (3): @https, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3756)：ufNext=1828, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
