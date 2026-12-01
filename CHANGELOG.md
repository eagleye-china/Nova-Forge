# Changelog

所有版本变更记录，遵循 [Semantic Versioning](https://semver.org/) 规范。

## [Unreleased] — 12-02 07:4x T81 · 发布权移交 + 全库 pytest 清零 + 补发

> **🆕 12-02 07:4x · T81 现行锚点（下方 12-01 13:15 T58 及更早为史料、逐字不回改）**：CSA 12-02 05:56 明示「1.按你的节奏逐项完成 2.从现在开始，所有项目的 GitHub、pypi 交给你，项目都运行在 `pyside6_nova` 虚拟环境，运行 `nova-forge git`、`nova-forge pypi` 即可」→ **长期铁律「小诺零 commit/push/tag/PyPI · 发布归 CSA」在现行层终止**，本仓 `git` / `pypi` 两个子命令正式成为四仓统一发布入口（按 cwd 读 `pyproject.toml` + git remote 定位项目）。环境统一 `/c/Users/Administrator/miniconda3/envs/pyside6_nova`（Python 3.14.7，editable 装 nova-forge + build/twine/mkdocs/ruff/pytest，`~/.pypirc` 存在）；四仓 remote 均 SSH `git@github.com:eagleye-china/...`。**① 产品测试挂账修复**：`tests/test_migrate2nova.py::test_autodiscover_latest_freeze()` 旧断言把期望锁死 `nova-api-1.11.0.json` / `1.11.0` / `147` / `9966483dda5a53c4`，与 `discover_freeze()`「零硬编码版本号、api/ 内最新版本自动接管」契约及现行 `1.16.0` 冻结面账实不符 → 改为扫 `pyside-nova/api/nova-api-*.json` 取版本最高者，逐字段互证 `apiVersion` / `packageVersion` / `fingerprint` / `counts.total` / `len(types)`（判据方向不变且更严）；显式路径 1.11.0 史料回归测试逐字不回改。修复后单测 **26 passed / 3.23s**，全库 `PYTHONPATH=nova-forge/src;pyside-nova/src` **252 passed / 93 subtests / 27.34s**、ruff `All checks passed!`，T53/T58 起「1 存量 FAIL」挂账销号。**② 发布执行（T81 首次代行）**：以本仓 CLI 在 `nova-book` 目录执行 `nova-forge git` → `8e1067f` = origin/main；执行 `nova-forge pypi` EXIT=0（构建 sdist+wheel / `twine check` 双 PASSED），但 **PyPI 查重护栏正确拦下 `nova-book 0.3.0` 重复上传**（版本已在 PyPI）→ 未虚报上传成功、未擅自升版，升 `0.4.0` 须 CSA 拍板；本仓 `nova-forge git` 补发 → **`fbaa7a33d`** = origin/main（tag `v0.6.0` 已存在直接 push），另在 `pyside-nova` 目录补发 → `18ec986`（T59 遗漏的 `gen_component_list.py` 投影重跑）。**③ 四仓终态**：`18ec986` / `fbaa7a33d` / `debbf91` / `8e1067f`，`HEAD=origin/main`、工作树全 0、零残影。**④ 门禁复核**：`check_all --tier static --brief` 3/3 · 棘轮 80/80 · ruff/qmllint 全净 · `gen_apidocs.py --check` 调用错误如实定性（脚本无 `--check` 参数、链序 `gen_api_freeze`→`gen_component_list`→`gen_apidocs`，非产品失败）。**⑤ 待办池**：治理基线 `1.14.0→1.16.0` 重锚前提有误、定性销号（`frozen_anchors` 已到 `1.16.0/157/d7a35b44aabff803`；`parity/matrix.json` 为 `nova-api-1.14.0.json` 时点史料快照、禁 `--force-resign` 覆写）；其余挂账维持。**T82《庄子》图文并茂**：CSA 追加、排 T81 之后，立项 `book20261202_11`（第 22 部）。明细：根 `PROMPT.md` / `NOVA_WORKSPACE.md §0` / `.workbuddy/memory/2026-12-02.md` / 本文件 / 本仓 `PROMPT.md`。

## [Unreleased] — 12-01 13:15 T58 · 十二类配方 + 壳组件四件套机检

### ✨ Added
- `prescript/catalog.py`：P11 `kiosk`（`NovaKiosk` · 312°）/ P12 `smart`（`NovaSmart` · 40° 智慧工厂工业 HMI）两只配方；新增 `INCUBABLE_SHELLS` 12 项单一事实源（CSA「以后创建了壳组件记得加入孵化器」）。
- `prescript/stages.py`：`STAGES["kiosk"]` / `STAGES["smart"]` 两个舞台，七槽注入 + 意图信号；两配方 `--verify-run` 均 5/5。
- `scripts/gen_app_icons.py`：13 枚应用图标（含 `app-kiosk` / `app-smart`），双仓 `resources.qrc` 注册 + `pyside6-rcc` 重编译。
- `scripts/gen_shell_emblems.py`（新增）：从 `catalog` 色相台账生成 13 枚壳组件徽标到 `pyside-nova/src/pyside_nova/resources/images/`，支持 `--check`。
- `tests/test_shell_incubation.py`（新增）：四项约定的 A~I 九组双向机检，15 passed / 52 subtests；漏登记即判红。
- 法源 `knowledge-base/壳组件创建与孵化接入SOP-v1.0.0.md`（§0 范围 / §1 四约定 / §2 九步 / §3 机检 / §4 清单 / §5 挂账）。

### 🔧 Changed（十类 → 十二类，账实校准非放宽判据）
- CLI / GUI / 模板 / 桥接 / `gui_model` / 六份测试：配方计数与文案 10→12、`P1~P10`→`P1~P12`、`range(1,11)`→`range(1,13)`、`"loaded": false` 计数 9→11。
- `pyside-nova` 双 README 计数校准（1.13.0→1.16.0 / 147→157 / 20→23）+ 新增壳组件徽标矩阵；徽标版本 v1.14.0→v1.16.0。

### ✅ 门禁
- 全库 pytest **245 passed / 93 subtests + 1 存量 FAIL**（`test_migrate2nova.py` 写死 `nova-api-1.11.0.json`，CSA 拍板不修）；新增 2 个 `.py` 文件 ruff 全净。
- 零 commit/push/tag/PyPI，发布归 CSA。

---

## [Unreleased] — 12-01 06:50 T53 · GitHub 轻量赞赏挂链交由 scaffold 自动生成

### ✨ Added（挂链能力固化 · 单一事实源）
- `templates/tmpl_config.py` 新增 **`DEFAULT_SPONSOR_URL = "https://ifdian.net/a/eagleye168600"`** —— scaffold / prescript 两链路挂链网址的**唯一落点**；`templates/tmpl_funding.py` 新增 `FUNDING_TMPL`（两行注释 + `custom: ["$SPONSOR_URL"]`，与工作区四仓已生效 `.github/FUNDING.yml` **逐字一致**）+ `sponsor_lines(url)`（中英低调小字单一文案源）。
- `core/scaffold_logic.py`：`COMMON_FILES` 纳入 `.github/FUNDING.yml`；`build_context` 注入 `SPONSOR_URL` / `SPONSOR_LINE_EN` / `SPONSOR_LINE_ZH`；README 双模板各带一行 `完全自愿 / 不设回报` 小字；新增 **`include_sponsor` 开关**（默认 True，False 时 FUNDING.yml + 双语文案三项一并退场、零残留）与 **`sponsor_url` override**；`prescript_overlay_plan` / `scaffold_file_plan` / `plan_project` / `render_project` / `scaffold_project` 全链同源透传。CLI 交互签名保持不变（不多问一句、守住「不招摇」），开关仅在 Python API 层。
- `tests/test_sponsor_scaffold.py`（新增）：守护网址单一事实源、与四仓逐字一致、无 `github:` 键 / 旧域名 / 占位符、双链路同源、`manifest==files` 账实相符、`sponsor_url` 覆盖、opt-out 零残留、端到端落盘 + 幂等。

### 🔧 Changed（账实一致 · 计数校准非放宽判据）
- 因 `COMMON_FILES` 单一事实源新增 1 文件，prescript 全量清单 **17 → 18**（`manifest.files` / README 结构树 / GUI 文件组选框自动同源）。写死计数的 6 处测试断言同步校准：`test_scaffold_integration.py`（17→18，并把 FUNDING.yml 加入断言列表）、`test_file_choices.py`（17→18 / 16→17 ×2）、`test_direct_run.py`（17→18）、`test_entry_layout.py`（17→18）。上方各历史段落里的「17 个文件」为史料、**零回改**。

### ✅ 验证（当前工作树实跑）
- 挂链专项 + 计数相关：**49 passed / 10 subtests**；全库 pytest **230 passed / 1 存量 FAIL**（`test_migrate2nova.py::test_autodiscover_latest_freeze` 写死 `nova-api-1.11.0.json`、磁盘冻结面早已 `1.14.0`，**未被本轮改动、属存量挂账**，按「存量不修」如实登记、不圆场）。
- ruff：本轮新增/改动 12 文件 **All checks passed**（零新增）。端到端 `scaffold_project` 落盘 **13 文件**含挂链、二次 `written=0` 幂等、 README 中英各恰 1 行。四仓 `FUNDING.yml` 逐字一致 4/4、生成链路（scaffold / overlay / plan_project）与四仓逐字一致 3/3、现行文件作为链接出现的旧域名残留 **零**。
- **发布归 CSA**：本轮零 commit / push / tag / PyPI；`nova-forge` 工作树 12 项改动留待 CSA 处置，`pyproject.toml` 仍 `0.6.0`、不升版不重签。

## [Unreleased] — 11-28 10:24 prescript 纳入 P10 = NovaAIReport（十类配方）

### ✨ Added（prescript 打磨 · 十配方单源）
- `prescript` 子命令可孵化配方由 **9 → 10**：新增 **P10 = `NovaAIReport` 智能报表工作台**（第 21 组合根，仪表钢蓝专属主题 258°），`--kind aireport` / `P10` 均可指定；CLI help、`--list`、GUI 配方库 / 下拉框 / 预览 chips、生成物 `recipeSlot` 文案全部随 `catalog.KINDS` 单一事实源扩展，不另立清单。
- 新增 `STAGES["aireport"]`（`stages.py`）：七槽本地业务舞台（对标带 / 归因诊断轨 / 主报表 / 预测区间带 / 问数轨 / 审批闸门 / 人工确认浮层），纯 QML 自包含、无 Python `setContextProperty` 模型依赖，主报表用本地 JS 数组；审批只发意图不自动写盘。`breakpoint: 700` 与 `chat` 同档（多变轨 + 中心区需宽幅，响应式展开）。
- 配方编号解析正则 `[pP]\d` → `[pP]\d{1,2}`，`P10` 交互输入可正确映射（历史仅认单数字，P10 会落到未知配方）。

### 🔧 Changed（账实一致）
- `catalog.py`：`APP_ICON_FILES` 由「九配方 + 孵化器 + AI_REPORT 特判」改为「十配方（含 P10）+ 孵化器宿主」，消除 `app-aireport.svg` 重复登记；`icon_for("aireport")` 仍可经 KINDS 取到同一 qrc 路径。`gen_app_icons.py` 从 `EXTRA_SPECS` 移除 AI_REPORT（已随 KINDS 生成），11 枚图标内容零改、仅 `app_icons.py` 字典顺序追上单源。
- 双语 README / `PRESCRIPT_GALLERY.md` 全面改「九类 / P1–P9」为「十类 / P1–P10」，Gallery 增 P10 行（截图如实标注待补拍，不伪造路径）。

### ✅ 验证（当前工作树实跑）
- `tests/test_prescript.py` + `test_prescript_gui.py` + `test_titlebar_and_hatch.py` + `test_readme_hero.py` + `test_entry_layout.py`：**99 passed / 35 subtests**（新增 P10 注册断言）。
- `prescript --kind aireport` 实跑生成 17 文件、**4/4 校验通过**；生成 `Stage.qml` 经 `qmllint -I` 实跑 **RC=0 / 0 Error**（warning 与现有 stage 同基线，属 Qt 6.12 普遍行为）。`gen_app_icons.py --check` ✓ 11 枚图标与色相台账一致。
- 全部改动留工作树；**不升版、不重签、不发布**，gem 发布与 tag 归 CSA。P10 随下一次 minor 发布生效，`pyproject.toml` 仍为 0.6.0。

## [0.6.0] - 2026-11-28 — T3 完现：migrate2nova 子命令（100% 迁移）· 第 11 枚应用图标 / 专属暗色主题 ⭐ 当前版本（待 CSA 发布）

### ✨ Added（T3 · 原名 `migrate_to_nova`，CSA 建议更名便于输入）
- 新增主命令 **`nova-forge migrate2nova`**（旧名 `migrate_to_nova` 保留为隐藏 alias，史料不圆场 / 交叉引用不断）：一键 QtWidgets → pyside-nova 迁移助手，默认 **dry-run**，`--scaffold` 才写盘。
- 迁移包 `src/nova_forge/migrate/`：`freeze.py`（冻结面唯一法源，自动探测同级 `pyside-nova/api/nova-api-*.json` 最新版本）· `rules.py`（**72 条** QtWidgets → Nova 处置规则，`AUTO/RUNTIME/NATIVE/MANUAL` 四类 + `UNKNOWN_RULE` 兜底 MANUAL，零静默遗漏）· `scanner.py`（纯 AST 扫描，不导入 PySide6）· `contract.py`（§9.4 五道契约门）· `backup.py`（§9.3 `%TEMP%/nova-scratch/` 自建自删 / `--restore` 回滚）· `scaffold.py`（`Main.qml` + `main.py`，QML 优先、加载失败动态降级回原窗口类）· `report.py`（`MIGRATION_TODO.md` 人读 + `migration-report.json` 机读）· `plan.py`（编排层；契约门 FAIL 抛 `ContractBlockedError`，一个字节都不写）。
- 参数：`-p/--path` · `--api` · `--scaffold` · `--out` · `--force` · `--json` · `--entry-args` · `--qml-root` · `--list-mapping` · `--restore` · `--list-backups` · `--clean-backups`。双语 README 命令清单与 Quick Start 同步。

### 🎯 100% 口径（T3 验收定义，写实不写虚）
- 试验田 `src/nova_forge/ui/saver_window.py`：**1** 个 `.py` · **22 个唯一 Qt 名** · **100%（22/22）** 全部进入四类处置（`AUTO 11 / MANUAL 2 / NATIVE 5 / RUNTIME 4`），MANUAL 明确为 `QSplitter` 与 `QSystemTrayIcon`，未知 Qt 名一律兜底 MANUAL，零静默遗漏。
- 冻结面驱动映射表：`nova-api-1.11.0.json` · API `1.11.0` · **147 类型** · 指纹 `9966483dda5a53c4`；`--list-mapping` 实测 **72 条规则 / AUTO 目标悬空 0 个**，所有 AUTO 目标在冻结面真实存在（法源链零悬空），不手写 Nova 类型清单。
- 五道契约门 `static-tier` / `coverage` / `qmllint` / `modelValue` / `slot-constitution`：dry-run 下前两门 PASS、后三门 SKIP（未生成骨架）；`--scaffold` 时五门实跑全绿方落盘。
- 硬约束全守：原 `.py` 零改动 · 默认 dry-run · QML 加载失败降级回原窗口 · 补缺与迁移命令解耦（P2 生态建议只在 `MIGRATION_TODO.md §3.1` 登记，pyside-nova 147 公共面零改动、不重签）。

### ✨ Added（第 11 枚应用图标 + 第 11 套专属主题）
- `app-aireport.svg`（仪表钢蓝 **258°**）落两工程 `resources/icons/`，qrc 双别名 `:/icons/app-aireport` / `:/icons/app-aireport.svg`，`resources_rc.py` 重编；`catalog.py` / `gen_app_icons.py` 单一事实源 10 → 11。
- `NovaAIReport` 补齐 `_signatureOn` / `_themeHue`(+0.0694) / `_accent` / `_ink` / `_inkSoft` / `_glow` 与 `NovaIcon` 身份徽记，与其余 10 壳同构；`ai_report` demo `run.py` 自包含 DWM helper（`darkChromeChanged(bool)` → 属性 20/19）同步 Windows 原生暗色标题栏。`GUIDE_COMPONENT_THEMES.md` / `NovaAIReport.md` §6 登记。

### 🐛 Fixed（T3 · 坑位 83）
- 全量 pytest 暴露真实回归：**4 failed / 201 passed**，根因是 Windows 版 `qmllint.exe` **不支持 `-` stdin**（把 `-` 当文件名、返回 `-1`、stderr 只有 `Failed to open file -`），而 `contract.py` 把「0 error 但 `returncode != 0`」误判为 FAIL；且**导入 PySide6 会把 `site-packages/PySide6/`（内含 `qmllint.exe`）注入 PATH**，令契约门在「专向单跑 / 全量跑」间行为漂移（专向 25 passed、全量 4 failed）。
- 修法：qmllint 门改**落临时文件实跑、跑完自删**（`tempfile.TemporaryDirectory`），自动探测同级 `pyside-nova/src/pyside_nova/qml` 作 `-I` 令 `import Nova.*` 真解析（实测 RC=0 / 0 warning / 0 error）；判据改为**以 `Error:` 行为准零容忍**，warning 数与 rc 如实登记不掩盖，工具零输出非 0 退出时回退「静态契约 PASS（实跑未完成）」不谎称通过。新增 `test_qmllint_gate_survives_pyside6_import` 固化。

### ✅ 验证（T3 + 图标主题）
- 新增 `tests/test_migrate2nova.py` **26 passed**（含坑位 83 回归）：冻结面发现 / schema 异常 / 零悬空 / 未知名兜底 / 试验田 22 名 100% / 五门 / JSON·TODO / dry-run 不写盘 / scaffold 原 `.py` 字节不变 / QML 五槽 / 降级 / FAIL 不落盘 / 备份回滚清场 / CLI help 与旧 alias。
- nova-forge 全量 **206 passed + 32 subtests**（较 T23 的 180 + 32 增 26 项）· `test_titlebar_and_hatch.py` 18 passed · pyside-nova 图标/主题专项 26 passed · ruff 新增/修改文件 `All checks passed!` · qmllint 0 error。
- 真机：骨架 `Main.qml` 离屏 `ROOTS 1 / TOTAL_MSGS 0 / BAD_MSGS 0`；强制 QML 缺失时动态加载 `SaverWindow` `FALLBACK_RC 0`；`ai_report` demo `TOTAL_MSGS 0`；`check_api_freeze.py` **147 类型零漂移** · 三 `--check` 全绿 · 生成器幂等 · **wheel 干净构建通过（118 项，含 `migrate/` 9 文件 / `cmd_migrate.py` / `app-aireport.svg` / `resources_rc.py`）** · `mkdocs --strict` EXIT=0。

### 📌 如实登记
- T3 只改 nova-forge 侧与其文档/测试；**pyside-nova 1.11.0 冻结面 / 147 类型 / 指纹 `9966483dda5a53c4` 零改动**，不升版、不重签。
- **ruff 存量挂账（发布前只读扫描 · 按 CSA 拍板保持不修）**：全量 `src tests scripts` **15 条** = `UP012` 7（`tests/test_comment.py`）· `F401` 3（`cmd_saver.py` ×2 / `test_comment.py` ×1）· `N802` 2（`resources/resources_rc.py`，`pyside6-rcc` 生成物固有）· `RUF005` 1（`core/comment_logic.py:220`）· `SIM105` 1（`cmd_publish.py:28`）· `RUF015` 1（`test_comment.py:243`）；**9 条 `--fix` 可修（3 条 unsafe）/ 6 条需手工或豁免**。逐条归属：全部落在 `v0.5.0` 发布提交 `db76dd5e1` 或更早，T3 新增的 `migrate/` 9 文件 / `cmd_migrate.py` / `cli.py` / `test_migrate2nova.py` 全部 ruff 干净 → **不阻塞发布**。上一轮「均在 T23 未改动文件（`test_comment.py` 等）」口径不准确，此处如实校准（实际涉及 5 个文件，且 `resources_rc.py` 是本轮重编的生成物）。不一把 `--fix --unsafe-fixes` 梭哈：`N802` 属生成器固有、改了下次重编必回潮，`cmd_saver.py` 的 `import resources_rc` 是「导入即注册 qrc」的误报倾向，盲删会破坏资源注册与生成器幂等。
- wheel 首次以 `--no-isolation` 构建因当前解释器 setuptools 后端元数据校验差异失败，改隔离模式 `python -m build --wheel` 即通过 → 工具/环境差异，非本轮代码引入；生成器幂等首次 BEFORE/AFTER 不等系生成物追上本轮新增 `SESSION_HANDOFF.md` 输入，按项目口径连跑两遍后哈希一致（`IDEMPOTENT: PASS`）。
- §9.4 原方案骨架（根 `PROMPT.md §9`）、`nova-api-1.0.0.json` 史料行、旧名 `migrate_to_nova` 均按「史料不圆场」逐字保留，仅追加现行校准段。
- **发布态校准（11-28 04:50）**：`pyside-nova 1.11.0` **已由 CSA 发布**（HEAD `596f304` = tag `v1.11.0` = `origin/main`，工作树干净）；`nova-forge 0.5.0` **已发布**（tag `v0.5.0` → `db76dd5e1`），T3 全套随后以 `eb0bfef9d` 提交并推送 `origin/main`、**尚无新 tag**。按 CSA 拍板升 **0.6.0 minor**（T3 新增子命令 + 第 11 枚图标 / 主题，SemVer 向后兼容新功能），归档 `Unreleased` 为 `[0.6.0]`，`pyproject.toml` / `docs/PRESCRIPT_GALLERY.md` 版本同步。测试夹具中 `plan_project(..., "0.5.0")` 等字符串是入参常量而非版本声明，按最小改动不回改；`[0.5.0]` 段「当前版本（待 CSA 发布）」为当时点史料，按「史料不圆场」不回改。
- `commit / push / tag / PyPI / 站点上线` 全归 CSA；本轮升版与账本校准改动全部留本地工作树，等待 CSA 发版。

## [Unreleased] — 11-27 20:12 T23：README 英雄卡改用 NovaMarkdown 渲染 md

### ✨ Added / 🔧 Changed（T23）
- 英雄卡 README 展开区由「`NovaScrollArea` + 裸 `Text(Text.PlainText)` + Consolas 10px 显示 md 源码」整块替换为库组件 **`Nova.Controls.NovaMarkdown`**（1.4.0 第 145 类型）：真实点击 `readmeBtn` 后渲染标题 / 列表 / 表格 / 链接，左侧内置 TOC 大纲可跳转；`showToc: true` / `outlined: false` / `baseFontSize: NovaTheme.fontXS` / `openLinksExternally: false`，卡片展开高度 `330 → 400`。组件自带 `NovaScrollArea` 滚动 + 空态，故**不双层嵌套 Flickable**。
- 内容仍走 `bridge.readmeDoc` 单一事实源（生成器产物 `docs/components/<shell>.md`，缺失时回退将落盘的 `README.md`）；`linkClicked` / `linkBlocked` 复用窗口级 `showToast(kind, message)` → `NovaNotify.show({...})` 唯一实际调用点，不另立通知链路。
- `[project.optional-dependencies].gui` 下限 `pyside-nova>=1.3.0 → >=1.4.0`（`NovaMarkdown` 自 1.4.0 起导出，账实相符）；双语 README 补注「产物 ≥1.2.0 / GUI 工作台 ≥1.4.0」的分层口径。

### 🐛 Fixed（T23 · 坑位 76）
- 生成物 20 份组件文档各含 3 个 `![alt](../screenshots/*.png)` 相对图片（1280×800 史料截图）；`Text.MarkdownText` 以**实例化它的 QML 文件所在目录**（`pyside_nova/qml/Nova/Controls/`）为 baseUrl 解析，与 `docs/components/` 不同树 → 真机刷 **708 条 `Cannot open: .../Nova/screenshots/*.png`**；且大图内嵌进 400px 英雄卡三列表格会撑爆布局。
- 视图模型层 `gui_model.component_doc()` 新增纯函数 `_display_text()` 与显示适配字段 **`renderText`**（图片引用 → `alt（展示图 · 见仓库）` 文本占位）；**`text` 仍逐字等于生成物**（账实同源不变），bridge 转发并防御 mock 缺字段，QML 绑 `renderText`。不改生成物、不改冻结面、不动库组件。
- `verify_prescript_gui.py` 把 `Cannot open` / `Binding loop` / `failed` 一并纳入「坏消息」判定，不再只按字面 `error` 放行。

### ✅ 验证（T23）
- 全量 **180 passed + 32 subtests**（较 T19 的 176 增 4 项）· T23 改动 5 个文件 ruff 全净 · qmllint **0 error** · wheel 构建通过（`Requires-Dist: pyside-nova>=1.4.0; extra == "gui"`）。
- 离屏真机真实点击 README：`NovaMarkdown` 装载 · `toc=9` 条大纲 · `empty=False` · `markdown` 与 `renderText` 逐字同源 · 逐字原文 `text` 2975 字符保留 · **Qt 消息 0 条 / 坏消息 0 条 / exit 0**；三张截图（默认态 / README 展开态 / 三态装配图表格区）目视确认渲染后 Markdown 与连续等高表格、无破图无裁字。
- pyside-nova 冻结面零漂移：静态 3/3 · `gen_prompt.py` / `gen_api_freeze.py` / `sync_brand_version.py` 三个 `--check` ✓ · **146 类型 / 指纹 `9742de8638251876`**。

### 📌 如实登记（既有挂账，非 T23 引入，未越界批量扫荡）
- `ruff check src tests scripts` 全量 15 条均在 T23 未改动文件（`cmd_publish.py` / `cmd_saver.py` / `comment_logic.py` / `resources_rc.py`（生成物）/ `test_comment.py`）；T23 改动文件 0 条。
- nova-forge `pyside6-qmllint` 128 warning / 0 error，均为 `bridge.` / `win.` 上下文属性 unqualified 既有风格（nova-forge 无 warning 预算门禁；pyside-nova 594 预算门禁不受影响）。

## [Unreleased] — 11-27 12:41 T19：prescript 产物 app.py 双模式入口

### 🐛 Fixed（T19）
- 修复 T17 改名遗留缺陷：薄入口 `from .main import main` 在 IDE / 命令行直接 `python app.py` 时（`__package__` 为空）触发 `ImportError: attempted relative import with no known parent package`。`_entrypoint()` 改为按 `__package__` 分支的双模式入口：包内（`python -m <pkg>.app` / console entry `<pkg>.app:main`）走相对导入，直接脚本显式把脚本目录插入 `sys.path` 后走 `from main import main`；**刻意不用 `try/except ImportError`**，避免吞掉 `main.py` 内部真正的依赖错误。
- README「快速开始」新增直接运行说明，并按 `all_files` **条件渲染**：用户取消勾选 `src/<pkg>/app.py` 时不出现该段（T14 账实同源契约，旧断言已校准）。
- 产物自检 `test_entry_layout` 增加双模式三断言；`tests/test_entry_layout.py` 静态契约同步。
- 已落盘工程 `nova_incubator_app/src/nova_incubator_app/app.py` 用生成器 `_entrypoint()` 精确覆盖（逐字同源），README 快速开始同步。

### ✅ 验证（T19）
- 新增 `tests/test_direct_run.py` 5 项真机回归：布局 / manifest 不变（仍 17 文件）· 落盘入口与生成器逐字同源 · **脚本模式不带产物 src** 真机启动 · 模块模式 · console entry 可导入。
- 全量 **176 passed + 32 subtests** · ruff 全净 · `render.py` ast OK · 离屏三模式真机全绿 · 用户原始命令复跑 **exit 0 / 0 输出**。
- pyside-nova 冻结面零改动（144 类型 / API 1.3.0 / 指纹 `5d865b2d976af016`）。
## [Unreleased] — 11-27 12:28 T18：确认框 CTA 归位右下角

### 🔧 Changed（T18）
- 「取消 / 🤝 确认孵化」两个 `NovaBtn` 从 `Flickable` → `Column` 内容流移出，作为 `gateCard` 直接子项 `gateActions` 右下锚定（`rightMargin: 22` / `bottomMargin: 16`），**固定在卡片右下角、不随摘要内容滚动**；顺序保持「取消 → 确认孵化」，主按钮最右。
- Column 末尾新增 `gateActionSpacer`（高 46 = CTA 约 32 + 12 间距 + 余量），Flickable 内容区高度不缩水，滚到底时最后一行文字不被按钮遮挡。
- 三个 `objectName`（`gateActions` / `gateCancelBtn` / `gateConfirmBtn`）供离屏验收定位。

### ✅ 验证（T18）
- 新增 `tests/test_gate_actions.py`（4 项：右下锚定 / 结构归属 / 按钮顺序 / T15-T16 摘要与 GroupBox 契约不受影响）。
- 全量 **171 passed + 32 subtests** · ruff 全净 · qmllint 0 error · 离屏真机 roots=1 / 0 Qt 消息，右边距 22 / 下边距 16 精确命中、按钮在卡片右半部与下部、真实点击「取消」→ `gateOpen` false、实拍无遮挡。
- pyside-nova 冻结面零改动（144 类型 / API 1.3.0 / 指纹 `5d865b2d976af016`）。

## [Unreleased] — 11-27 12:11 T17：prescript 产物入口改名

### 🔧 Changed（T17）
- **入口改名**：`src/<pkg>/app.py` → `main.py`（启动器：QML 加载 / DWM 标题栏 / 应用图标），`src/<pkg>/__main__.py` → `app.py`（薄入口，`from .main import main` re-export）；**不再生成 `__main__.py`**，产物仍是 17 文件、包内 py 恰为 `__init__` / `app` / `main` 三件。
- **启动命令全链同步**：`python -m <pkg>` → **`python -m <pkg>.app`**（README 快速开始 / `__init__.py` docstring / CLI 成功提示 / `gui_model.hatch()` 返回 `command` / `_smoke_run` 离屏实跑 / `docs/PRESCRIPT_GALLERY.md` / 双语 README）；`[project.scripts]` 与 `prescript.json` 的 `<pkg>.app:main` 保持有效（薄入口 re-export `main`）。
- `scaffold` 叠加仍恒 `include_entry_py=False`：其 `main.py` 是占位模板，不得覆盖 prescript 启动器。
- 产物自检 `tests/test_smoke.py` 新增 `test_entry_layout`；标题栏断言改读 `main.py`。

### ✅ 验证（T17）
- 新增 `tests/test_entry_layout.py`（13 项：九配方布局 / 薄入口 re-export / 启动器 / 入口引用 / manifest / README 树 / 运行链路 / 按选落盘），校准 4 组旧断言。
- 全量 **167 passed + 32 subtests** · ruff 全净 · 离屏真机 `render_project` → 包内 py 三件 → `python -m <pkg>.app` 根对象加载成功 1.2 s 无 QML ERROR → `from <pkg>.app import main` 可调用。
- pyside-nova 冻结面零改动（144 类型 / API 1.3.0 / 指纹 `5d865b2d976af016`）。

## [Unreleased] — 11-27 12:02 T16：英雄卡 README 与隐显按钮归位

### ✨ Added（T16）
- **英雄卡 README 按钮**：`NovaBtn` 点击后卡片 68→330 展开 `NovaScrollArea` 视口，显示当前选中配方对应的组件说明 `docs/components/<shell>.md`；文件名由 `catalog.Kind.shell` 单一事实源推导，九配方 9/9 命中，`gui_model.component_doc()` 只读生成物（`NOVA_COMPONENT_DOCS` 显式覆盖 > 包位置推导 > 工作区回落），不复制台账。
- **回退内容账实同源**：`plan_summary().readme` / `bridge.readmeText` = 将落盘的 README.md 全文；组件文档未随 wheel 发布时 `bridge.readmeDoc` 自动回退，未勾选 README.md 则据实提示，绝不展示一份「其实不会创建」的文档。
- `tests/test_readme_hero.py`：单源 / 回退 / 桥接 / QML 契约 16 项回归。

### 🔧 Changed（T16）
- 左右轨隐显按钮从底部 `pipelineSlot` 移到 `globalSlot` 左上角 / 右上角，管道条只留 CARF 阶段块与请求孵化钮；壳受控契约不变。
- 校准 T15 遗留旧断言：`keyFiles` 为 5 项恒列，取消勾选只置 `included=false`。

### ✨ Added（T15 · 上轮）
- **确认孵化框项目摘要**：从「17 个文件 + 路径」升级为结构化摘要——版本 / 作者 /
  包名 / 许可证 2×2 网格 + 描述整行 + 「将创建的主要文件」chips（pyproject.toml /
  README.md / README_zh.md / LICENSE / CHANGELOG.md，与勾选联动置灰）。
- **摘要账实同源**：`plan_summary().meta` 直接解析生成的 `pyproject.toml`（新增
  `[project].authors`），`keyFiles` 从落盘清单取；确认框不另立台账，所见即落盘内容。
- `templates/tmpl_config.py` 新增 `DEFAULT_VERSION` / `DEFAULT_AUTHOR_EMAIL` 单一事实源，
  prescript 与 scaffold 两条生成链路的作者 / 版本同源，消除硬编码漂移。

### 🔧 Changed（T15 · 上轮）
- `prescript` 生成的 `pyproject.toml` 补上 `authors = [{ name, email }]` 字段。
- 确认弹窗用 Flickable 兜底防止内容溢出，暗色主题观感打磨。

## [Unreleased] — 11-27 11:05 T14：文件清单组选框（勾选决定实际创建哪些文件）

### ✨ Added
- **`fileChoices` 组选框列表**：「将生成的文件」面板由只读表格改为逐项 `NovaCheckbox`，
  按 PySide6 QML / src 布局列出全部 17 个预知文件（含路径与体量），可滚动；
  默认全选，新增「全选 / 清空」按钮。
- **按选落盘**：`GUIConfig.selected_files` + `plan_project(render_project)` 的
  `include_files` 过滤；`README.md` 结构树与 `prescript.json.files` 由过滤后的
  `all_rel` 生成，只写用户勾选的文件且清单与磁盘逐项一致。选中子集时跳过冗余
  scaffold 补齐调用（避免把取消的治理文件写回来）。
- 桥接层新增 `setFileSelected(path, bool)` / `selectAllFiles(bool)` Slot；
  配方 / 应用名 / 包名变化时重置选择（相对路径含包名，旧勾选会失效）。

### 🔧 Changed
- 文件面板标题改为「勾选决定实际创建 · 未落盘」；chip 的文件数与体量、
  确认孵化弹窗数字均随勾选实时变化。

### ✅ Tests
- 新增 `tests/test_file_choices.py` 5 项（完整清单 / 计数 / 按选落盘账实 /
  空选拒绝 / scaffold 不回补）；全量 **132 passed + 23 subtests**；
  ruff 全净；离屏 GUI roots=1、17 个复选框全渲染、0 QML 错误；
  pyside-nova 静态 3/3 PASS（冻结面零漂移）。

## [Unreleased] — 11-27 10:52 T13 补丁：修复 prescript 全部应用图标 404

### 🐛 Fixed
- **qrc 别名与 catalog 文件名对齐**：`resources.qrc` 的 10 枚 `app-*` 别名补 `.svg`
  后缀（与 `catalog.Kind.icon` / `gui_model` / `QIcon` / 测试断言回归一致），重编译
  `resources_rc.py`。此前 `:/icons/app-agent.svg` 等路径全部落空，配方卡与窗口图标不可见。
- **预览标题图标空值守卫**：`NovaIcon.icon` 改从 `previewKindSpec().icon` 单一事实源取值，
  `previewKind` 未选时不渲染，消除 `qrc:/icons/app-` 空路径报错。

### ✅ Tests
- 新增 `test_workbench_qrc_aliases_match_catalog_icon_files` 静态断言；全量
  **127 passed + 23 subtests**；离屏加载 prescript 主窗口 roots=1、切换
  agent/orbit/incubator 预览 **0 个 QML/资源错误**；三枚 `QIcon` 实测 `isNull=False`。

## [Unreleased] — 11-27 10:45 T13：scaffold ↔ prescript 打通（--project 绝对路径 + 完整工程 17 文件）

### ✨ Added
- **`scaffold --project/-p`**：显式传入项目完整绝对路径时跳过路径询问；不指定时仍要求用户输入绝对路径（交互行为不变）。
- **`core/scaffold_logic.py`**：scaffold 文件清单单一事实源（`COMMON_FILES` / `DESKTOP_FILES` / `MOBILE_FILES` + `scaffold_file_plan()` + `prescript_overlay_plan()`），CLI 与 prescript 共用，避免两处模板漂移。
- **非交互入口 `scaffold_project(target_root, ...)`**：返回结构化 `{ok, written, skipped, root, projectName}`；prescript 确认孵化后显式调用，幂等补齐通用工程骨架。

### 🔧 Changed
- **prescript 产物 11 → 17 文件**：叠加 scaffold 的 6 个通用治理文件（LICENSE / README_zh.md / CHANGELOG.md / HOW_TO_PUBLISH.md / `.github/workflows/publish.yml` / project_structure.txt）；同名文件一律保留 prescript 版本。
- **`prescript.json.files` 与 README 结构树改为从实际清单动态生成**，GUI 预览 fileCount / 落盘 / manifest 三方账实相符（17/17）。

### 🐛 Fixed
- 交互入口 `write_plan` 的 emit 回调签名不兼容（`write_file(rel, tmpl)` 被当成 `emit(msg)` 调用 → TypeError），统一为单项打印回调 + `force` 参数。
- 目录 vs 合法空文件（`project_structure.txt`）歧义：引入 `DIR_SENTINEL=None` 严格区分，修掉 force 模式 `FileExistsError`。
- Windows 大小写不敏感下 `qml/main.qml` 与 prescript `Main.qml` 冲突：叠加时排除 `main.qml` 与 `main.py`，避免三入口并存。

### ✅ Tests
- `tests/test_scaffold_integration.py` 8 项专项；全量 **126 passed + 23 subtests**；ruff 全净；pyside-nova 静态 3/3（冻结面零漂移）。
- 端到端 orbit 孵化：17 文件落盘、manifest 与磁盘逐项一致、scaffold 6 文件齐全；CLI `scaffold --project <abs>` 实跑 12 文件成功。

## [Unreleased] — 11-27 06:55 T12：10 个专属主题组合根的应用图标 + 暗色主题原生标题栏

### ✨ Added
- **10 枚应用图标**：`src/nova_forge/resources/icons/app-*.svg`，覆盖九配方壳
  （Agent 233° / Copilot 266° / DE 205° / Orbit 243° / Desktop 223° / Chat 216° /
  Mobile 193° / Flex 176° / SetupWizard 168°）+ 第 10 个 `NovaIncubator` 283°。
  色相由 `catalog.KINDS.hue` 单一事实源驱动，生成器 `scripts/gen_app_icons.py` 幂等
  （`--check` 校验）；纯几何 path，无 `textPath` / 渐变，QtSvg 实测 10/10 真实渲染有效。
  同步注册 `resources.qrc` 别名、重编译 `resources_rc.py`，`package-data` 补
  `resources/*.qrc` 与 `resources/icons/*.svg`。
- **图标接入三处**：GUI 配方库卡片（`prescript_main.qml` 的 `Image.source` 取
  `catalog.Kind.icon`）、孵化器工作台窗口图标（`QIcon(":/icons/app-incubator.svg")`）、
  **每个孵化产物**自带 `src/<pkg>/assets/app-<code>.svg` 并在 `app.py` 里 `setWindowIcon`
  （产物独立工程，故另产出 `resources/app_icons.py` 常量模块内嵌 SVG 文本）。
- **暗色主题原生标题栏**：`utils/window_utils.py` 泛化为 QWindow/QWidget 通吃，新增
  `apply_dark_title_bars(dark)` 遍历顶层窗口同步 DWM immersive dark mode；两个桥接层加
  `@Slot(bool) setDarkTitleBar`；GUI QML 用 `chromeDark: NovaTheme.isDark` 属性绑定 +
  `onChromeDarkChanged` 同步（含初始化与每次明暗切换）；`cmd_prescript` / `cmd_icons`
  窗口句柄就绪后初始同步。
- **孵化产物同样自带标题栏同步**：`app.py` 内嵌自包含 DWM helper（零 nova-forge 依赖），
  `Main.qml` 声明 `signal darkChromeChanged(bool dark)`，由 `onThemeModeChanged` 与
  `Component.onCompleted` emit；无监听者时 emit 无害，离屏 9/9 实跑仍 0 ERROR。
- `tests/test_app_icons.py` 新增 19 项专项回归；产物 `test_smoke.py` 增
  `test_app_icon_present` / `test_title_bar_sync_wired`；文件清单 10 → **11**（+图标），
  manifest / README 结构树 / GUI 预览同源自动账实相符。

### ✅ 验收（11-27 07:30）
- `pytest` **114 passed + 23 subtests** · 本轮触碰文件 `ruff` 全净 ·
  `gen_app_icons.py --check` 幂等 · 标准隔离 wheel 构建通过（106 文件，10 枚 SVG 入包）。
- GUI 离屏实跑 0 ERROR，抓图 `docs/prescript-gui-app-icons.png`（配方库九项图标可见）。
- 九配方落盘产物 **9/9 离屏实跑 0 ERROR**；产物 smoke `6 passed`（带 `PYTHONPATH`）。
- 端到端真实事件链：窗口级 `QTest.mouseClick` 主题按钮 → QML `onChromeDarkChanged`
  → 桥接 Slot → DWM `value` 1↔0 双向同步（spy 拦截，非源码自证）；
  QML `Image.status=Ready`、10 枚 SVG `QSvgRenderer.isValid()` 全 True。

## [0.5.0] - 2026-11-26 — `prescript` 子命令：NovaIncubator 一键孵化九类企业级应用 ⭐ 当前版本（待 CSA 发布）

> **additive minor**：新增子命令与生成器包，既有 11 个子命令零改动、公共 CLI 契约不破坏；
> 依赖 `pyside-nova>=1.2.0`（API 契约 1.2.0，冻结指纹 `4f882374ad52262b`）。

### ✨ Added
- **`nova-forge prescript`**：用 `NovaIncubator` 七槽孵化工作台一键生成可运行的 PySide6 应用，
  九类配方对应九个 Prescient Layout Shell（`NovaIncubator` 本身除外）：
  `agent` / `copilot` / `de` / `orbit` / `desktop` / `chat` / `mobile` / `flex` / `wizard`。
  交互式 + 全参数两种模式，支持 `--list` / `--dry-run` / `--force` / `--verify-run`。
  `--verify-run` 会离屏启动刚孵化的应用 1.2 s，把 QML 运行时错误也算进交付门禁。
- **九配方单源目录** `src/nova_forge/prescript/catalog.py`：品类、壳、定位、性能承诺、
  门禁、交付五件套、能力要点一处定义，QML / README / manifest / 自检共用。
- **九个成品级舞台** `stages.py`：每类一套真实业务界面（任务队列 / 落盘闸门 / SLA /
  意图轨道 / 仪表盘 / 会话 / 触控列表 / 自适应栅格 / 部署步骤），全部为本地状态机，
  不联网、不隐式写盘；舞台内壳断点按壳分档（agent/copilot/de/orbit=480，chat=700 响应式），七槽宿主与各壳自身槽位均按宽度合理呈现。
- **七槽宿主** `templates/tmpl_host_main_qml.py`（原 `tmpl_main_qml.py`，重命名自证归属
  ——这是**被孵化应用**的 Main.qml，非 nova-forge 自身 GUI）：配方库 / 三重校验 /
  CARF 四阶段 / 封版证书 / 人工确认闸门，封版必须点击确认，脚本不自动签发。
- **工程骨架** `render.py`：`pyproject.toml` / 双语启动器 / `Main.qml` / `Stage.qml` /
  `prescript.json` / README / 冒烟用例；生成时跑三重校验（完整性 / Python 语法 / QML 结构 / 清单一致）。
- **离屏实跑校验** `scripts/verify_prescript_app.py`：加载 Main.qml、收集 QML 运行时告警、
  可导出 Chrome 无关的 Qt 截图（`PRESCRIPT_SHOT`）。
- **GUI 界面预览**（CSA 2026-11-26 提案）：孵化工作台舞台 hero 卡新增「👁 界面预览」，
  全窗口 NovaCard 浮层内以 Loader **真 QML 实装渲染**所选配方的 Stage.qml——
  与落盘产物同源单字不变，非截图、非 mock；九配方 chips 可在浮层内独立切换，
  不污染工作台配置态；Esc / 点击遮罩关闭。实现链：
  `gui_model.stage_qml()` 单源 → `bridge.stageQml/previewStage` 写临时副本
  （每配方独立子目录，规避 QML 目录扫描缓存 case-mismatch 假错）→ QML Loader 加载。
  验收脚本新增 `prescript-gui-preview.png` 实拍 + chat/flex 双配方 Ready 断言。
- **徽记可点（pyside-nova 1.3.0 additive 对接 · CSA 22:22 拍板「给 pyside-nova 提改造，
  先升 minor 重签」）**：`NovaIncubator` 新增 `emblemClickable:bool` + `emblemClicked()`
  （API 契约 1.2.0 → 1.3.0 重签）；孵化工作台
  `shell.emblemClickable: true` + `onEmblemClicked: win.openPreview("")`——
  点壳右上角小太阳即看所选应用的真实界面（CSA 原始愿望达成）；
  `[gui]` extra 升 `pyside-nova>=1.3.0`、`API_VERSION` → 1.3.0
  （生成应用依赖下限 `NOVA_FLOOR` 仍 1.2.0：生成物只用 1.2.0 已有面）。
- **一功能一入口（CSA 2026-11-27 拍板）**：pyside-nova 1.3.0 同批追加
  `emblemToolTip:string` 后，徽记挂 `emblemToolTip: "界面预览"`（悬停即见入口说明），
  hero 卡独立「👁 界面预览」按钮摘除——避免双入口重复。
- **tooltip 悬停不显示 · 根因修复（CSA 2026-11-27 两次实测反馈）**：前两轮误判——
  先以为缺「受控写回」（`onUpdateModelValue` 补上仍不显示）。根因是
  **NovaTooltip 根 Item `visible: modelValue` 初始 false，Qt Quick 里不可见 Item 的
  HoverHandler 不参与指针命中 → 内建悬停死锁**（要显示先得 visible，visible 靠
  modelValue，modelValue 又靠内建 hover）。真实 `QTest.mouseMove` 探针实证：
  内建链 hover 后 visible 恒 False，宿主可见 MouseArea 绑定链 hover True / 移开 False。
  壳改**宿主绑定驱动**（`containsMouse` → 500ms Timer → `modelValue` 绑定），
  内部状态 `_tipHovered`（`_` 前缀不进冻结面，指纹 `5d865b2d976af016` 保持零漂移）；
  验收脚本弃「set modelValue 自证」，改 **QTest 真实鼠标悬停断言**（hover→visible=True /
  移开→hidden=True），`docs/prescript-gui-tooltip.png` 悬停实拍气泡可见。
- **体量人性化单位（CSA 22:22 指令）**：文件清单 / 体量 chip 达到 KB/MB/GB
  显示对应单位（`fmtSize()`），不再统一 B。
- **管道条水平居中（CSA 22:22 指令）**：CARF 四阶段行整体
  `horizontalCenter` 居中，不再左贴边。
- **「已落盘」账实不符 · 两层修复（CSA 2026-11-27 三连报）**：
  - **第一层（粘性旗标）**：`_written` / `win.frozen` 是粘性会话旗标，孵化成功过
    一次后改配方 / 目录不复位。修法：桥接 `_update()` 逐字段比对，配置实际变化即
    复位 `written=False`（同值赋值不误伤）；QML `frozen` 改 `readonly` 绑定
    `bridge.written`；文件清单标题动态化（预览·未落盘 ⇄ 已落盘·N 个）。
  - **第二层（真根因 · pyside-nova `NovaInput` 坑位 53）**：UI 仍显示新路径但文件
    落到 `prescript-app`（真实事故：浏览选 `D:/TEST_INCUBATOR` 后孵化落盘到旧目录）。
    最小实验铁证：外部写 `modelValue='SET_A'` 后 `text='SET_A'` 而 `modelValue='SEED'`
    （上一拍）——`NovaInput._emitChange()` 在变更级联里读 `typedValue` 绑定读到旧文本，
    浏览回显时把旧路径经宿主守卫误判 `setPath` **静默改回**。根因修复在
    pyside-nova（`_typedOf(t)` 纯函数直读 `input.text/area.text`，并入 1.3.0 同批）；
    宿主验收脚本新增「输入框回显同步」断言（写入 → `bridge.path` 必须一致，
    回退即坑位 53 复发）。修复后实测：回显同步 ✓ · hatch 落盘 14 个文件精准到
    指定目录 ✓。

### ✅ Tests
- `tests/test_prescript.py` 13 passed / 18 subtests：九配方稳定、七槽齐全、
  「只有一项 loaded=true」（回归 JS 字符串真值 bug）、清单一致、CLI 全路径。
- 九类产物逐个离屏实跑：9/9 根对象存在、0 QML ERROR；九张实拍截图目视验收通过。

### 🔧 Refactored（CSA 2026-11-27 三项拍板）
- **孵化目录语义**：GUI / 浏览框提供的是**孵化根目录**，项目必须在根目录之下以包名
  建独立子目录（如 `D:/TEST_INCUBATOR/nova_incubator_app/`），绝不直接写根目录本身
  ——占满判定也只看工程目录，根目录非空照常孵化；根目录不存在时向上探最近已存在
  祖先判合法性，落盘 `mkdir(parents=True)` 自动补齐。`gui_model.resolve_target()` 单点
  解析，`plan_summary` 新增 `workspace`（用户根目录）与 `root`（工程目录）双字段。
  CLI `--path` 保持「工程目录」显式语义不变（其默认值本就含应用目录名）。
- **桥与界面分离**：`ui/prescript_bridge.py` / `ui/icons_bridge.py` → `bridge/` 新包
  （QObject 桥专属层），`ui/` 只留窗口装配（`icons_window.py` / `saver_window.py`），
  QML 资产 → `ui/qml/`；`pyproject.toml` package-data、命令层与验收脚本引用同步。
- 新增回归 `test_project_nested_under_root_by_package`（根目录非空也合法、
  工程精准落 `<根目录>/<包名>/`、根目录不被写入杂文件）与 `test_resolve_target_defaults`。

### 🐛 Fixed（本轮实跑暴露）
- QML `ApplicationWindow` 需 `import QtQuick.Controls`，补入生成模板。
- JS 数组里 `"false"` 是非空字符串会被判真 → 配方库九项全显示「已装载」；改真布尔值并加回归测试。
- 孵化器内证书区只有舞台宽度 → 原横向排布挤出窗口，改 `Flow` 两列自适应，五件套全可见。
- 组合根默认断点 960/1024/1100 在孵化器内把左右槽全收起 → 舞台内壳断点设 480。
- `NovaAgent` 审批栏长文案与按钮重叠 → 左栏限宽 + `elide`。
- 离屏截图中文方框：补 `QT_QPA_FONTDIR`，并用 `QQuickWindow.grabWindow` 同步抓图（延迟回调中包装会降级为 `QWindow`）。

## [Unreleased] - 2026-11-24

### 🔄 Changed
- **会话接续流程简化为一步**：移除 `snapshot` 子命令与 `snapshot_*.md` 独立归档、移除接续模板
  （`tmpl_prompt.py`）；`prompt` 子命令改为「粘贴含快照的新会话提示词正文 → 一步存盘
  `docs/session-snapshots/prompt{yyyyMMddHH}.md` → 复制剪贴板」，快照内容由用户直接包含在提示词中。
  存量 `snapshot_*.md` 历史文件保留不动；同小时多次生成追加 `_1`、`_2` 避免覆盖。
- 优化 `prompt` 交互提示文案，明确"提示词正文已含会话快照"，剪贴板不可用时给出手动复制引导。

### 🐛 Bug Fixes
- 修复 `saver` 命令启动即抛 `ImportError: attempted relative import beyond top-level package`：
  `resources_rc.py` 位于项目根 `resources/`（包外），改用绝对导入并保留降级保护，与 `icons` 命令一致。
- 修复 `saver` 自动监听失效：`SaverController` 裸调用后被 GC 回收，导致 `signal_parse_requested`
  槽函数虽已发出信号却无人接收。控制器改为挂到窗口上持有，剪贴板→定时器→写入闭环恢复。
- 修复 `pypi` 命令版本查重目标错误：原实现写死查 `"nova-forge"` + 工具自身 `__version__`，
  导致构建 pyside-nova 1.0.0rc1 却报"0.4.10 已存在于 PyPI"。新增 `resolve_pypi_target()`
  从当前项目 pyproject.toml 解析 (包名, 版本)，按 PEP 503 规范化包名，与 dist 产物同源；
  查重时打印目标，便于确认查的是要上传的包。
- 修复 `git` / `publish` 命令在工作区重置或新环境后因 `origin` 丢失导致的
  `fatal: 'origin' does not appear to be a git repository` 崩溃。push 前新增 `ensure_origin()`
  自愈：origin 缺失时按协议偏好自动添加（默认 SSH，`NOVA_GIT_PROTOCOL=https` 可切换）；origin
  已存在则校验指向，指向其他仓库时拒绝推送并给出修正命令，绝不静默改写。
- 修复 push 失败时抛裸 Python traceback 的问题：改为捕获后输出可读诊断（分叉 / 权限 / 网络分类提示）
  并干净地以非零码退出。

### ✅ Tests
- 新增 5 项 origin 自愈单测（缺失添加 / HTTPS 切换 / 同仓库复用 / 异仓库拒绝 / SSH-HTTPS 归一化）。
- 新增 4 项 PyPI 查重目标单测（静态/动态版本解析 / PEP 503 包名规范化 / run_package 查重参数回归守护），
  全量 19 项测试通过。
- 新增 1 项 saver 控制器生命周期单测（控制器必须被窗口持有，防 GC 断开信号槽），全量 20 项通过。
- 新增 4 项 prompt 一步生成单测（CLI 仅暴露 prompt 不暴露 snapshot / 文件名格式与防覆盖 /
  端到端落盘并复制剪贴板 / 空输入忽略），并移除对旧 `_find_latest_snapshot` 的依赖；全量 24 项通过。

## [0.4.10] - 2026-11-23

### 🐛 Bug Fixes
- 修复 `pypi` 命令重复上传同名版本导致的 PyPI 400 Bad Request：上传前新增版本查重，已存在则给出明确提示并终止。
- 修复 CLI 顶层强制导入 PySide6/tkinter 导致无 GUI 依赖环境下 `--help` 崩溃的问题；GUI 命令改为按需加载。
- 修复 `tree` 命令读写编码不一致（BOM 残留）与字符串格式化缺 `f` 前缀的问题。
- 修复 `saver_window.py` 在 Python 3.10/3.11 下导入 `typing.override` 崩溃的兼容性问题。
- 修复 QRC 更新依赖不存在的外部私有包的问题，改为自包含实现并保留已有 alias。
- 修复图标清洗工具硬编码绝对路径、导入即执行副作用的问题。

### ✨ Features & Refactoring
- 新增零外部依赖冒烟测试套件（7 项），接入 CI 与发版前置卡口。
- 打包配置补充 package-data，确保 `styles.qss` 与 `example_structure.txt` 进入 wheel。

## [0.2.0c] - 2026-11-13

### ✨ Features & Refactoring
- **发版双通道重构**:正式上线 `nova-forge publish` (云端 OIDC) 与 `nova-forge build` (本地 twine) 两个独立命令。
- **底层执行器**:抽离并封装 `_runner.py`，统一 `subprocess` 调用，强制 UTF-8 并增加静默成功回显提示。
- **安全解析**:新增 `project_meta.py`，使用 `tomllib` 统一解析 `pyproject.toml`，拒绝静默兜底发版。
- **防冲突机制**:在 `publish` 流水线中注入 `git pull --rebase`，防止远程并发变更导致 Push 失败。

### 🐛 Bug Fixes
- 修复 `cli.py` 中 `publish` 缺少 `-m` 参数时导致默认提交信息被覆盖的问题。
- 修复 `tree_builder.py` 中的盲目异常捕获与未使用变量。
- 彻底清理全量 Ruff 警告（18项），代码全绿灯通过。

## [0.2.0] - 2026-11-12
### ✨ Features
- 正式加入 `tree` 指令，支持根据 `project_structure.txt` 一键生成目录树。
- 完善 `scaffolder.py` 生成的 OIDC 发版流水线模板。

## [0.1.0] - 2026-11-10
### ✨ Features
- 初始版本发布，搭建完整的 `Nova-Forge` 基础骨架。
- 引入 `init` 脚手架指令。
## 15:xx · T59 封版 + 治理基线重锚 + 全链 6→7 + 画廊 A 档 + 书稿第 7~12 章（CSA「接受你的建议，后面一气呵成」· 本轮一气呵成完现）

- **授权与顺序**：CSA 明示接受建议、一气呵成。按依赖微调为**先 T59 封版重签、再重锚治理基线**——反序会把基线锚在旧指纹上、封版后须二次重锚（白做一遍）。
- **T59 封版（NovaSmart 卓越智慧工厂 · 认知底座舞台壳）**：
  - 全库口径扫描 → 双 README（EN/ZH）「industrial HMI」描述改为认知底座（含 T59 同版封版重签注记）、`knowledge-base/壳组件创建与孵化接入SOP-v1.0.0.md` 旧定位句校准、`catalog.py` P12 行业枚举移除（**P11 Kiosk 的三角色/联锁/断连是它自己的契约，零改动**）、`stages.py:2419` 属 P10 `aireport` 样板不动。
  - **J 组机检**：`nova-forge/tests/test_shell_incubation.py` 新增 6 项「零具体 HMI 语义」判红；用**精确判据**（只扫剥掉 `//` 注释后的本体代码，因文件头本就是否定式声明）+ 正向锁。15 → **21 passed / 52 subtests**。
  - **生成器链重跑**：`gen_api_freeze.py` → `gen_component_list.py` → `gen_apidocs.py`；**新指纹 `d7a35b44aabff803`**（`1.16.0`/157 同版未发布封版重签、不跳版本；旧 `c08fac3babdcf539` 转史料零回改）。`docs/components/NovaSmart.md` 与 `docs/ai/api/NovaSmart.json` 自动翻转为「愿景区 + 全局视界带 + 能力域导航 + 主舞台 + 证据带 + 基座带 + 人在回路闸门」；双 README 指纹同步。
- **治理基线重锚（CSA 明示授权）**：`parity/governance_rules.json` 的 `frozen_anchors` 由 `1.14.0/155/35c0bf7d49e5929a` 重锚到 `1.16.0/157/d7a35b44aabff803`；`ratchet_policy.baseline_body` 切到**新建** `parity/archive/governance-baseline-t59.json`（旧归档一律零回改）；写 `calibration_note = T59-sealed-recalibration`（`authorized_by` / `supersedes` / `reason` / `items` / `not_relaxed`），旧 T49-F1 注记移入 `calibration_note_history` 保留为史料。`gen_governance_baseline.py --apply` → `--check` 五重 PASS；棘轮 **77/80 → 80/80**；`test_t45_members` / `test_t46_belonging` / `test_governance_baseline` **28 passed**。**边界：未改 monotone 方向、未删指标、未放宽容差**——是重锚让账实一致，不是擦红线凑绿。
- **全链书数 6→7（T52 同规格）**：`scripts/wordcount.py`（TARGETS / `--target` choices / 七书文案 + 保守下界 30,000）→ `reports/wordcount.json --write`（**七书合计 1,188,548**）· `bridge.py`（BOOK_META / COVER_SOURCES / COVER_PROGRAMMATIC / 两处硬编码元组 / 文案）· `resources_rc.qrc` 登记 + `pyside6-rcc` 重编译（7/7 可读）· `CommandPage.qml` **补第 7 个 `NovaCarouselSlide`** + 选书说明 · `verify_studio.py` 全链断言 6→7（qrc / carousel count / covers / src / origin / asset / 卷首目录 / 全尺寸封皮映射）· `README_zh.md` 门禁注释。
  - **单一权威源收口**：书内 `tools/make_cover.py` 改为只产 1536×2048 全尺寸母版；480×640 qrc 缩略统一由 `src/nova_book/studio/make_covers.py` 派生（七本同规格）。消除双源产出同一文件导致的字节不一致（187,218 B vs 188,489 B）；ch01 / 全书纲领 / README 表述同步。
  - 补漏：`nova-forge/src/nova_forge/cli.py:174` 的 `-k` 帮助原仅列 10 类 → 补齐 12 类（含 `kiosk` / `smart`），`-k kiosk --dry-run` 实证通过。
- **画廊 A 档（真机落地）**：新建 `books/book20261201_01/tools/gen_gallery.py`，`QQuickView` + offscreen + `QQuickWindow.grabWindow()` 出 **5 组件 × 明暗 2 态 = 10 张 640×360 PNG**（`nova-book/images/gallery/`）。**两次真实失败全记录**：① 模板多一个 `}` → QML Syntax error；② 4 处臆造属性名（`outline` / `label` / `caption` / `checked` 只读）→ 真机报错，改从 `api/nova-api-1.16.0.json` 读真实 props 并换 `NovaToggle` → `NovaLinearProgress`。`build.py` 新增 `_for_anthology()` 路径改写（单篇 `../../../images/` ↔ 合订本 `../images/`），修掉合订本裂图。
- **书稿第 7~12 章（六卷十二章全完）**：ch07 21→23 组合根 / ch08 prescript 孵化器 / ch09 组件 Usage 画廊 / ch10 从截图到可跑 / ch11 门禁坑位与诚实边界 / ch12 三十分钟上手。**章节合计 29,146 汉字 · 合订本 35,020 汉字**；`--target all` 七书达标 **PASS / EXIT=0**。
- **门禁实跑（如实）**：`check_all.py --tier static` **3/3 PASS · EXIT=0** · 棘轮 **80/80** · `build.py --check` 幂等 **14/14** · `wordcount.py --check` 零漂移 / `--target all` EXIT=0 · **PASS 工作室自检全绿 · Qt 坏消息 0** · `nova-forge` prescript + shell **36 passed / 81 subtests** · ruff **本轮新增/改动文件全净**（`wordcount.py` 的 `UP009` 为存量，`coding` 行零改动，挂账不修）。
- **分片复验（如实，禁虚报）**：26 文件 **18 PASS / 6 FAIL / 2 CRASH**，工具自报**退出码 1**。重锚消掉 3 个新增 FAIL（t45/t46/governance）；6 个 FAIL 全为**存量硬编码历史锚**（`test_api_freeze` 锚 `1.11.0`，把 `NovaSplitter`/`NovaSmart` 都报成新增，CSA 已拍板不改凑绿）；2 CRASH 为坑位 49 硬边界。`test_t49_new_components` 本轮由 PASS → FAIL 属**二次分片 300s 超时**、非代码回归。外层 `echo "REAL_EXIT=$?"` 的 0 是 `tail` 的退出码、不是全绿。
- **边界**：零 commit / push / tag / PyPI / 站点；发布归 CSA。冻结面现行 `1.16.0` / 157 / **`d7a35b44aabff803`**。

## 16:xx · T61 存量硬锚清理专项 + 画廊 B 档（CSA「你完成 1、2；我发布 3」· 完现）

- **授权边界**：①② 由小诺完成、③ 发布归 CSA；小诺零 commit/push/tag/PyPI，改动全在工作树（CSA 发布时须纳入）。
- **① 5 个存量 FAIL 清零**（分片 18 PASS/6 FAIL/2 CRASH → **23 PASS/1 FAIL/2 CRASH**，工具自报退出码仍 1）：新增 `tests/nova_anchor.py` 为测试锚点唯一派生源（版本号/清单名/类型数/指纹/qmldir 导出数从事实源派生、判据强度不降）；`test_api_freeze`/`test_nova_table`/`test_parity_breadth`/`test_parity_matrix` 不再写死 `1.11.0`/`147`/`9966483…`/`1932`/`862`/`53`，改为清单⇄qmldir⇄治理锚三方一致 + 批次⇄汇总守恒 + 视图由生成物重渲染。
- **`test_i18n` 不是锚点陈旧，是真 bug**：`NovaBreadcrumbs.qml` RTL 游标误从块左缘起算（400 宽容器里三条落在 -25/-173/-306），改从块右缘起算后 328/180/47，41 passed，登记 **坑位 87**；私有 `_layout` 实现改动 → 指纹 `d7a35b44aabff803` 零漂移。
- `parity/scope.json` 12 条 P0 证据按磁盘事实重算派生字段（人工审计字段零改动、未重新人工审计，新增 `disk_evidence_recalibrated_at` 注记）；`docs/PARITY_MATRIX.md` 由 `render_view(matrix, scope)` 重渲染修 `view_body=DRIFT`；`parity/matrix.json` **零回改**——其冻结面仍停在 `1.14.0`，前移须 CSA 明示 + calibration + `--force-resign`（生成器守卫拒绝擅自覆写）。
- 余 1 FAIL = `test_t49_new_components.py` 二次分片 300s 超时/存量断言；2 CRASH = `test_a11y`/`test_smoke` 坑位 49 硬边界；**不称全绿**。
- **② 画廊 B 档**：新建 `nova-book/books/book20261201_01/tools/gen_gallery_full.py`，四条机检规则（只取 kind=component、17 单例跳过；PREFERRED 白名单+字母序≤3 props；按声明类型给值、真机报错精确剔除肇事属性后重试；标题带以下墨量<0.2% 判空不入廊）。产物 `nova-book/images/gallery/b/` **130 类型 × 明暗 2 态 = 260 张 640×360 真机图** + `index.json` + `gallery_b_plan.json`；未入廊 10（6 空白子项 + 4 Handle 不可独立实例化）、剔属性 3 个，**130 不冒充 157**；拆 18 独立子进程避坑位 49、零崩溃片，`--check` PASS（齐备 + 无残留）。ch09 9.7 改写「B 档：把规则写进生成器」，书稿重建 14/14 幂等。
- **门禁**：静态 3/3 PASS·EXIT=0 · 棘轮 80/80 · `check_parity_ops` PASS · `gen_parity_matrix --check` PASS · `build.py --check` 14/14 · `wordcount --check` 零漂移 / `--target all` PASS · 工作室自检 PASS（Qt 坏消息 0）· 新增/改动 py ruff 全净。
- **字数新锚**：第七部 source_total **35,267** / 合订本 **35,532**；七书合计 **1,201,838**（旧 `1,188,548` 转史料不回改）。
- **待明示**：矩阵冻结面前移到 1.16.0 · P0 证据计数已机器重算但未重新人工审计（建议复核 8 条）· 画廊 C 档 · 发布归 CSA。
