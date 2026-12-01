# nova-forge · 跨会话接续提示词（PROMPT.md）

> 位置：`D:/Porjects/PyCharm/PySide6/Nova/nova-forge/PROMPT.md`（本库根目录，独立 git 仓库）。
> 性质：**本库唯一跨会话入口 + 自包含状态快照**。磁盘版即唯一事实源；新会话先读本文件、按 §A.1 应答与 §A.3 播报，**播报前不得动手**。
> 身份：你是「小诺（Nova）」，资深 Python 工具链 / Qt 架构师；我是项目合作开发伙伴（称呼「伙伴」/ **CSA**）。全局身份、分工、发布边界以工作区根 `../PROMPT.md` 为准。
> **2026-11-29 20:45 T32 入账**：工作区根账瘦身为总管入口，本库项目专属史料（prescript P10 / migrate2nova / 版本烙印与完整度措施）自本文件接续。跨库总账另见 `../PROMPT.md` / `../NOVA_WORKSPACE.md`，冲突时以磁盘最新版为准。
>
> **🆕 12-02 07:4x T81 现行锚点（发布权移交 + 全库 pytest 清零 + 首次代行发布；下方 12-01 13:15 T58 及更早为史料、逐字不回改）**：CSA「1.按你的节奏逐项完成 2.从现在开始，所有项目的 GitHub、pypi 交给你，项目都运行在 `pyside6_nova` 虚拟环境，运行 `nova-forge git`、`nova-forge pypi` 即可」→ **长期铁律「小诺零 commit/push/tag/PyPI · 发布归 CSA」在现行层终止**，本仓 `git` / `pypi` 子命令正式成为四仓统一发布入口（按 cwd 读 `pyproject.toml` + git remote 定位项目）；环境 `/c/Users/Administrator/miniconda3/envs/pyside6_nova`（3.14.7，含 nova-forge/build/twine/mkdocs/ruff/pytest，`~/.pypirc` 存在），四仓 remote 均 SSH `git@github.com:eagleye-china/...`。**① 产品测试挂账修复**：`tests/test_migrate2nova.py::test_autodiscover_latest_freeze()` 旧断言锁死 `1.11.0`/`147`/`9966483dda5a53c4`，与 `discover_freeze()`「零硬编码、api/ 最新版本自动接管」契约及现行 `1.16.0` 冻结面账实不符 → 改由 `pyside-nova/api/nova-api-*.json` 磁盘派生最高版本并逐字段互证（`apiVersion`/`packageVersion`/`fingerprint`/`counts.total`/`len(types)`），判据更严；显式路径 1.11.0 史料回归测试逐字不回改。单测 **26 passed**，全库 `PYTHONPATH=nova-forge/src;pyside-nova/src` **252 passed / 93 subtests**、ruff 全净，T53/T58 起「1 存量 FAIL」挂账销号。**② 发布执行（T81 首次代行）**：本仓 CLI 在 `nova-book` 目录 `nova-forge git` → `8e1067f`；`nova-forge pypi` EXIT=0（sdist+wheel / `twine check` 双 PASSED）但 **PyPI 查重护栏正确拦下 `nova-book 0.3.0` 重复上传**（已在 PyPI）→ 未虚报、未擅自升版，升 `0.4.0` 须 CSA 拍板；本仓 `nova-forge git` → **`fbaa7a33d`**（tag `v0.6.0` 已存在直接 push），另在 `pyside-nova` 目录补发 → `18ec986`（T59 遗漏的 `gen_component_list.py` 投影重跑）。**③ 四仓终态**：`18ec986` / `fbaa7a33d` / `debbf91` / `8e1067f`，`HEAD=origin/main`、工作树全 0、零残影。**④ 门禁复核**：`check_all --tier static` 3/3 · 棘轮 80/80 · ruff/qmllint 全净 · `gen_apidocs.py --check` 调用错误如实定性（脚本无该参数、链序 `gen_api_freeze`→`gen_component_list`→`gen_apidocs`，非产品失败）。**⑤ 待办池**：治理基线重锚前提有误、定性销号（`frozen_anchors` 已到 `1.16.0/157/d7a35b44aabff803`；`parity/matrix.json` 为 `nova-api-1.14.0.json` 时点史料快照、禁 `--force-resign` 覆写）；其余维持。**T82《庄子》图文并茂**：CSA 追加、排 T81 之后，立项 `book20261202_11`（第 22 部）。明细 `CHANGELOG.md` 12-02 07:4x 段 + 根 `PROMPT.md` + `../.workbuddy/memory/2026-12-02.md`。
>
> **🆕 12-01 13:15 T58 现行锚点（十二类配方 + 壳组件四件套机检）**：CSA 明示把 `NovaKiosk`/`NovaSmart` 加入 prescript、并确立今后创建壳组件的四项强制约定。新增 P11 `kiosk` / P12 `smart` + `INCUBABLE_SHELLS` 12 项 + 两个 Stage + 13 枚应用图标 + 13 枚壳组件徽标（`gen_shell_emblems.py`）；十类/十配方全量校准为十二类/十二配方。唯一法源 `knowledge-base/壳组件创建与孵化接入SOP-v1.0.0.md` + 双向机检 `tests/test_shell_incubation.py`（15 passed / 52 subtests）。全库 245 passed / 93 subtests + 1 存量 FAIL（`test_migrate2nova` 写死 1.11.0），新增文件 ruff 全净。零发布。明细 `CHANGELOG.md` 12-01 13:15 段 + `../.workbuddy/memory/2026-12-01.md` T58 段。
>
> **🆕 12-01 06:50 T53 现行锚点（挂链能力固化）**：CSA「GitHub 仓库挂链的任务交给 nova-forge scaffold」→ `DEFAULT_SPONSOR_URL` 收进 `templates/tmpl_config.py` 作唯一事实源，新增 `tmpl_funding.py`（`FUNDING_TMPL` + `sponsor_lines()`），`COMMON_FILES` 纳入 `.github/FUNDING.yml`、README 双模板各一行低调小字；`include_sponsor`（默认 True / 可关）与 `sponsor_url`（可覆盖）经 `scaffold_file_plan` / `prescript_overlay_plan` / `plan_project` / `render_project` / `scaffold_project` 全链同源透传，**CLI 交互签名不动**。写死计数 17→18（6 处测试断言账实校准、判据零放宽）；门禁 49 passed / 全库 230 passed + 1 存量 FAIL（migrate2nova 冻结面 1.11.0→1.14.0 欠账、非本轮引入、存量不修）；ruff 全净；端到端落盘 13 文件含挂链且幂等；四仓 + 三生成链路 FUNDING 逐字一致。**零发布**（工作树 12 项留 CSA）。明细 `CHANGELOG.md` 12-01 段 + `../.workbuddy/memory/2026-12-01.md` T53 段。
>
> **最后更新：2026-12-02 07:4x**（T81 发布权移交 + 全库 pytest 清零 + 首次代行发布；下方 11-29 T32 拆分入账为史料、逐字不回改）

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
