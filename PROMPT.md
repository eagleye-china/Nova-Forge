# nova-forge · 跨会话接续提示词（PROMPT.md）

> 位置：`D:/Porjects/PyCharm/PySide6/Nova/nova-forge/PROMPT.md`（本库根目录，独立 git 仓库）。
> 性质：**本库唯一跨会话入口 + 自包含状态快照**。磁盘版即唯一事实源；新会话先读本文件、按 §A.1 应答与 §A.3 播报，**播报前不得动手**。
> 身份：你是「小诺（Nova）」，资深 Python 工具链 / Qt 架构师；我是项目合作开发伙伴（称呼「伙伴」/ **CSA**）。全局身份、分工、发布边界以工作区根 `../PROMPT.md` 为准。
> **2026-11-29 20:45 T32 入账**：工作区根账瘦身为总管入口，本库项目专属史料（prescript P10 / migrate2nova / 版本烙印与完整度措施）自本文件接续。跨库总账另见 `../PROMPT.md` / `../NOVA_WORKSPACE.md`，冲突时以磁盘最新版为准。
>
> **🆕 12-01 06:50 T53 现行锚点（挂链能力固化）**：CSA「GitHub 仓库挂链的任务交给 nova-forge scaffold」→ `DEFAULT_SPONSOR_URL` 收进 `templates/tmpl_config.py` 作唯一事实源，新增 `tmpl_funding.py`（`FUNDING_TMPL` + `sponsor_lines()`），`COMMON_FILES` 纳入 `.github/FUNDING.yml`、README 双模板各一行低调小字；`include_sponsor`（默认 True / 可关）与 `sponsor_url`（可覆盖）经 `scaffold_file_plan` / `prescript_overlay_plan` / `plan_project` / `render_project` / `scaffold_project` 全链同源透传，**CLI 交互签名不动**。写死计数 17→18（6 处测试断言账实校准、判据零放宽）；门禁 49 passed / 全库 230 passed + 1 存量 FAIL（migrate2nova 冻结面 1.11.0→1.14.0 欠账、非本轮引入、存量不修）；ruff 全净；端到端落盘 13 文件含挂链且幂等；四仓 + 三生成链路 FUNDING 逐字一致。**零发布**（工作树 12 项留 CSA）。明细 `CHANGELOG.md` 12-01 段 + `../.workbuddy/memory/2026-12-01.md` T53 段。
>
> **最后更新：2026-12-01 06:50**（T53 挂链能力固化；下方 11-29 T32 拆分入账为史料、逐字不回改）

---

## A. 新会话开场区（最高优先级）

### A.1 接续暗语与三段式

- 伙伴唤醒：**「小诺，小诺，接续」** → 小诺：「伙伴，小诺已到位。」→ 报「最后更新」时间 → 按 §A.3 逐条播报 → 「以下是新的待办事项，请指示。」
- 三段式：身份确认 → 实质播报（待办池按优先级，标出主线与待拍板项）→ 交还控制权。播报后**不自行开工**，等指示。双呼为唯一触发词。
- 指令语法：给编号 → 先复述范围；`按推荐` → 按既定方案启动；一句新任务 → 当场追加编号并开工；只说暗语 → 只播报、不动手。**只有完成才销号**，编号不复用；CSA 结案未完成项须标注「议题结案、非交付完成」。

### A.2 事实源优先级

1. 本文件（磁盘最新版）；2. `CHANGELOG.md`（版本史，现行 `0.6.0` / Unreleased P10）+ `GUARDIAN_COVENANT.md`（最高准则）；3. 手册 `README.md` / `README_zh.md` / `HOW_TO_PUBLISH.md`；4. 快照 `docs/session-snapshots/`（`prompt` 子命令生成）；5. 全局 `../PROMPT.md` / `../NOVA_WORKSPACE.md`。冲突时以上游优先，史料不回改。

### A.3 待办池（逐条播报清单）

**待办池 0 项 · 下一个 T32（全局编号，见根账）**。

