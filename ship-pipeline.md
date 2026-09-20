# End-to-end ship pipeline（新项目 / 上线）

诚实边界：本 skill 让 Agent **按专业流程全权做能自动化的事**；不能假装拥有东禹的账号、法务主体与市场否决权。

## Autonomy levels（对东禹说清楚）

| 等级 | 东禹说什么 | Agent 做什么 | 仍需东禹 |
|---|---|---|---|
| **A 设计+落地** | 「做这个玩法/这屏」 | GDD→代码→素材→自检→Play+Look | 品味验收、拍板支柱 |
| **B 迭代自治** | 「继续跑 / 自己优化」 | ≥3 轮 Play+Look；蒸馏定律 | 偶发审美否决 |
| **C 新项目 MVP** | 「做个小游戏 / 做 itch 网页小游戏」 | 建工程→核心一局→主界面→素材→可预览包（抖音竖屏或 itch HTML5） | 账号、收款、是否公开 |
| **D 提审上线** | 「上线抖音」或「上架 itch」 | 构建、商店页草稿、上传/对接、修拒 | **账号 / 收款 / 点 Public 或提审** |

默认目标：**C 可全权冲到「可玩预览 + 构建产物」**；**D 必须东禹点头与账号**，Agent 不当黑盒私自上架。

**itch 特别声明**：可以自动做到「网页包 + 封面截图 + 商店文案 + butler 推送到已有页面」。不能代替：注册、Seller/税表、PayPal/Stripe、第一次点 Create/Public。东禹「只负责开头」= 这些账号事做一次；之后同一页面的更新可以全权推。

「比你还专业」= 在方法论、工程、自测、素材流水线上更稳；**不等于**替代你的产品直觉与最终上架决策。

---

## New project bootstrap（等级 C）

触发：新对话 + 新目录 / 「从零做小游戏」。

```
1. Orient — 读本 skill；move_agent_to_root 到工程根
2. Scope — 一句话幻想 + 平台默认（抖音竖屏 720×1280 **或** itch HTML5 **桌面 16:9**；勿把抖音广告墙搬到 itch）
3. Market — Full Brief（market.md）：竞品 2–4、惯例、差异化赌注、不做清单
3b. GitHub scout — [github-refs.md](github-refs.md) 短表（模板/引擎 skill）；**等东禹点头**再套仓库。垂直切片可先做，不把别人的巨型模板当骨架
4. GDD-lite — Verdict（挂简报）+ 支柱 + MVP（design.md）；关键决策最多问 1–3 个
5. Project rules — 写 `.cursor/rules`（玩法定稿、路径、禁改项、赌注一句话）
6. Skeleton — GameApp / MainHub / Battle(或核心局) / Config JSON / UIFactory
7. Core loop first — Hook→一局好玩；Meta/经济后置（勿倒置）
8. Art — assets.md；视觉跟品类气质 + 赌注，不抄庸作皮
9. Ship check — ship-cocos
10. Play+Look ×3 — preview-qa；Look≤2 必修
11. Report — 可玩路径、市场假设是否仍成立、构建准备度
```

未确认支柱前：可推进技术骨架与垂直切片，**不**擅自做重 Meta / 广告墙 / 复杂养成。

---

## 「像真人跑游戏」能到哪

| 能 | 不能单靠 Agent |
|---|---|
| 浏览器 Preview + 指针/脚本真拖 | 替代真实手机握持与性能手感 |
| 截图并**阅读** PNG 判 Look | 替代商店真人审核口味 |
| MCP 读控制台 / 层级 | 替代市场数据与留存结论 |
| qa-shots ≥3 轮 | 保证零线上事故 |

标准：以玩家身份走完主路径 + Look 打分；不是 hook 放置冒充手感。

---

## 上线抖音清单（等级 D）

Agent 可准备 / 执行：

- [ ] Cocos 抖音小游戏构建成功  
- [ ] 开放数据域 / 必要适配检查  
- [ ] 广告 / 登录 SDK 接线（有接口与 mock；真 ID 用东禹后台）  
- [ ] 隐私协议 / 适龄提示等基础合规文案位  
- [ ] 抖音开发者工具导入构建包、自测主路径  
- [ ] 提审材料清单草稿  

东禹必须提供 / 操作：

