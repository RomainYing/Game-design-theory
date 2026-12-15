# GitHub scout（搜索归 Agent，采用归东禹）

学设计走 [learn.md](learn.md)（要学 → 如何学 → 总结思考）。本文件只管：**装不装**别人的仓库 / skill。

优先：本套 [SKILL.md](SKILL.md) 已有的蒸馏 → 再搜外部。搜到了也是参考，蒸馏进本套，不要变成第二套入口。

**吸收 ≠ 安装（A25）。** 网上「GitHub 热门 skill 整包装进 Agent」只适合还没有自己方法论的人。已有 living-game-designer：打开别人的 `SKILL.md` 读，把 1–5 条真缺口写入本套。禁止 `npx skills add <awesome> -g` 一类把几十个通用 skill 塞进来。awesome 仓库当**索引**，不当第二老板。手感数字已在 [design.md](design.md)，禁止再装 `game-juice` 当第二入口。

---

## When（必须搜）

| 触发 | 做 |
|---|---|
| 新项目 / 新品类 / 新平台（itch、抖音、Steam） | **短表**（模板 + 引擎 skill） |
| 新引擎能力、本套没有的坑（ScrollView、Web 导出、butler…） | **短表**或 1 条高匹配 |
| 续做同一项目、上次 scout 仍适用 | **Skip**，一句「沿用：…」 |
| 纯文案 / 已定稿小改 / 修一处 bug | **Skip** |

禁止把「我懒得搜」甩回给东禹。搜不到也要写「搜过，无合适项」。

---

## How

1. 先看本套与项目 `.cursor/rules` 是否已覆盖。已覆盖 → 短表写「本套已有，建议跳过」。  
2. WebSearch / `gh search`（若可用）。检索词要具体，例如：  
   - `Cocos Creator 3 HTML5 itch skill`  
   - `cursor skill <品类或引擎>`  
   - `awesome-gamedev-agent-skills` + 对应子项  
3. 先扫 [Trusted seeds](#trusted-seeds)，再扩搜。只打开匹配的 `SKILL.md` / 短 README，**禁止**把整个 awesome 仓库贴进对话。  
4. 输出下方短表，**等点头**再：clone、整库安装、把别人的 skill 拷进 `~/.cursor/skills`。  
5. 点头后真正用到的 1–5 条，蒸馏进本套对应分枝 / [axioms.md](axioms.md) / 项目 rules。

可读公开文件来写推荐理由；**采用**（装/套模板）必须等拍板。

---

## 短表（每次 scout 用这个，2–4 条，不要 20 条）

```markdown
## GitHub 候选（需你点头）
1. [owner/repo 或 skill 名](url) — 解决什么 — 建议：**只参考** / **装** / **跳过** — 风险（过期/星数刷/和本套冲突）
2. …
- 本套已覆盖、不必外装：…
- 搜过但没找到：…
请回：用 1 / 用 2 / 全跳过 / 只参考不装
```

默认建议优先 **只参考**（读完蒸馏），整库安装是例外。

---

## Trusted seeds

- Cocos debug: https://github.com/ChrisLamDev/cocos-creator-debug-skills  
- Cocos studio: https://github.com/2024KKK/game-studio-for-cocos  
- Cocos 3.x TS: https://github.com/Dailiduzhou/cocos-creator-dev-skill  
- Cross-engine list: https://github.com/gamedev-skills/awesome-gamedev-agent-skills （**只索引**；itch butler 坑已蒸进 [ship-pipeline.md](ship-pipeline.md)，不要整库 `skills add`）
- itch 单份参考（已读过则 Skip）：https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/workflows/itch-publish/SKILL.md
- UI 评测（**只索引，已蒸进 preview-qa**）：https://github.com/julianoczkowski/designer-skills/blob/main/design-review/SKILL.md — 截正在跑的画面 + 结论指向文件名；**不要**把 375/768/1280 网站断点搬进游戏
- 游戏 HUD 布局（**只索引，锚点句已蒸进 ui.md**）：https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/game-ui-ux/SKILL.md — 锚点+参考分辨率；禁止整库 `skills add`
- 游戏音频（**只索引，原则已蒸进 audio.md**）：公开「反馈对齐画面、静音测试、混音优先级、重复音要变」即可；禁止把某一中间件或某一作配器当第二入口
- 叙事设计（**只索引，原则已蒸进 narrative.md**）：公开「叙事≠最后贴字、不是每款都要剧情、教操作的字必须一义」；禁止整包装入视觉小说引擎 skill
- 多人/社交（**只索引，原则已蒸进 social.md**）：公开「规则养行为、主玩法不能只靠语音、输得明白」；禁止把某一作公会/匹配 skill 装成第二入口
- 无障碍（**只索引，原则已蒸进 access.md**）：[Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/full-list/) 当查阅，禁止整页粘进项目当已做完
- 切件动作（**只索引，原则已蒸进 feel.md**）：[dylantarre/animation-principles](https://github.com/dylantarre/animation-principles) 只取十二条在游戏里的用法。像素逐帧、性能与肉鸽清单、Godot AnimationTree 八向混合、多引擎技能整包，都不要装成第二入口

游戏以外的项目同样搜：语言/框架 + `cursor skill` / `awesome` / 官方模板。种子不够就扩搜，不要假装只有游戏仓库。

---

## 禁止

- 让东禹自己去 GitHub 翻  
- 默装一堆 skill、默 clone 巨型模板当工程  
- `npx skills add … -g` / 把 awesome 全家桶拷进全局 skills  
- 把目录型 README 整页丢进聊天  
- 用过期或营销向 star 农场当权威  
- 外参和本套打架时，不说明就覆盖 living-game-designer  
