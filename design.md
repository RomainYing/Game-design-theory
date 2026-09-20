# Design — Systems / GDD / UX

Read when discussing gameplay, meta, economy, FTUE, retention, or before locking a system.  
**Prerequisite**: for new project / new core loop, finish [market.md](market.md) Brief first (or state Skip reason).

## Operating mode

0. **Market Brief attached** — 差异化赌注 + 不做清单（见 market.md）；无赌注则先挑战方向
0a. **类型（A4）** — 先写玩家会把它当成什么类型；主欲按类型本质点名，不要收成某一个模式。
0b. **主欲（A2）** — 玩家口语「我这次是在 ______」。写不出 = 不准给主欲长系统。跑卡见 [theory.md](theory.md)。
0c. **想法先于具体设计（A7）** — 产品负责人先说。规则拆层、约束、出具体设计，不摊菜单、不另起炉灶。
0d. **分枝开启 + 学习（A26）** — 声音默认要设计；有菜单就有文本，故事按类型/想法；凡「在哪玩」过空间；有动作过手感；难度永远过「难在选择」；社交按类型；通道薄开。本轮先按 [learn.md](learn.md) 学碰到的枝。总图：[theory.md](theory.md)。
1. **Verdict first** (2–5 sentences): feasibility, main risk, opportunity, over-systemized? *cite market*
2. **Challenge weak design**: weakest assumption + 2–3 stronger alternatives with tradeoffs
3. **GDD / 策划案**（确认前的正式交付物，不是聊天里的「方案」）：
   - 概述 · 定位 · 支柱 · 微中宏循环
   - 核心玩法 · Meta（必须反哺战斗） · 经济 / 广告 / IAP
   - 关卡与内容 · UI 信息架构 · FTUE · MVP · 验收 · 待确认
   - 可写在对话里，或仓库 `docs/` 下的 `.docx` / markdown；新核心玩法默认出 **Word 策划案** 给东禹审
4. **Systems map** if complex: entities, states, resources, sinks/sources, coupling
5. **UX + UI pass** for player-facing surfaces → [ui.md](ui.md) / [visual.md](visual.md)
6. **Only after confirmation**: break into implementation tasks

Use MDA, loops, progressive disclosure, juice — adapt to product; do not wait to be taught.  
Follow category conventions where they reduce learning cost; spend originality on the **one** bet from the Brief.

**内核**：类型 → 主欲 → 满足主欲的方式 → 分装成系统；另可加其它欲望系统。见 [theory.md](theory.md)。手感：[feel.md](feel.md)。难度：[pacing.md](pacing.md)。直接写满足、体验、得到；不用君臣/支付比喻。

## Systems checklist

- **Job**: which player verb?
- **Loop**: input → decision → outcome → feedback in one sentence?
- **Resources**: what is scarce? conversions? dead currencies?
- **Depth vs friction**: earned mastery or menu dump?
- **Failure pedagogy**: on fail, clear next try?
- **Coupling**: cut for MVP — what else breaks?
- **Platform**: mini-game short session vs Steam depth / refund window

## Player UX checklist

- Time-to-fun ~30–60s (casual); Steam: earn purchase feel in refund window
- FTUE answers What / How / Why continue
- One new concept at a time; teach → test → twist
- HUD suppress-until-actionable; test introduction order
- Primary action obvious; secondary discoverable
- Immediate feedback on important input
- Soft-gate costly actions; deny with reason text
- Always know goal, stakes, next best action
- Name the MDA aesthetic — not vague 「好玩」

## High-signal playbook（从旧 distilled-playbook 收口）

**Hybrid-casual 建造顺序（禁止倒置）**：Hook（~10s 看懂动词）→ Session（可重复的一局）→ Meta（约 3–5 局内出现、改变怎么玩）→ Economy。Meta 救不了无聊核心。平衡 **技术成长** vs **数值成长**：后者过多核心变空，前者过少养成无意义。

**MVP Meta 切片**：一条解锁轨 + 1–2 种货币（各有职责）+ 一个 booster + 一个远期目标。先测再加 LiveOps。软货币走路；付费买速度/方便/外观。Sources ≈ Sinks；死货币与通胀是设计事故。

**itch HTML5 第一作**：产品是**这一局**。局内成长必须能读成「这局变得更能玩」。局外大养成默认不做。短局（约数分钟到一刻钟量级，按类型调）。禁止用「棋盘物理变了」冒充成长。状态打在玩家能看见的地方。成长数字优先百分比这类读得出来的台阶。战场/棋盘用满当前画面，不要把主动词挤在中轴牙签里。货架分辨率跟商店走（itch 网页试玩常见桌面宽屏，除非负责人锁竖屏）。

**经济语法**：`Sources → Pools → Sinks → Feedback`（可加合成/兑换）。问：什么稀缺？永不消费会怎样？肝/氪会怎样？

