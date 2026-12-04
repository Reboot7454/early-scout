# RESULT R2439 — Discord alpha 每小时补漏

- 时间：2026-12-04 14:17 CST（Asia/Shanghai）
- 模式：discord-alpha-40 增量补漏（HARDCAP 250，从当前往回扫）
- DeepSeek：HTTP 401（invalid api key，尾 437d）→ 本地兜底，未用高成本模型，dsFallback=true
- 浏览器：已登录 Discord（Reboot.Btc），loginOk=true，无登录墙
- 面板：https://reboot7454.github.io/early-scout/
- notify=true（本轮真有新收录）

## 频道 lastSeenByChannel（CST）

- #alpha-3-new-accounts：2026-12-04 13:58（未追上 cutoff 2026-11-28 22:54；oldestReached 2026-12-04 04:47，capped）
- #alpha-1-backup：2026-12-04 14:00（已追上 cutoff 2026-11-28 22:55）
- #smart-accounts-tracker：2026-12-04 14:06（未追上 cutoff 2026-11-28 22:23；oldestReached 2026-12-02 14:47，未 capped 但窗口未到 cutoff）
- #alpha-1：2026-12-04 14:09（未追上 cutoff 2026-11-28 22:55；oldestReached 2026-12-02 10:57，capped）
- 全局 lastSeen：2026-12-04 14:09
- Spidey：#alpha-1 本窗口有发卡（156 Spidey + 94 Twitter Follow Monitor / 250）

## 读卡

- cardsAfterCutoff=987，unique handles=814，已在库 81，高粉≥3000 跳过 243，keep 490，产品线索短名单 97
- 本轮未填 11/23 leftover 与 11/15 更早积压（out of scope）
- 新缺口（本轮 HARDCAP 未覆盖）：alpha-3 2026-11-28 22:54→2026-12-04 04:47；smart 2026-11-28 22:23→2026-12-02 14:47；alpha-1 2026-11-28 22:55→2026-12-02 10:57

## 清上一轮 newThisRound

- fundkit、starkchy、sentinelpq（R2430 残留；R2438 的 qsphinx 本就无该标记）

## 新收录 17（全部 focus=false）

打新 2：
1. Bad Teeth Club @BadTeethClubRH — Robinhood Chain，自称即将免费铸造；无官网、无 CA
2. Bull Sheet Society @BullSheetHQ — bullsheetsociety.xyz（Coming Soon），自称 Free Mint；无铸造钟点/CA

挖矿 1：
3. Crystal @playcrystal_ — playcrystal.xyz，自称 Elysium 挖 $HYPE/$MONTRA/$KNTQ；CA 0x7be6…6791 未 RPC 核验；不进 Elysium 栏；≠ @crystalbelt_ely

台子/Meme 14：
4. RWAX @getrwax_xyz — getrwax.xyz 回链官推，自称跨链股票代币检索/兑换
5. QSEND @qsendfun — qsend.fun 回链官推，自称量子密封 SOL/USDC 链接；$QSEAL CA at launch
6. Sonarline @SonarlineHQ — sonarline.fun，自称 Base/RH/Elysium/BNB 链上研究 AI agent
7. Firmquote @firmquote — firmquote.cc，自称 RH 链 Uni v4 ETH/USDG 坚定报价
8. Lattice Pad @LatticePad_PQ — latticepad.sh，自称 Flap/BNB 后量子发射台；≠ @LatticeSWAPS
9. Cupola @Cupola1538 — cupola1538.com，自称 Elysium 熔炉回购；不进 Elysium 栏
10. Elsewhere @Elsewhere_ely — elsewhere.locker，自称 Elysium ERC-5564 隐蔽支付；不进 Elysium 栏
11. Zyro Launchpad @Zyropad — zyropad.xyz 回链官推，自称 Zero 公平发射台、即将主网；LZ 未核验，不进 LayerZero 栏；≠ @ZyroxRH
12. PropellerFi @PropellerFi — propellerfi.com（较薄），自称 Elysium prop AMM；不进 Elysium 栏
13. ripper @ripperhq — ripper.gg，自称真实评级卡包，发射时第一包免费
14. Medix @MedixLabs — medix.wiki，自称 RH 链医疗 AI / $MDX 面板；DC 卡面 @MedixMEDCORE 在 X 不存在
15. Cloak Hooks @CloakHooks — cloakhooks.xyz 回链官推，自称 Elysium Uni v4 抗 MEV hooks；CA 0x7e22…a7bb 未核验；≠ cloak-elysium / cloakx
16. Robinpet @PlayRobinpet — robinpet.quest 回链官推，自称 RH 链宠物岛与 $RPET
17. Aethr @aethrxyz — aethrr.xyz 回链官推，自称 Elysium 无预言机借贷；不进 Elysium 栏；≠ @aethrafi

## 核验后跳过（节选）

个人/KOL/推荐、薄号无官网、已铸完 panthersociety、停车页 insidex、2020 年号 MarketcapCom、偏中期 onebnb、X 查无账号的 quanchdotxyz / namelesscash / Atlasperpetual、站点 404/503、与库内 Lethe 同产品的 getletheprivacy、仅 pump 的 meme。

## 推送与面板

见本文件同轮 commit。discordPeekDeferred=false。

推送已成功：bc8b4e31928812401fd6585ec66a9102759a52d3（bc8b4e3）→ origin/main，2026-12-04 14:18 CST。
