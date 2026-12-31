# RESULT R3763

- 时间：2026-12-31 18:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.523 -> 108.523 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2178 -> 2228 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=402, bytes=3008102)

## 新收录 (3 张)

- hustleonink｜Hustle Ink｜@Hustleonink｜打新｜focus:false｜links.x=https://x.com/Hustleonink｜Ink链上1500个活体NFT官号，first access名额开放中仍可参与，属极早期官号预告
- rovelend-xyz｜Rovelend｜@rovelend_xyz｜打新｜focus:false｜links.x=https://x.com/rovelend_xyz｜极早期官号（tw=6、fwing=4），X Layer 后量子借贷协议，合约已上线且可参与黑客松，符合收录。
- xrayterminl｜XRay｜@Xrayterminl｜打新｜focus:false｜links.x=https://x.com/Xrayterminl｜极早期官号（tw=6、fwing=2），X Layer 上 Xeno 生态 alpha 终端，已上线可参与。

## 观察 / 拒绝

- watch (2): @turretobelisk（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期X Layer上Uniswap v4发射台官号，官号自己发布预告且仍可参与，符合新收录门槛）, @nonfungilbearts（Ink 链上艺术 NFT 项目，官号零推文无任何预告，暂列观察。）
- reject (29): @EliasAMurphy（个人号且无原创推文，已迁移声明为防冒充保留号）, @PaXiniTech（已发币上线（$PAXINI有CA在X Layer），按门槛已上线项目不收）, @0xnag1（个人KOL号（数学PhD/Shitposter），非项目官号）, @spark888（个人中文KOL号，聊行情/打狗心得，非项目官号）, @Franky7（个人号，内容为交易/体育/杂谈，非项目官号）, @MMMusol（个人宏观/AI博主号，非项目官号）, @bibisister0508（个人/社区KOL号（BIBI一姐），互动与新年内容，非项目官号）, @sr_faucet（已发币上线（$faucet有CA，近6万持有者），按门槛已上线项目不收）, @Tokenized99（Pi Network 社区 KOL，内容为手机挖矿 App 邀请码推广，非项目官号。）, @Treggs6（个人号，讨论 Seedplex 等，非项目官号且无自身打新动作。）, @luciaprotocol（已发币 $LCI 并开启 Season 1 空投与 TGE 计划，属已上线老项目。）, @StarknetBro（Starknet 社区 KOL 号，仅发 meme 图与口号，非项目官号。）, @trapdaddyvoss（个人艺术家号，RXPUNKS 为其个人 NFT 项目且已进入 mint 阶段，非极早期新项目官号。）, @StarkMoustache（$STACHE 已上线 82 天并有 175 持有者，属已发币老项目。）, @antseed（已发币 ANTS 并运行 AIP-8 质押与 epoch，属已上线老项目。）, @DefinitiveFi（已成为跨14+链的成熟交易协议，已上线并接入OpenSea/Matcha等，非极早期。）, @greg0046（Monad生态新闻搬运KOL号，非项目官号，无自身产品。）, @noir_wallet（Zcash系隐私钱包已正式上线并迭代到v2.3.2，属成熟产品而非极早期。）, @repponet（已有代币并在做回购销毁、接近1M ARR，属已发币成熟项目。）, @AnubisLayer1（主网已于4月上线并运营9个月，属成熟公链而非极早期。）, @TheOnlyWidow（个人KOL/AMA主持号，日常内容为主，非项目官号。）, @covetrade（TG交易机器人已上线多链并接入Derive期权，属成熟工具产品。）, @kpk_io（老牌机构级链上资产管理方（2021年至今），仅预告首批期权金库，非极早期。）, @StarknetDegenz（$DEGENZ社区meme币早已发行，且账号以转推为主、无新发行。）, @mfanyu17（个人行情评论KOL号，无自有项目或发行。）, @nadoHQ（Kraken 团队在 Ink 上的一体化交易所已上线运营并持续办交易赛，非极早期新发行盘，无 mint/白名单类可参与窗口。）, @EMPEROR158519（个人 KOL/社区成员号，非项目官方推特，内容为 TapeOut 社区宣传与视频，不符合官号门槛。）, @Fantoumi（艺术家个人号，$SHIBU 早已发行并在 DogeOS 上做 dapp，属个人号/老项目，无新发行可参与窗口。）, @caissonone（X Layer 发射台已正式上线运营，官方代币 $ONE 已发行、已发射 83 个代币并有 60 万美元成交量，属已发币上线，非极早期仍可参与的新发行。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3764)：ufNext=2228, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