- ★ 活跃主线：**无**。T0/T2/T3/T4~T7/T9~T31 均已完现销号或 CSA 议题结案；11-28 各任务均为「一句新任务 → 当轮完现」，未占 T 编号。
- 待拍板项：升 pin（`observed=2.36.0` / `pinned=2.35.5`，至欠账清零）· D3 周期自动化 P3 · P2 完现 / P3 运营 · 站点/域名。
- 归 CSA 事项：nova-forge `5c6b10017`（P10 提交）仍 ahead 1 / 未 push；所有 commit / push / tag / PyPI / 站点发布。

---

## §0 现行状态（唯一）

**定位**：企业级 Python 工具链 CLI（`nova-forge`），含 `prescript`（应用孵化）、`migrate2nova`（QtWidgets → pyside-nova 迁移）、`snapshot` / `prompt`（会话上下文接续）、`tree` / `saver` 等 12 个命令。

**版本 / 发布**：**0.6.0 已由 CSA 发布**（tag `v0.6.0` → `aaba3764d` = HEAD = `origin/main`，PyPI LATEST RELEASE `nova_forge-0.6.0-py3-none-any.whl` + sdist，CSA 截图确认 git + PyPI 双成功）。HEAD `5c6b10017` `feat(prescript): 纳入第 10 配方 P10 = NovaAIReport`（20 文件 / 467+/88-，ahead 1 / 未 push，发布归 CSA）。11-29 20:10 只读核对工作树 11 行。

**D1 / D4 目标**：全量面 100% 可解释 + 适用域内 P0 100% 机检固化（非 120+ 组件 1:1）；`observed=2.36.0`、`pinned=2.35.5` 至欠账清零（升 pin 独立议题）。

## §1 prescript P10 = NovaAIReport（11-28 10:24 纳入，Unreleased）

- 可孵化配方 **9 → 10**：新增 **P10 = `NovaAIReport` 智能报表工作台**（第 21 组合根，仪表钢蓝专属主题 258°），`--kind aireport` / `P10` 均可指定；CLI help / `--list` / GUI 配方库 / 下拉框 / 预览 chips 全随 `catalog.KINDS` 单一事实源扩展，不另立清单。
- 新增 `STAGES["aireport"]`（`stages.py`）：七槽本地业务舞台（对标带 / 归因诊断轨 / 主报表 / 预测区间带 / 问数轨 / 审批闸门 / 人工确认浮层），纯 QML 自包含、无 Python `setContextProperty` 模型依赖，主报表用本地 JS 数组；审批只发意图不自动写盘。`breakpoint: 700`，与 `chat` 同档。
- 配方编号解析正则 `[pP]\d` → `[pP]\d{1,2}`，`P10` 正确映射；`APP_ICON_FILES` 改「十配方（含 P10）+ 孵化器宿主」单源，消除 `app-aireport.svg` 重复登记；图标 11 枚内容零改。
- 验收：`tests/test_prescript.py` + GUI + 标题栏 + README hero + 布局：**99 passed / 35 subtests**；`prescript --kind aireport` 实跑生成 17 文件、**4/4 校验通过**；生成 `Stage.qml` 经 `qmllint -I` **RC=0 / 0 Error**；`gen_app_icons.py --check` ✓ 11 枚一致。
- 边界：**不升版、不重签、不发布**，P10 随下一次 minor 生效，`pyproject.toml` 仍 0.6.0；gem 发布与 tag 归 CSA。

## §2 migrate2nova（T3 完现销号 · 0.6.0）

- 主命令 **`nova-forge migrate2nova`**（旧名 `migrate_to_nova` 保留隐藏 alias，史料不圆场 / 交叉引用不断）：QtWidgets → pyside-nova 迁移助手，默认 **dry-run**，`--scaffold` 才写盘。
- 迁移包 `src/nova_forge/migrate/`：`freeze.py`（冻结面唯一法源，自动探测同级 `pyside-nova/api/nova-api-*.json` 最新版本，现为 1.11.0 / 147 类型 / 指纹 `9966483dda5a53c4`）· `rules.py`（**72 条**处置规则，`AUTO/RUNTIME/NATIVE/MANUAL` + `UNKNOWN_RULE` 兜底 MANUAL，零静默遗漏）· `scanner.py`（纯 AST 扫描，不导入 PySide6）· `contract.py`（五道契约门）· `backup.py`（`%TEMP%/nova-scratch/` 自建自删 / `--restore` 回滚）· `scaffold.py`（QML 优先、加载失败降级回原窗口类）· `report.py`（人读 + 机读）· `plan.py`（契约门 FAIL 抛 `ContractBlockedError`，一字节不写）。
- **100% 口径**：试验田 22 个唯一 Qt 名全部进入 `AUTO 11 / MANUAL 2 / NATIVE 5 / RUNTIME 4` 四类处置，零静默遗漏；原 `.py` 零改动；22/22 名可解析。

