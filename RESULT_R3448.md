# RESULT R3448

- 时间：2026-12-25 01:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.021 -> 115.019 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2013 -> 2063 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=421, bytes=2983889)

## 新收录 (4 张)

- affine-io｜Affine｜@affine_io｜挖矿｜focus:false｜links.x=https://x.com/affine_io｜官号公开招募参与者用 agent 参与其无许可「挖矿」训练网络，下一轮 35B 训练本周末启动，仍可参与
- inkysoulsart｜Inky Souls｜@inkysoulsArt｜打新｜focus:false｜links.x=https://x.com/inkysoulsArt｜官号已公布 12-28 在 OpenSea 免费 mint（总量 2,000），WL 申请开放中，仍可参与
- blackout-eth｜Blackout｜@blackout_eth｜打新｜focus:false｜links.x=https://x.com/blackout_eth｜极早期官号（仅 1 条推文、fwing=2，Discord alpha-1 捕获）发布含 $BLACKOUT 与产品定位的预热内容
- bohr-chain｜BOHR Chain｜@BOHR_chain｜挖矿｜focus:false｜links.x=https://x.com/BOHR_chain｜官方推特，手机端零门槛挖矿仍在进行、可立即参与，尚未上所，属极早期挖矿向打新。

## 观察 / 拒绝

- watch (0): 无
- reject (30): @Agent4978（Sapiens 免费 mint 已 sold out 并在 OpenSea 开盘交易，已过可参与窗口）, @Senpai_020（NFT 抽奖与行情评论 KOL 个人号，非项目官号）, @nara_usd（稳定币支付/信贷产品公司号，近期内容均为行业科普，无 mint、预售或参与入口）, @AppleInuX（$AI 已发币上线上交易所并持续向持有人空投，属已上线老项目）, @GerardGamba（个人 KOL 号（fomo.family），内容为游戏/代币观点，非项目官号）, @Jackisnotinabox（个人号（Ink/Nado 相关从业者），发交易与游戏日常，非项目官号）, @stehendie（个人持仓分享号（Bagworker），无项目发行或参与入口）, @nadoHQ（已上线的 Ink 永续/现货交易所，3.3万粉、在跑交易竞赛，属成熟产品非极早期。）, @clanker_world（Base 上成熟代币发射台，已发币且累计发行超 150 万代币，非极早期。）, @amiasmg（QED 合伙人的个人号，发 fintech 评论，非项目官号、无打新动作。）, @tydrohq（Aave 驱动的 Ink 借贷市场，TVL 已达 10 亿美元并接入 Kraken Pro，属成熟产品。）, @QEDInvestors（老牌 fintech 风投机构官号，发布行业报告与观点，非项目打新号。）, @EtchytheAlpaca（已发币上线、10 月起持续喊单的 meme 吉祥物号，无任何新发行窗口。）, @zodl_app（Zcash 官方血统的移动钱包，产品已多版本上线运营，属基础设施非打新。）, @Bakxys（LayerZero 高管个人号，仅少量转推与评论，非项目官号。）, @avantprotocol（已上线成熟链上收益协议，TVL 1.115 亿美元并刚完成品牌改版，非极早期。）, @LayerZero_Labs（LayerZero Labs 官方号，ZRO 已发币多年，属成熟老项目而非极早期打新窗口。）, @blakecduncan（个人号，Alchemy 工程师讨论智能账户与以太坊升级，非项目官方打新账号。）, @Zclassic_cash（Solana 上 Zcash Classic 层与发射台，代币已流通并已回购燃烧，不满足极早期/仍可参与门槛。）, @kaepora（密码学家个人号（Nadim Kobeissi），以博文与观点为主，非项目官方号。）, @LoopScale（Solana 上成熟借贷协议 Loopscale，已有大额 TVL 与多期产品，属老项目。）, @HalseyHuth（个人号（MoonPay/PayBox 成员、生态 scout），内容为 AI/agent 讨论与招募，非项目官号。）, @commonwarexyz（commonware 为区块链基础设施代码库账号，以转推为主且项目已成熟，不收。）, @PayBox（PayBox 为面向 AI Agent 的钱包产品，已在 iOS/安卓/桌面/网页全平台上线，属成熟产品。）, @kleffew94（个人号（x402 合著者、前 Coinbase AI GTM），讨论 agent 界面与体验，非项目官号。）, @caleb_banister（LayerZero Labs 联合创始人个人号，零散闲聊推文，非项目打新官号。）, @Dialectic_Group（这是2020年创建的老牌加密基金/资管，内容为DeFi Bench研究活动与投研，官号并无mint/预售或可参与的极早期额度，因此不属打新对象）, @arilitan（这是前LayerZero COO的个人账号，推文以转推和闲聊为主，没有项目官号预告或预售，属个人号）, @hryhorii77（这是个人开发者号，推广的是已上线的代币化股票平台 afterbook，并非极早期官号 mint/预售，因此按个人号排除）, @PairSync（这是股票与加密永续的配对交易统计数据服务（MCP+REST），已上线的行情数据类产品，不是可参与的mint/发射项目，因此按行情类排除）
- 404/失效 (2): @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3449)：ufNext=2063, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
