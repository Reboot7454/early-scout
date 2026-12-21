# RESULT R3301

- 时间：2026-12-21 21:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 48（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 1 + 候选复核 22）
- GetXAPI: balance_total 121.159 -> 121.101 | spendUsdEst≈0.0460
- smartFollow: {"calls": 17, "newHits": 7, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 897 -> 947 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2896126)

## 新收录 (3 张)

- agenesischain｜Agenesis｜@agenesischain｜打新｜focus:false｜links.x=https://x.com/agenesischain｜官方推特极早期（39粉/14推/当日建号），已上线Solana AI-Agent链的validator质押与水龙头，仍可直接参与。
- craftsdev｜Crafts｜@craftsdev｜打新｜focus:false｜links.x=https://x.com/craftsdev｜项目官方推特，Solana早期私募市场平台，正在开放Apply/Request Access申请，仍可参与。
- ai-sea｜AI SEA｜@ai__sea｜打新｜focus:false｜links.x=https://x.com/ai__sea｜官方推特极早期（31粉/1推），官号自宣OpenSea FREEMINT SOON并让转发留EVM地址，免费mint仍可参与。

## 观察 / 拒绝

- watch (1): @qshift_ink（极早期Ink链发射台官号（bio称可发币+DeFi），但零条原创、仅1条转推，无预告，暂列观察。）
- reject (7): @ValorValhalla（个人KOL账号，反复推荐$Moonboy/$BC/$Velta等已发币代币，非项目官方推特，也无新项目预告。）, @riya_mishra007（纯职场/AI技术段子KOL，无任何Web3项目、代币或打新信息。）, @JotaJotaFly（个人内容创作者兼CM，旗下BlowFlyHQ为已上线老NFT系列，无新项目预告。）, @_kodziak（个人KOL账号，日常发帖转述ink生态与交易界面，非项目官方推特。）, @SaikoHamster（$SAIKO比特币符文meme币已于2024年上线并多次回归，属老项目。）, @Prathama1995（个人NFT玩家/社区成员，内容为申请各类allowlist，非项目官方推特。）, @xlayer（该号为2014年注册的疑似撞名僵尸号，原创推文0条、无官网、无任何官号预告或项目定位，仅被 @TapeLaunch 单向关注，无法确认为项目官方推特且无法参与，不建卡。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3302)：ufNext=947, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
