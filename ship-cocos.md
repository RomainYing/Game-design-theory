# Cocos ship quality

Catch basics before 东禹 reviews — especially “code done, eye fails”.

## Always before deliver (UI / scene)

- [ ] **Modal input**：Dim + 弹层卡片已 `blockInput`；点遮罩不穿到下层按钮；关弹层后下层可点
- [ ] **Splash**：冷启动有品牌开屏；构建配置 `useSplashScreen: false`（或 totalTime 0）；无 Cocos 默认 logo
- [ ] Preview picked up scripts (refresh / hard reload)
- [ ] Reply lists what was self-checked **per screen** (Splash / Home / FTUE / Play / Pause / Stuck / Settle / Ad…)
- [ ] Touch targets large; primary CTA in thumb zone
- [ ] No brittle `.scene` `__id__` patches as first choice
- [ ] Contrast OK on real background
- [ ] Type floors (720): title ≥40–48, body ≥32–36, CTA ≥28
- [ ] Multiline: never `Overflow.SHRINK` on 1-line height; body/FTUE → `RESIZE_HEIGHT`/`NONE` + real height
- [ ] Dynamic Label: `useSystemFont = true` (or real font) + `color = new Color(...)` — no raw `#hex`
- [ ] Dynamic UI: every `new Node()` → `layer = Layers.Enum.UI_2D`
- [ ] Critical UI visible with color/text fallback
- [ ] Layers: `Bg → Stage/Content → Hud → Modal` (fullscreen bg never covers play)

## Dynamic UI triad (invisible / gray text)

1. Layer = `UI_2D`  
2. Font = system or assigned  
3. Color = `new Color(...)`  

## Label overflow

| Use | Overflow | Height |
|---|---|---|
| Single-line button / score | `SHRINK` OK | ~fontSize+12 |
| Multi-line FTUE / tips | `RESIZE_HEIGHT` / `NONE` | ≥ lineHeight × lines |
| Never | `SHRINK` + 1-line + `\n` | crushes to dust |

## Gray / black Preview triage

1. FPS in Preview  
2. FPS ok + drawcalls 0 → scripts/bindings dead  
3. FPS ~0 → camera/canvas pipeline  
4. Quit without save & reopen; verify Canvas+Camera  
5. ChrisLamDev gray-screen flow if stuck  

## Widget / ScrollView

- `updateAlignment()` if reading layout same frame  
- Content size must exceed ScrollView; layout after populate  

## Touch / drag

- Never `destroy()` the node owning active touch mid-gesture  
- Prefer `active=false`; bind MOVE/END on `input` or persistent root  
- Desktop: `MOUSE_DOWN` + `TOUCH_START`; drag visual tracks pointer  
- Human QA measures mid-drag stickiness — hook place ≠ feel  

## Do not

- Ship transparent art with no fallback  
- Ask 东禹 to find missing layers / tiny labels  
- Mark done without screenshot judgment  
- Duplicate GameApp / stacked HomeView  

## MCP

If `user-cocos-mcp-3x` green: prefer editor tools; then run [preview-qa.md](preview-qa.md).
