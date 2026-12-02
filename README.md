# living-game-designer

一套**结构性的**游戏设计理论，外加把它用在做游戏上的方法。给 Cursor / Claude 等 Agent 读 `SKILL.md`；给人先读下面这棵树。

作者：东禹（产品）与协助整理的 Agent。旧作只借鉴，不把某一款游戏写成义务。

## 这是不是一套理论？

是树，不是笔记簿。

1. **定义** — 游戏、主欲、满足方式、系统、类型、体验原子  
2. **公理 A1–A26** — 不可再约（含开发必学）  
3. **树干** — 主欲 → 满足方式 → 系统（[play.md](play.md)）  
4. **分枝工作句** — 写在 [theory.md](theory.md) 第 5 节  
5. **用法** — 先学习三步（[learn.md](learn.md)），再调研、策划案、实机、出包  

读这一份就够判断「有没有内容」：[theory.md](theory.md)。不要只看聊天里的目录图。

项目关卡、机位像素、角色名单写在**那个游戏仓库**的 `.cursor/rules`，不进这套理论。

## 安装

复制本目录到：

- Cursor：`~/.cursor/skills/living-game-designer/`  
- 或项目：`.cursor/skills/living-game-designer/`

不要把本套和「awesome 游戏 skill 全家桶」并装成两套入口。外参协议见 [github-refs.md](github-refs.md)。

## 仓库里有什么

```
SKILL.md          Agent 入口（短）
theory.md         定义 · 树 · 方法
axioms.md         A1–A25
ux.md ui.md visual.md audio.md narrative.md
space.md feel.md pacing.md social.md access.md
market.md design.md preview-qa.md
ship-pipeline.md ship-cocos.md assets.md
github-refs.md evolve.md studio.md
accounts/itch.md   仅本机 itch 账号的内容补丁，不是公理
tools/look_audit.py
```

`studio.md` 是东禹工作室的本地习惯，fork 时可整页替换。`accounts/` 同样可整夹删除，删了不影响理论树。

## 许可

MIT。理论可以分享、改、再发布；改了公理请自己点名，不要假装这还是原树。
