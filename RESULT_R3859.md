# RESULT R3859

- 时间：2027-01-02 18:03 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 100.397 -> 99.716 | spendUsdEst≈0.1450
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 744 -> 794 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2998591)

## 新收录 (6 张)

- lotlsonink｜Lotls｜@lotlsonink｜打新｜focus:false｜links.x=https://x.com/lotlsonink｜Ink Chain 1,234 只 Axolotl NFT，官号已公布 mint 细节并开放免费 FCFS 分发，仍在合作社区轮次中，极早期可参与。
- landlineink｜Landline｜@LandlineInk｜打新｜focus:false｜links.x=https://x.com/LandlineInk｜Ink 链上 10,000 个四位数号码项目，官号以视频明确预告 $LANDLINE soon 并给出官网，极早期仍可参与。
- feralfluffnft｜FeralFluff｜@FeralFluffnft｜打新｜focus:false｜links.x=https://x.com/FeralFluffnft｜Ink Chain Fluffs NFT 官号发布视频预告并自称今日 stealth launch，极早期仍可参与。
- lodgersink｜Lodgers｜@lodgersink｜打新｜focus:false｜links.x=https://x.com/lodgersink｜Ink Chain「可居住代币」项目，官号视频明确预告 soon on @inkonchain 并给出官网，极早期可参与。
- theeldergoblins｜The Elder Goblins｜@Theeldergoblins｜打新｜focus:false｜links.x=https://x.com/Theeldergoblins｜Ink Chain 4,444 只 Elder Goblins NFT，官号明确宣布白名单已开放并可填表参与，仍可参与。
- launchonpov｜POV Launchpad｜@LaunchOnPOV｜台子/Meme｜focus:false｜links.x=https://x.com/LaunchOnPOV｜官号极早期（38 粉、2026-12 建号），自营 Solana 发射台 povpad.fun 已可用，全部代币与 GPRO 配对，仍可参与。

## 观察 / 拒绝

- watch (5): @WARexePF（WAR.exe 代币已在 pump.fun 发币上线（CA 尾缀 pump），属二级市场追入而非极早期打新，转观察。）, @luciaprotocol（官号自称营销基础设施且 2022 年建号，仅开放 Pre-TGE 空投与封闭测试，不属极早期，且偏基础设施先观察。）, @ZKProofport（GIWA 生态 ZK 隐私基础设施，持续做 Dojang/EAS 原型但无代币或 mint 预告，按基础设施先观察。）, @1417_Paradigma（2014年个人KOL号，仅自述在GIWA Sepolia做Liberty发射台，无代币/白名单/mint预告，非项目官号）, @Freedom_xch（Chia上$FRDM官号，预告HIVE/Whale Radar平台coming soon，但代币已上线交易且社群极小）
- reject (23): @violetta_noir07（账号零推文、无简介无官网，无法核验项目定位与参与方式，不满足官号预告收录条件。）, @GangMapSite（真实世界帮派地盘地图站点，非加密打新项目，无代币、无 mint 或预售预告。）, @KotNGame（像素平台跳跃游戏（Vendetta Games 发行），属游戏类，且无代币或 mint 预售，不收。）, @Spawneth（AI 机器人对战模拟游戏，已在 IMD 上线运行，属游戏类且无 mint/代币预售，不收。）, @sonsofsatoshi0（2024 年创建的比特币 Ordinals 系列，已在 Magic Eden 与 richart 市场流通，属已上线老项目。）, @D3lMundos（10,000 件 NFT 已于 2026 年 1 月完成发行并做多轮 Edition 拍卖，属成熟已发项目。）, @DogiDrc20（2023 年公平铸造的 Dogecoin 首个 DRC20 代币，已有 1.1 万+ 持币与 DAO，并非早期。）, @Asteroidcto（2024 年已发币上线的 Shiba 系 Meme 币，有合约地址与 CTO 社区，属老项目。）, @TheSuitedApes（2024 年成立的 NFT 项目，已有钱包、质押、扑克等成品并在做跨链生态，属老项目。）, @Tokenized99（个人/KOL 号，长期用邀请码推广多个手机挖矿 App，非项目官方号。）, @antseed（ANTS 代币已上线 Base 并有价格、燃烧与 AIP 治理，属已发币项目。）, @DefinitiveFi（2022年起的成熟跨链交易终端，27k关注、产品已全量上线，非极早期打新）, @vocelloapp（离线AI语音应用已上App Store并开源，非加密项目，无代币/mint）, @repponet（Reppo已有$REPPO代币与买回销毁，25k关注的AI评估基础设施，非极早期）, @MaHaDi71Dm（每日免费mint/任务聚合KOL号，非项目官方推特）, @Finance__Nomad（个人KOL抽奖号，仅发放他人项目WL/GTD，非自营项目官号）, @covetrade（cove交易机器人已上线Telegram与插件、支持25条链，成熟产品非极早期）, @kpk_io（2021年成立的链上资产管理机构，机构级金库产品，非极早期打新）, @DennisFurrer（个人开发者号，推广Elysium上PVP永续合约产品，按规则perps硬排除）, @xing8047（个人号，并非项目官号，20 条中仅 1 条原创且无任何项目/开盘信息，属于 Tape/电路 叙事 KOL。）, @uncommongoods_（个人/推广号，DMT-NAT 早已上线且由矿池分发，非极早期可参与新盘，且主体是 KOL 喊单。）, @0x_in4nn（个人 KOL/社区成员号，21 条中 18 条为转发 TapeOut/BEM 相关内容，无自有项目或参与入口。）, @NFTNovaHQ（抽奖/CM 推广号，内容为代发他人 GTD/FCFS 抽奖（PixelFeathers、Outerbank、MaskHood 等），自身非项目官号。）
- 404/失效 (1): @Lift
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3860)：ufNext=794, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