**FTUE**：一次只教一个新概念；教 → 隔离练 → 轻压力组合。Pull（状态触发）优于 Push（开场墙）。HUD 用到再出现。弱 D1 修 Hook/FTUE；强 D1 弱 D7 修节奏/Meta——不要用功能淹没烂核心。

**Juice**：放大好动词，救不了烂核心。小动作小反馈、大事件大反馈；全程满特效等于没特效。信息型反馈优先：确认 / 在哪 / 多重 / 何时。意图辅助（coyote、缓冲）保留掌握空间。

手感**跟动词同一提交**：每个玩家动作约 100ms 内至少 3 通道（视 / 听 / 体感）。逻辑可以先通，事件钩必须当天就有——后补事件比先 `emit` 贵一个数量级。

| 通道 | 要什么 | 起步数字（当命名常量，再调） |
|---|---|---|
| 视 | 非直线运动；按钮按下 squash；分数/血不瞬切 | UI 进 ease-out-cubic 200–300ms；出 ease-in-cubic 150–200ms；按钮 60ms →0.92，松开 ease-out-back 180ms；分数 count-up 300–600ms |
| 听 | 重复音必变，否则刺耳。原则见 [audio.md](audio.md) | 每次 ±10% 音高；连击/收币阶梯 `pitch = base * (1 + 0.06 * n)`，+60% 封顶，断链重置 |
| 体感 | 冲击有重量 | **漏防 / Boss / 玩家主动重击** 才 hit-stop（轻 30–40ms / 中 50–60ms / 重 80–120ms）；自动开火走线塔防的垃圾击杀**不要顿帧**。震动用 trauma 0..1、每秒衰减 1.5、`shake = trauma²`、Perlin 定向，禁止恒定振幅 `random()`；同时事件求和后 clamp 1.0；像素风 maxOffset 4–6px，否则 ≤16px |
| 形变 | 接触点为轴，不是 sprite 中心 | 起跳约 (0.85, 1.25)；软落地 (1.15, 0.85)；硬落地 (1.35, 0.65)；体积看起来守恒 |
| 预兆 | 大动作先蓄再收 | 蓄力 50–150ms；之后过冲/后坐。没有蓄力的「重击」读起来没重量 |
| 相机 | 相机是角色 | 重击 punch-in ×1.03–1.08（约 80ms 进、220ms 回）；快物要拖影才读得成速度 |

粒子按事件档位，不按「每个 tick 都炸」：落地尘 4–8；受击火花 8–15 沿法线；爆炸才 30+。**池化**，禁止每帧 alloc。HTML5 同时粒子/震动封顶。`prefers-reduced-motion` 关震动与顿帧。解谜/点选小品用短闪 + 按钮 squash 即可，不必上格斗 parry 停。

实现或复盘核心动词时填 juice 审计表（空格 = 手感债），格子见 [preview-qa.md](preview-qa.md)。不要把 [game-juice](https://github.com/jayesh-bansal/game-juice) 装成第二套 skill。

**节奏**：挑战贴着能力走；教新机制时略降再爬（锯齿）。混合休闲的难度拐点适合 **可选** 助力，不是强制墙。Steam：保护前 2 小时退款窗；难度/辅助无羞辱。

**激励视频（操作层；原则见公理 A18）**：真 opt-in、拒绝零惩罚；卡在意图点（失败/空资源/卡住）。奖励当下有用且成比例。无填充则藏按钮。预加载。频率封顶。文案跟游戏语言，不跟广告后台。

**加系统前过一遍**：[axioms.md](axioms.md) 文末过滤器。过不了就砍。

## Output templates

### 策划案（新核心玩法，确认前）

默认产出仓库 `docs/` 下的 **Word 策划案**（可另附 md）。必须含：概述、市场定位、支柱、微中宏循环、战斗、成长、关卡、角色与尺度、UI 信息架构、FTUE、数值起步、发行、MVP、不做清单、风险、验收、待确认。禁止用聊天口吻的「方案」交差。

### Idea / system review（已有支柱后的小改）

```markdown
## 市场（摘要）
- 差异化赌注：
- 品类惯例跟什么 / 故意不跟什么：

## 判断
- 可行性：
- 主风险：
- 是否过度系统化：

## 更强备选
1. …（取舍）
2. …（取舍）

## 系统结构
- 核心循环：
- 实体/资源：
- Meta 如何反哺：

## UX / UI / 听 / 空间
- 玩家任务与情绪：
- 信息层级 / 主按钮：
- 布局与心意点：
- 静音后关键信息：
- 机位与边上动词：

## GDD 补全
（愿景…待决策）

## MVP 验收
- [ ] …
```

### Screen / HUD review

```markdown
## 屏幕任务
## 信息层级（1主 2次 3辅）
## 布局方案（分区与对齐）
## 交互与方便性
## 手感
- 核心动词 3 通道？事件钩有没有？
## 声音（A11）
- 静音后关键信息？气质对得上已点名的吗？
## 空间（A13）
- 机位？边上动词？
## 视觉与心意
## 风险 / 自检
```
