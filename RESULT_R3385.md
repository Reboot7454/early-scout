# RESULT R3385

- 时间：2026-12-23 16:12 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.064 -> 116.057 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1980 -> 2030 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=13 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=364, bytes=2889364)

## 新收录 (4 张)

- zadi-20｜ZADI (ZADI-20)｜@ZADI_20｜打新｜focus:false｜links.x=https://x.com/ZADI_20｜官号创建仅2天、仅2条推，首发 Zcash 主网 AI 铭文 ZADI-20，免费 mint 已 live、仍可参与。
- quadstreet｜Quad Street｜@QuadStreet_｜打新｜focus:false｜links.x=https://x.com/QuadStreet_｜官号仅2推、粉丝29，Base 上像素街道项目，粘贴地址即可参与，持 desk 赚 QUADRA，代币未上线。
- thekagenft｜Kage (影)｜@thekagenft｜打新｜focus:false｜links.x=https://x.com/thekagenft｜Ink 链首个漫画风 PFP，3,333 张，官网白名单正开放且随时关闭，官号明确进入上线准备。
- mwuseai｜MWUSE｜@mwuseai｜打新｜focus:false｜links.x=https://x.com/mwuseai｜官号自宣 MWUSE-20 免费铭文 mint 进行中，极早期且可参与。

## 观察 / 拒绝

- watch (1): @Blockpaws88（极早期像素 NFT 号但无任何推文与预告，无法确认可参与）
- reject (29): @haimian_8（个人刷空投号，推文全是参与他人项目（shhhhh、ZDACTED、YAP）的领奖记录，无自有项目与预告。）, @vberg12345（bio 为空、无官网、窗口内 0 条原创推文，仅有 Discord alpha-1 捕获，无法确认项目身份或任何放开信号。）, @aaron_jiang（个人打新 KOL 号，内容为 airc-20 等他人项目教程与收益晒单，非项目官方账号。）, @0xruning_wiz（账号创建仅2天、0 条推文，bio 仅『I love the INK』，无项目定位、官网或任何预告线索。）, @MatheonAI（AI 工作记录/智能体训练基础设施，0 条推文、无代币或 mint 与参与入口，属基础设施不收。）, @ShareholderRH（慈善宣传社区页，内容为 Trump Accounts 科普与捐赠合约公示，非打新/发行项目。）, @leo1yu（个人内容创作者号，推文为个人感悟与短视频创作，无任何项目、代币或打新信息。）, @Auto_Router（AI 路由基础设施产品，已上线运营，非打新项目）, @Uni_Hexa（已上线运行的 BTC 资产 DEX，非极早期打新）, @repponet（已发币并有 buyback 的成熟项目，非极早期）, @ZKGraph（已发币上线（Solana/Starknet）的发射台，非极早期）, @halmoslabs（AI 科研基础设施公司，非加密打新）, @aynigold（黄金挖矿 RWA 项目，Gold Units 已上线销售，非极早期）, @heypcbai（AI PCB 设计工具，非加密打新项目）, @mamo（个人理财/股票组合产品，已上线，非打新）, @Testnetly（测试网任务聚合媒体号，非项目官号）, @Rates_Exchange_（已在 Base 上线交易，非极早期打新项目。）, @blankbio_（生物医药 AI 公司，非加密打新项目。）, @Tokenized99（Pi 挖矿 KOL 号，非项目官号，非打新。）, @OndoPerps（Ondo 旗下永续合约平台已上线，非极早期打新。）, @openhagenai（AI 论文解读号，非项目官号，非打新。）, @ProprXYZ（Prop firm 已运营，非极早期打新项目。）, @ethy_agent（AI 交易终端已上线运营，非极早期打新。）, @HI_0001_（已发 CA 的 meme 项目，非极早期打新。）, @0xhyperbet（博彩平台已上线运营，非极早期打新。）, @Peplord（PulseChain 行情/HEX 评论类 KOL 号，非项目官号、无任何新铸造或开盘预告。）, @xmaquina（代币化机器人票据 RCM Series 01 已上线并开放合格投资者认购，属已发行的 RWA/证券产品而非极早期打新。）, @CrusherHODL（个人区块链取证分析号（PulseChain 喊单/科普），不是项目官方号也无参与窗口。）, @KrwqCash（$KRWQ 韩元稳定币已发行并在 GIWA 测试网集成，属已上线机构项目，非极早期可参与打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3386)：ufNext=2030, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
