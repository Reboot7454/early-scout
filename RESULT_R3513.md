# RESULT R3513

- 时间：2026-12-26 11:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 130（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 114.162 -> 114.159 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2146 -> 2196 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=20 nonNft=19 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=36)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=419, bytes=2997079)

## 新收录 (2 张)

- hashempiregame｜Hash Empire / TERNYVA｜@HashEmpireGame｜挖矿｜focus:false｜links.x=https://x.com/HashEmpireGame｜官号极早期（tw=37, fwing=52），最新推文公开招募闭测测试矿工与节点运营并给 USDT 奖励，仍可 DM 参与，TERNYVA(L1) 尚未上线。
- tryratioxyz｜ratio｜@tryratioxyz｜台子/Meme｜focus:false｜links.x=https://x.com/tryratioxyz｜项目官号当天新建(2026-12-26, tw=13, fwing=0)、有独立官网与已部署 Solana 程序哈希，属首日极早期且代币仍在交易燃烧期，可参与。

## 观察 / 拒绝

- watch (4): @kerlve（个人/KOL 号（@0xMiden 贡献者）发了 itia genesis 具体开盘细节，但非 itia 项目官号，官号未确认，仅列 watch。）, @skizdidlyidler（Gecoveau 创始人个人号，12-23 有过 'Coming soon!' 预告，但无项目/合约细节且非项目官号，需核实后再判。）, @Qavvixyz（官方号极早且迭代快（Solana 后量子签名、开源 Launch Guard），但属基础设施且当前无 mint/预售等可参与入口，列入观察。）, @dogdatabtc（是 $DOG 官方生态项目号（Bitcoin 数据终端 + DOG CITY 任务），但依托已上线老币 $DOG，且无自身新 mint/预售，先列观察。）
- reject (22): @WilliamZhu3541（个人开发者号，仅发布开源 3D 地图 OpenCities 进展，无代币、铸造或开盘计划。）, @colintluce（个人生活号（@basistheory），推文为旧金山吐槽与生活闲聊，无项目预告。）, @Mahoragapolymat（个人 vibecoding 号，虽被 Discord alpha-1 捕获，但原创推文无任何项目、铸造或等待名单信息。）, @wslhca（NFT 收藏者个人号，推文均为转发他人项目（BLOCKBOND 免费 mint、ink20 邀请码），非项目官号。）, @astra_hood（Robinhood Chain 动漫 PFP 集合，7 月已完成 mint 并进入持有者运营阶段，属已上线老项目。）, @offixialOlawale（个人 NFT 玩家号，内容为晒 mint、行情与互动，非项目官方账号。）, @0xAvii1（社区管理员/个人交易号（管理 @SeizeCTRL 等），无自有项目或铸造预告。）, @dilgsy（BAYC 藏家个人号，内容为晒 NFT 与闲聊，无任何项目或铸造预告。）, @TheCryptoPills（2021 年起的成熟 NFT 系列（Crypto Pills / Bitcoin Ordinals Pills）持续在售，非极早期新 mint，属已上线老项目。）, @AnubisLayer1（Anubis Chain 主网已于 4 月上线、称交易 2.8 亿笔、账户 200 万，属已上线多时的 L1，非极早期。）, @Rafacampos271（个人 $DOG 社区粉丝号，转推为主，提及的 fan-made 游戏非其官号项目，非项目官方推特。）, @MichaKlein1（艺术家 Micha Klein 个人号，转推为主、更新稀疏（最新原创 06-13），非极早期项目官号。）, @Jova_Beta（$DOG 社区个人推广号，$DOG 为已上线老 meme，推文为音乐视频/节日祝福宣传，非极早期。）, @ThaCryptoSaiyan（加密说唱歌手个人号，推 $DOG 主题 MV 与音乐，非项目官号、非极早期。）, @J72MeDia（足球集锦剪辑个人/工作室号，与加密打新无关，无项目与官网以外加密线索。）, @Avimanyutwt（个人号自称 stealth mode 无任何项目实体、官网或代币线索，内容为工具优惠与闲聊，无法参与。）, @3d_punk（2021 年起的老 NFT 艺术家个人号，最近推文是行情闲聊，只是旧合集的 Phase2 whitelist，不是新项目早期发行。）, @bitcoin2themars（TapeOut 生态个人 KOL 号，内容是 TapeCode/TapeOut 打卡宣传，非独立新项目官号，不算新打新候选。）, @Jiajia_OKX（OKX 官方社区大使/品牌经理个人号，内容是 X Layer 抗量子科普与直播抽奖，属成熟平台官方人员号。）, @xiaozhanyangx（TapeOut 生态个人开发者号，发布自研 TapePing 客服产品，属个人工具开发，非新项目代币发行。）, @EMPEROR158519（TapeOut 社区个人/分析号，转发为主，内容是生态月报与红包互动，非独立新项目官号。）, @xing8047（个人号转发为主，唯一原创是游戏「烈日王城」充值返利拉人（充值 ≥100U 入群返 40U），属游戏/拉人头盘，不收录。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3514)：ufNext=2196, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
