# RESULT R3825

- 时间：2027-01-02 01:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 105.27 -> 105.251 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2161 -> 2211 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=31 nonNft=27 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2989542)

## 新收录 (2 张)

- orvynmeme｜ORVYN｜@orvynmeme｜打新｜focus:false｜links.x=https://x.com/orvynmeme｜官方账号自主发布免费 mint（2,066 个钱包、24 小时窗口、Ink 链），项目仍处极早期且仍可参与，符合新收录两条门槛
- autarksxyz｜Autarks｜@autarksxyz｜打新｜focus:false｜links.x=https://x.com/autarksxyz｜项目官号在 11-20 新建，4 条推文极早期且有独立官网；首期 Night Carrier 于 12-30 开盘并 108/108 mint out，后续 Set 仍在发行，属极早期打新项目。

## 观察 / 拒绝

- watch (6): @etheravoid（12-31 新建官号，有独立官网和项目定位，但目前 0 条推文，无文字或图片预告，无法确认为有效 mint 或预售，因此先列入观察，待其发布官方预告后再判。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Pre-TGE 营销基础设施项目，$LCI TGE 定在 2027 Q1，Season 1 空投进行中至 1 月中且 closed beta 开放，仍可参与且处于极早期阶段。）, @UseLayerOS（X Layer链上桌面产品，已发$LOS并有回购，属已上线产品而非极早期打新。）, @turretobelisk（X Layer发射台，$TURRET已上线并有交易量，属已开盘项目，非极早期。）, @caissonone（X Layer发射基础设施，$ONE已上线并持续回购销毁，属已开盘项目。）, @0xNickBuilds（Ink链NFT发射台Sumi创始人个人号，预告重大更新但无具体mint钟点，暂列观察。）
- reject (25): @yotdog69（这是项目创始人 Yot 的个人号，推广的是已经运营多年的 Fugz 藏品品牌（2027 年扩张 deck 与商务合作），并非新项目的官方账号，也不是仍可参与的早期打新）, @networkingking0（内容创作者的个人账号，推文在讨论赚钱话题和举办 X Space，与加密打新无关）, @blueshirt666（前 Binance、麦肯锡背景的个人 KOL 账号，推文内容都是新年祝福和行情感想，并非项目官方账号）, @whatthedeck_（这是个人账号，推文只是转发或参与他人项目（usefablers 白名单、ink20 邀请码、BlockBond 免费 mint），不是项目官方账号）, @wagmidevsol（这是开发者个人账号，相关代币的 pump 合约已经上线交易，而且内容侧重用 Blood 语言开发游戏和多人体力 SDK，属于游戏或基础设施，不属于早期打新）, @davince81（个人账号在推广其担任顾问或创始成员的项目（Wooblz 抽签名单、Yoodles 宠物 mint），并非项目官方账号，官方信息应看项目自己的账号）, @SavitardaGod（这是 NFT KOL 个人账号，推文只是在支持第三方 @hey_its_doodoo 项目，并非项目本身发布）, @Rushpickio（该项目已经发行代币并上线运行（CA 已公布、多轮奖金已经结算、并且已经公布赢家），属于已经上线的博彩或游戏类，不属于早期未开盘的打新项目）, @stockstreet（这是美股小盘股行情推送的机器人或个人账号，与加密打新完全无关）, @Treggs6（个人号（Treggs，Seedplex 相关），推文多为个人观点与评论；所提 Launch to Seed 项目另有官号，因此不建卡。）, @ZKProofport（GIWA 上基于 ZK 的隐私和合规基础设施（Noir、mopro、Dojang、EAS 集成），属于基础设施，无代币或 mint 参与窗口。）, @DogiDrc20（2023 年 3 月发行的 DRC20 代币，现已有 1.1 万+ 持有人，属于已上线老项目；仅生态和路线图更新，无新打新窗口。）, @kaleidoswap（比特币 RGB 跨链与兑换产品已在主网上线，并已在 Chrome 商店开源发布，974 推文的成熟项目，无代币发行或 mint 窗口。）, @inkrouters（Ink 上做私有推理的 AI 基础设施（MCP 服务、加密 prompt 和 USDC 结算），目前没有代币、mint 或公开发行窗口，属于基础设施类项目，因此不收录。）, @LiquidiumFi（跨链借贷协议，已有成熟产品和年化借贷数据，2025 年起运行，属老项目，没有新的代币发行或 mint 窗口。）, @Leanboysol（该账号关联 Solana 上的 Game Boy 硬件项目；项目已发币上线（pump.fun CA 已公开），硬件已接单、主网签名已上线，还开放了 bug bounty，属于已发币且已落地的非打新标的。）, @TheAntAcademy（NFT教育/研究类KOL号，非项目官号，无打新或发射行为。）, @alexgausman（个人号，Autarks项目已mint out并开放交易，非极早期。）, @khrachvik（政治评论个人号，与加密打新无关。）, @EMPEROR158519（TapeOut生态KOL/内容号，非项目官号，无打新动作。）, @scout_sensei（产品发现/投票板网站，非加密打新项目，无官号推文。）, @xing8047（TapeOut生态个人KOL号，仅转推，非项目官号。）, @RealCashpig（个人KOL/像素艺术家号，内容为抽奖、Space预告与给他人NFT道贺，无自己新项目或官方发行信号。）, @0x_in4nn（个人推广号，仅转推他人内容并宣传已发币的$BEM/TapeOut，非新项目官方推特。）, @cryptolution101（YouTube数据型新闻KOL，发布Runes、比特币链上资讯与行情，不是任何新项目官方推特。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3826)：ufNext=2211, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
