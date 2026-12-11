# RESULT R2815

- 时间：2026-12-11 17:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 13.207 -> 13.053 | spendUsdEst≈0.1540
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1533 -> 1583 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=423, bytes=3203738)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @Qsantabald（$QSANTA 已发 CA 可交易，属已上线 meme，非未开盘新项目）
- reject (33): @o2dotapp（o2 是已上线运营的链上 CLOB 与 Turbo 自营交易产品，非极早期打新。）, @MuseByMonday（艺术家个人号，发 Pharos 相关创作图，非项目官号打新。）, @draper0x（创意工作室创始人个人号，讨论创作与叙事，无打新信息。）, @petertherock（数据研究型 KOL 个人号，发 Monad 数据，非项目官号。）, @carolinwend（Pantessa 团队成员个人号，产品官号为 @askpantessa，个人号不收。）, @dawidsnyders（Kamino 团队成员个人号，几乎全为转推，无打新信息。）, @parkonchain（Cosmostation 等联合创始人个人号，KOL 讨论，无打新。）, @0xbenito_（前 Binance/Mantle 成员个人号，KOL 风格，无极早期项目。）, @kartojal（Polymarket 开发者个人号，谈 AI/硬件，无打新信息。）, @nick_pennie（Helius 联合创始人个人号，属基础设施方，非打新项目。）, @signyxtech（新代币情报/信号订阅工具，非打新项目本身，且无官号预告可参与动作）, @Dogepay_DRC20（DRC-20 老项目已发币上线，非极早期打新）, @FireblocksHQ（机构级基础设施老牌公司，非极早期打新）, @DiscoveryAlert（股票/矿业行情资讯订阅，非加密打新）, @DeVinci__Bot（交易信号机器人/工具，非打新项目发行方）, @DuneFennec（零推文零信息，无法判断项目）, @GIWABYUPBIT（已发币上线并有二级买卖，非极早期可参与打新）, @flarememecoins（Flare meme 币检查/资讯号，非打新项目发行方）, @BitcoinPuppets（老牌 NFT 社区账号，非极早期打新）, @newonpolsia（平台新用户公告聚合号，非打新项目，且内容杂乱）, @lakzonevn（每日 mint 日历聚合号，非项目官号，本身无可参与发行）, @NoosProtocol（NOOS 已发币并运行主网排放与 DEX，非未开盘极早期）, @medialane_io（已上线运营的 Starknet NFT 市场/发射台，无新发行或未开盘动作）, @Frogtoshi_（个人号，所属 Bitcoin Frogs 为 2023 年老 NFT 项目）, @Firelightfi（Flare 上已上线运行的 DeFi 保险协议，非极早期发行）, @ConnorSullie（项目高管个人号，非项目官号）, @anakintrading94（散户交易 KOL，非项目官号，无发行）, @SKY_UPz（游戏内容创作者，与加密发行无关）, @DX_VAI_（KOL 推广号，非 TapeOutWorld 官号，仅喊单 $BEM）, @stabledash（这是Stablecoin创始人访谈播客媒体号，不是打新项目官号，也不处于极早期可参与阶段。）, @EMPEROR158519（这是中文KOL/社区号，发TapeOut推广和喊单内容，并非项目官号。）, @thebarox（个人KOL号吹Leptonpad，非项目官号，低关注无独立项目定位。）, @blmario669（中文加密KOL新闻评论号，发行业八卦与解读，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2816)：ufNext=1583, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