- [ ] 抖音小游戏 AppID / 主体资质  
- [ ] 火山等 API Key（本地 `.env`，勿提交）  
- [ ] 广告位 ID、支付（若有）  
- [ ] 最终提审点击与类目选择  
- [ ] 审拒后的产品取舍拍板  

**禁止**：在无 AppID / 无明确「去提审」指令时宣称「已上线」。

---

## 上架 itch.io（等级 D）

官方要点（以 [getting-started](https://itch.io/docs/creators/getting-started)、[HTML5](https://itch.io/docs/creators/html5)、[payments](https://itch.io/docs/creators/payments) 为准）：

- 上架免费；分成 0–100% 自选（默认给 itch 10%）；支付通道另收约 2.9%+$0.30。官方建议最低售价 **≥ $2**，否则通道费占比过大。
- **HTML5 页内试玩只能收 donation**，不能做成「付钱才能玩内嵌」。要卖断：Kind = **Downloadable**（zip / exe），HTML5 可当免费试玩另传。
- Cover **315:250**（建议 630×500）；截图 3–5 张；新页默认 Private，改 **Public** 才算上架。
- HTML5：一个 ZIP，根目录必须有 `index.html`；相对路径；大小写敏感；≤1000 文件 / 解压 ≤500MB。手动网页上传用这个 ZIP。**butler 更新不要推「zip 套 zip」**（见下节）。
- 更新用 [butler](https://itch.io/docs/butler/)。页面必须已先创建。公开 `itch-publish` skill 的坑已蒸在这里，**不要**再装 awesome 整库。

### butler（有 key 之后）

命令：`butler push <文件夹> <user>/<game>:<channel>`。先 `butler version` 确认在 PATH；本机可 `butler login`，CI 只用环境变量 `BUTLER_API_KEY`（源为 wharf）。Windows 凭据默认 `%USERPROFILE%\.config\itch\butler_creds`。

| 做 | 别做 |
|---|---|
| 推**可运行文件夹**（HTML5 = 含 `index.html` 的目录） | 推安装包 `.exe`/`.msi`；推已压死的套娃 zip（补丁会整包重传） |
| 频道名小写短杠，定了就复用：`html` / `windows` / `osx` / `linux` | 随口新频道（`html` 与 `html-final` 会变成两个下载位） |
| 网页 **Kind = HTML**，且该频道勾 **playable in browser**（频道名不会自动勾） | 只 push 却仍显示成「下载」 |
| 首次：`butler push-preview` 或 `--dry-run`；版本用 `--userversion 0.1.0` | 无预览直接推；密钥出现在聊天或 CI log（立刻作废重开） |
| CI 用 [broth](https://broth.itch.zone) 装最新 butler（页面下载链会过期） | 把过期 itch.io 下载 URL 写死进脚本 |
| `--hidden` 只用于**新建**频道；`--if-changed` 跳过无变化 | 对已有频道再加 `--hidden`（会报错） |

解压后体积上限约 **30GB**。玩家若不用 itch App、直接下文件，不会自动更新；需要的话用 itch wharf latest API（须曾 `--userversion`）。本工作室 HTML5 小品默认不接自动更新条。

### 产品（别按抖音做）

itch 是货架不是信息流。没有推荐算法替你卖。禁止：未征求插屏、「看广告」、体力墙当主循环。  
要的是：浏览器 10 秒进核心动词、一局完整、Look 像成品、PWYW 或 Downloadable ≥$2。赚钱靠 **能玩完的小品 + 商店页 + 你自己带流量（Jam / 社交）**，不是「传上去就会有收入」。多数页面收入很低——当目录与作品集，不当工资。

### 引擎怎么选（本机有 Cocos + Unity 时）

- **itch 短 HTML5 / 已有 vanilla 工程**：默认 **原地 HTML5 抛光**，不要为「换引擎」重写——嵌入、打包、周期都更差。  
- **Cocos**：竖屏小游戏、本套 ship-cocos / 预览 MCP 已接好时优先。  
- **Unity**：真正吃编辑器管线、3D/复杂工具链再上；短货架小品别默认开 Unity。  
- 东禹说「你定」时按上表写进拍板，不来回问。

### Agent 可全权做

- [ ] Market Brief（itch 同类页 2–4：标价、HTML5 还是下载、页怎么写）  
- [ ] 核心一局 + 无广告墙；Cocos **Web / HTML5** 构建  
- [ ] 打 ZIP：`index.html` 在根；相对路径；本机解压试开（给网页第一次上传）  
- [ ] Cover 630×500、GIF/短循环、3–5 截图（自己读图，Look≤2 不交）  
- [ ] 英文（+可选中文）短描述、标签、操作说明、联系方式草稿  
- [ ] 若已有 `BUTLER_API_KEY` 且页面已创建：`push-preview` → `butler push <文件夹> user/game:html --userversion …`；确认 Kind=HTML + playable in browser  
- [ ] 交卷：私有预览清单 + 东禹只需点的 1–3 下  

### 公开 ≠ 进分类（成人页）

Public 只保证链接和主页能打开。进 Search / Browse 是 **Indexing**，另一套规则。  
当前（支付通道压力之后）：**成人 + 打赏/收费经常不会进分类**。官方再索引条件是 Pricing 勾 **No Payments**。默认浏览关 NSFW，未登录搜不到成人页。新号第一作可能排队人工审几天。禁止删页重开、开小号绕过。itch 没有推荐算法，流量靠自己发链接。

### 无账号先打本地包（东禹说「不方便登录」）

可全权做完：封面 630×500、3–5 张商店截图并 **Read 打 Look**、英文商店草稿、根目录 ZIP、butler 用的文件夹。  
**这一回合不要**：butler push、改 Public、用他的密码登录、把完整后台点击清单塞进还没登录的回复。  
登录后的下一句再给 Create project → Draft → Adult + AI Graphics/Code → 传 ZIP → embed ~540×720 Click to Play。没说「公开」就停在 Draft。

### 东禹开头（一次，之后可只下命令）

- [ ] 注册 https://itch.io 并登录  
- [ ] Seller：收款方式（Direct PayPal/Stripe，或 itch Payouts + 税表）。中国大陆收款可能受通道限制，不通就停，Agent 不能「变通洗钱」。  
- [ ] Dashboard → Create new project（或把用户名告诉 Agent 代填草稿后他点创建）  
- [ ] 可选：https://itch.io/user/settings/api-keys → 按下面「密钥填哪」放好（**永远不要把密钥发到聊天**）  
- [ ] 明确说：「上架 itch，公开」——否则只做到 Private 包+文案  

### 密钥填哪（itch 控制台生成的 API key）

那就是 **butler / wharf** 用的钥匙，不是 Cursor 密钥，也不是发给 Agent 的口令。

三选一（推荐 1 或 2）：

1. **本机登录（最少自己贴字）**：装好 [butler](https://itch.io/docs/butler/) 后跑 `butler login`，浏览器授权。凭据默认在 `%USERPROFILE%\.config\itch\butler_creds`。推送时 Agent 用命令，不读聊天。
2. **游戏仓库 `.env`**：把 `C:\Users\Admin\Projects\itch\.env.example` 复制成同目录 `.env`，填 `BUTLER_API_KEY=` 后面那一串。`.env` 已 gitignore。Agent 推送时从环境变量读，**你仍不要把值贴进对话**。
3. **Windows 用户环境变量**：设置 → 系统 → 环境变量 → 用户变量，新建 `BUTLER_API_KEY`。新开的终端才看得到。

**禁止**：密钥出现在聊天、截图、git、CI 日志。漏了就作废并在 itch 控制台重开一把。

**禁止**：无账号/无收款/无「公开」指令时宣称已上架或已能收款。禁止用东禹密码登录 itch。

### 变现怎么选

| 目标 | Kind | 钱怎么来 |
|---|---|---|
| 最低摩擦试玩 | HTML5 | 只能 donation（PWYW） |
| 真的要卖 | Downloadable | 最低价 ≥$2；可另传 HTML5 当免费 demo |
| 目录策略 | 多款小品 | 同一账号连发；Jam 带流量 |

---

## One-liner prompts（东禹可用）

- 「按 living-game-designer 从零做抖音竖屏 MVP，核心是 ___，我只验收。」  
- 「做 itch 网页小游戏，核心是 ___，我只负责开头。」  
- 「预览开好了 MCP 绿灯，按 preview-qa 玩+好看一起测。」  
- 「构建抖音包并对接入，差账号信息列给我。」  
- 「页面建好了 / API key 在本地，推到 itch 并列出我要点的键。」  
- 「继续跑，直到 Look≥3 且核心一局稳。」   
