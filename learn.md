# 学习（开发必做）

理论树会显得笼统，是因为**只用树上已有的句子去发明设计**。树上的是根和刀；每次开发还要把这一作碰到的枝，拿到网上学一遍，再收成针对这一作的具体设计。

学 ≠ 装外库。读、想、蒸进本套或项目 rules，可以自己做。把别人的 skill 整包装进来，仍要负责人点头（A25 / [github-refs.md](github-refs.md)）。

公理：**A26 开发必学**。旧作只借鉴，学来的句子要过空名检验和「拿掉应变差」，不能把某一作的功能表写成新公理。

---

## 三步（每次开发都走完）

碰到哪几枝，就学哪几枝。新项目默认：类型 + 玩法 + 本类型还要开的枝（见 [theory.md](theory.md) 第 4 节）。改界面就学 UI+审美；加声音就学声音；不要「这套理论已经够了」跳过。

### 1. 要学什么（先写问题，再搜）

用这一作的原话写成 1–3 个问题，不要只搜品类名。格式：

- 类型是什么、主欲怎么点名才不是空名？  
- 这一枝在这种类型里，公开讨论反复出现的是哪几句可执行规则？  
- 和我们树上已有的哪一条对齐？有没有冲突？

禁止：无问题就搜「game design best practices」整页扔回来。

### 2. 如何学（自己上网，不要让负责人搜）

1. 先读本套对应分枝 + 项目 `.cursor/rules`，标出**已经有的刀**和**这一作还缺的具体**。  
2. **WebSearch** 至少两轮：中文一轮、英文一轮（或同行评审/手册名）。检索词用下面「分枝检索表」，把这一作的类型词填进去。  
3. **打开 2–4 个来源细读**（页面、手册、论文摘要、GDC 讲稿文字），不要只读书名列表。优先：可复查的手册/启发式（Nielsen、GAG、类型设计文），其次高质量设计文；营销榜单只当现象，不当公理。  
4. 每个来源摘 **可执行句**：正规则 + 什么叫失败 + 能怎么测。记下 URL。  
5. **GitHub / skill 仓库**只当索引：解决「有没有现成引擎坑/模板」时走 [github-refs.md](github-refs.md)。学设计理论不要用 `npx skills add` 代替阅读。

搜不到也要写「搜过，无合适项」，不能把搜索甩回去。

### 3. 总结思考（学完必须想，不许粘贴交差）

对摘来的句子逐条问：

- 它服务的是主欲、其它欲望，还是某一作的皮？  
- 换个类型还成立吗？不成立就留在**项目 rules**，不要升格公理。  
- 和 A1–A26 冲突吗？冲突则本套优先，或改本套并写明为什么（纠正走 [evolve.md](evolve.md)）。  
- 这一作因此要改什么：这一屏任务、必须看见/听见、系统拿掉会差在哪、测试怎么打？

输出用下面卡片。对人说话用思考后的设计，不要甩链接清单当理论。

```markdown
## 本轮学习
- 碰到的枝 / 要回答的问题：
- 打开过的来源（2–4，含 URL）：
- 学到的可执行句（各一句正规则 + 失败长什么样）：
- 思考：和本树哪条对齐或冲突；哪些只属于这一作：
- 落入设计：因此这一作具体怎么做：
- 蒸进：本套某文件 / 项目 rules / 无需（已有刀够用）
```

纯错别字、已在本对话学过的同一枝小改：卡片写「沿用本轮学习：…」即可，不必重搜。**新类型、新系统、新界面、新声音、新关卡节奏，必须重走三步。**

---

## 分枝检索表（把 <类型> 换成这一作）

| 碰到的枝 | 要学什么 | 怎么搜（例，可改） | 总结时必须想的 |
|---|---|---|---|
| 类型 / 玩法 | 这类通常卖哪口欲、满足方式有哪些、空名长什么样 | `<类型> game fantasy core loop`；`genre convention <类型> what players expect`；中文「<类型> 核心循环 设计」 | 主欲是类型本质还是某一种方式？系统拿掉差在哪？ |
| 体验 / 等待 | 这类哪里在等、怎么交代、功能是不是太多 | `game UX wait time loading psychology`；`Maister waiting psychology`；`UX honeycomb games` | 等是加载还是决策？入口是主欲还是负担？ |
| UI | 习惯、层级、点得中 | `Nielsen usability heuristics games`；`Fitts law game UI`；`game HUD information hierarchy` | 这一秒必须看见什么？会不会点穿？ |
| 审美 | 这类眼睛习惯、构图 | `game UI gestalt hierarchy`；`60-30-10 UI`；`<类型> visual language readable` | 读得清还是只好看？1 秒落点在哪？ |
| 声音 | 信息声 vs 垫乐、静音 | `game audio feedback mix priority`；`game sound design mute test`；`<类型> diegetic UI sounds` | 静音后还能懂吗？气质对得上已点名的吗？ |
| 剧情 / 文本 | 要不要故事、字怎么教操作 | `environmental storytelling games`；`tutorial text writing games one meaning`；`<类型> narrative systems` | 故事和玩法对着干吗？教程有双关吗？ |
| 空间 / 关卡 | 机位、边上、怎么递难度 | `level design readability camera`；`<类型> level pacing`；`orthographic vs perspective game` | 机位和规则一致吗？边上能做主动词吗？ |
| 手感 | 延迟、反馈通道 | `game feel 100ms feedback`；`juice game design`；`<类型> input buffering coyote` | 主动词在最顺手的输入上吗？高频事件有没有乱停顿？ |
| 难度 | 教学、心流、助力 | `flow channel game difficulty`；`teach test twist`；`<类型> onboarding difficulty` | 死了知道为什么吗？是不是把 UI 当难度？ |
| 社交 | 公平、沟通、主欲还是热闹 | `multiplayer design fairness ping no voice`；`Bartle types not obligations` | 拿掉别人主欲差了吗？只靠语音吗？ |
| 通道 / 文案 | 色盲、静音、翻译膨胀 | `game accessibility guidelines`；`UI text expansion localization 30%` | 只靠颜色吗？换语言按钮裁切吗？ |
| 商业 | 自愿、失败、广告时机 | `opt-in rewarded video game UX`；`soft fail game design` | CTA 是能力还是「看广告」？ |
| 货架 / 平台 | 谁在哪玩、这一店什么分辨率 | `itch.io HTML5 <类型>`；平台官方文档 | 差异化只赢一点吗？ |
| 引擎坑 | 点穿、导出、字号 | `Cocos 3 Label UI_2D`；`HTML5 iframe itch` | 是理论问题还是工程问题？工程不升格公理。 |

一次不要十二枝全学。**本轮改动碰到的 + 类型必开的**，学透 2–4 个来源。

---

## 和另外两件事的分工

| | 干什么 | 要不要点头 |
|---|---|---|
| **本文件（学习）** | 为这一作把树用具体 | 读和思考：不要。蒸进本套公理：按 [evolve.md](evolve.md) |
| **市场简报** [market.md](market.md) | 谁在哪玩、竞品、差异化一点 | 方向要负责人认 |
| **GitHub 短表** [github-refs.md](github-refs.md) | 装不装模板/skill | **要**点头才装 |

学习可以否定「再抄一个系统」；不能代替 Play+Look。

---

## 反模式

- 理论树上有句子就不搜了  
- 搜完把文章粘进对话当设计  
- 把某一作的关卡表、键位、公会学成公理  
- 让负责人自己去搜  
- 用安装全家桶代替阅读  
- 学了不思考、不落入这一作的可测设计
