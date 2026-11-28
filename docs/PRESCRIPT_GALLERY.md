# 🧬 Prescript Gallery · 十类应用一键孵化

> `nova-forge prescript` —— 用 pyside-nova 的 **`NovaIncubator`** 七槽工作台，
> 把十个 Prescient Layout Shell 孵化成可直接运行的 PySide6 企业级应用。
> 版本：**nova-forge 0.6.0**（P10 为本工作树打磨增量，随下一次发布生效）· 依赖 **pyside-nova ≥ 1.2.0**（API 契约 1.2.0）。

## 一眼看懂

```bash
nova-forge prescript --list                               # 列出十类配方 P1–P10
nova-forge prescript --kind chat --path ./mei-chat        # 一键孵化 + 三重校验
nova-forge prescript --kind aireport --path ./ai-report   # P10 · 智能报表工作台
cd mei-chat && python -m mei_chat.app                    # 直接运行
```

每个生成物都是 **10 个文件**的完整工程：`pyproject.toml` / 双语启动器 /
`Main.qml`（孵化器七槽）/ `Stage.qml`（组合根业务舞台）/ `prescript.json`
（机器可读配方清单）/ README / 冒烟用例。封版必须人工点击确认闸门，脚本不自动签发证书。

## 十类配方

| 配方 | `--kind` | 应用 | 组合根（舞台） | 定位 |
|---|---|---|---|---|
| P1 | `agent` | 智能体任务台 | `NovaAgent` | 任务准入 · 计划可审 · 结果可验 |
| P2 | `copilot` | 协作副驾 | `NovaCopilot` | 建议在先 · 落盘在闸 · 依据可追 |
| P3 | `de` | 数字员工队伍 | `NovaDE` | 角色分工 · 队列编排 · SLA 兜底 |
| P4 | `orbit` | 意图轨道工作台 | `NovaOrbit` | 意图入轨 · 实体路由 · 画布收敛 |
| P5 | `desktop` | 企业桌面 | `NovaDesktop` | 菜单成树 · 页签成组 · 状态可读 |
| P6 | `chat` | AI 对话工作台 | `NovaChat` | 会话可检索 · 上下文可见 · 输入不丢 |
| P7 | `mobile` | 移动触控应用 | `NovaMobile` | 拇指可达 · 安全区避让 · 触控优先 |
| P8 | `flex` | 工业大屏 | `NovaFlexLayout` | 产线一屏尽览 · 1~4 栏自由拼 · 断点零溢出 |
| P9 | `wizard` | 部署向导 | `NovaSetupWizard` | 步骤可控 · 上一步不丢 · 校验前置 |
| P10 | `aireport` | 智能报表工作台 | `NovaAIReport` | 对标有尺 · 归因有据 · 预测有界 · 审批有闸 |

`NovaIncubator` 自身不参与配方（它是宿主）。P10 = T24 第 21 组合根，仪表钢蓝专属主题 258°；
配方数 10 + 宿主 1 = 11 个专属主题组合根，与 pyside-nova **21 个组合根**（9 个基础 + 11 个专属主题 + 孵化器）口径一致。

## 七槽契约（每个生成物都完整）

| 槽 | 承载 |
|---|---|
| `globalSlot` | 应用身份 / 配方代号 / 专属-亮色切换 / 请求封版 |
| `recipeSlot` | 十类配方库（当前装载高亮，其余给出孵化命令） |
| `stageSlot` | 所选组合根的完整业务界面 |
| `validateSlot` | 三重校验 + 性能承诺 + 交互提示 |
| `pipelineSlot` | CARF 四阶段（构想 / 实现 / 打磨 / 封版） |
| `certificateSlot` | 封版证书 + 交付五件套 |
| `overlaySlot` | 人工确认闸门（只有点击才封版） |

## 实拍（Qt 离屏真实渲染，非示意图）

### P1 · 智能体任务台
![P1 agent](screenshots/prescript/agent.png)

### P2 · 协作副驾
![P2 copilot](screenshots/prescript/copilot.png)

### P3 · 数字员工队伍
![P3 de](screenshots/prescript/de.png)

### P4 · 意图轨道工作台
![P4 orbit](screenshots/prescript/orbit.png)

### P5 · 企业桌面
![P5 desktop](screenshots/prescript/desktop.png)

### P6 · AI 对话工作台
![P6 chat](screenshots/prescript/chat.png)

### P7 · 移动触控应用
![P7 mobile](screenshots/prescript/mobile.png)

### P8 · 工业大屏
![P8 flex](screenshots/prescript/flex.png)

### P9 · 部署向导
![P9 wizard](screenshots/prescript/wizard.png)

### P10 · 智能报表工作台
`--kind aireport` 一键孵化；真实 Stage 由 `stages.STAGES["aireport"]` 生成（七槽本地业务注入，
无 Python 模型依赖）。截图待下轮实机补拍，暂以可运行生成物为准，不伪造图片路径。

## 验收口径

- **P1~P9 9/9** 生成物离屏实跑：根对象存在、**0 QML ERROR**（`scripts/verify_prescript_app.py`）。
  P10 生成物通过生成期四重静态校验（工程完整性 / Python 语法 / QML 结构 / 清单一致），离屏实跑待截图补拍轮一并纳入。
- **tests/test_prescript.py + test_prescript_gui.py + test_titlebar_and_hatch.py + test_readme_hero.py + test_entry_layout.py**：
  十配方单源 / 七槽 / 清单 / CLI 全路径，99 passed / 35 subtests（当前工作树实跑）。
- 生成时三重校验：工程完整性 · Python 语法 · QML 结构 + 清单一致，全部 PASS 才提示完成。
- 舞台内组合根断点**按壳分档**：`agent` / `copilot` / `de` / `orbit` 设 480，保证在孵化器双栏之间仍展开自身左右槽；
  `chat` / `aireport` 设 700，多变轨 + 中心区需要更宽，默认收起、窗口放大后自动展开（响应式，不挤压正文）。

## 边界

- 生成器只写本地工程；`push` / `tag` / PyPI 发布归维护者（CSA）。
- 生成物依赖 `pyside-nova` 的冻结契约 1.2.0，不改任何 QML / qmldir / 指纹。P10 引用的 `NovaAIReport` 已在冻结面 147 类型内（1.11.0），零新增公共类型、不重签。
- 舞台交互均为本地状态机，不联网、不隐式写盘。P10 主报表区用本地 JS 数组自包含实现，不依赖 Python `setContextProperty` 模型；审批只发意图、不自动写盘。