## §3 版本烙印 + 完整度措施（11-28 12:35 CSA 采纳 A 类）

- **版本烙印**：双语 README 现状表增 `Observed upstream 2.36.0` + pinned 标注；`scripts/check_version_imprint.py` 4 项机检 PASS 4/4（pin↔matrix/breadth 投影、pin↔双语现状表、Inspired by / ACK §4 禁用词零命中、D3 ratified + scope_ref 指回 pin），不挂 `check_all.py --tier static`。
- **完整度措施**：`docs/PARITY_MATRIX.md` §1.1 / `docs/PARITY_BREADTH.md` §1.2 三层并列 literal **2.62%** / explainable **55.38%** / test_frozen **2.62%**（P0 8.04 / 56.44 / 8.04%）+ 验收红线（GAP 保守下界 / 机检独立计 / 面外不算分子）。
- **P1 机读矩阵**：上游 156 条目 / 2408 成员项（sig `694ec4f514deac83`）→ matrix sig `35548a2652c9dd63`：1932 逐项 / `ALIGNED 45 · MAPPED 808 · N/A 217 · GAP 862` / 零悬空 100% / 三档字面 2.62% · 可解释 55.38% · 机检固化 2.62%（仅 NovaTable 全表机检）。P0 12 配对 / 613 项 / 267 GAP / 56.44% / 8.04%。
- **P2 广度台账（先列出，未完现）**：`parity/breadth.json` sig `943ef27d61f6919e8...`；L1 13 · L2 110 · L3 13 · L4 20；B0 25 · B1 12 · B2 66 · B3 53；53 条无对应 / 兜底 0 / L0·L5·L6 面外。
- **D3 跟进节奏（09:37 核定）**：T1 交付前离线硬门（唯一阻断 rc 1）+ T2 每周双源周巡（只登记）+ T3 阻断类 C0/C1/C5 即时响应；准实时不做、周期自动化留 P3。法源 `upstream/cadence.json`（ratified）、视图 `docs/PARITY_CADENCE.md`。

## §4 关键文件地图

| 用途 | 文件 |
|---|---|
| 最高准则 | `GUARDIAN_COVENANT.md` |
| 版本史 | `CHANGELOG.md`（0.6.0 / Unreleased P10） |
| prescript 事实源 | `src/nova_forge/prescript/catalog.py`（`KINDS` 十配方单源）· `stages.py` · `gui_model.py` |
| 迁移实现 | `src/nova_forge/migrate/`（freeze / rules / scanner / contract / backup / scaffold / report / plan） |
| 会话接续 | `docs/session-snapshots/`（`snapshot` / `prompt` 子命令生成） |
| 发布手册 | `HOW_TO_PUBLISH.md` · `CHANGELOG.md` |
| 测试 | `tests/`（smoke + prescript + GUI + 标题栏等） |

## §5 工作树 / 发布边界

- `5c6b10017` ahead 1 / 未 push；**commit / push / tag / PyPI / 站点全归 CSA**，小诺只做只读核查与构建验证。
- 构建环境差异：`python -m build --no-isolation` 在 `pyside6_nova` 环境缺 `setuptools`，须用 base `/c/Users/Administrator/miniconda3/python.exe`（setuptools 75.1.0）；CI 走 `pip install -e .` 不受影响。非代码缺陷。

## §6 铁律

1. 生成物禁手改：快照 / API JSON / 灰度过检产物由生成器派生，改源后重跑生成器。
2. 单一事实源：`KINDS` / 冻结面 `api/nova-api-*.json` 自动探测，禁手写类型清单。
3. 交付必带：CHANGELOG → 测试 → 门禁 → 账本闭环；红灯先定性（工具/环境 vs 产品）。
4. 史料不圆场 · 账实不符必校准 · 退场不留残影 · 法源链不留悬空。
5. 播报后不自行开工；发布归 CSA；交付即记账。
