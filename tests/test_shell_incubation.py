# tests/test_shell_incubation.py
# 法源：knowledge-base/壳组件创建与孵化接入SOP-v1.0.0.md §3
# 创建时间：2026-12-01
"""壳组件四件套 + 孵化器接入的双向机检（纯静态层）。

CSA 2026-12-01 四条强制约定：徽标 / 应用图标 / 专属暗色+暗标题栏 /
``prescript`` 接入；以及「以后创建了壳组件记得加入孵化器」。本测试把约定
变成判红门禁：``INCUBABLE_SHELLS`` / ``KINDS`` / ``STAGES`` / ``GLYPHS`` /
双 qrc / 冻结面 / 徽标 / 双 README / 暗色链路九组双向对齐，漏登记即 FAIL。

纯静态与逻辑层，**不创建 QGuiApplication**（规避坑位 49 收尾 SIGSEGV）。
冻结面按 ``api/nova-api-*.json`` 版本号自动探测最新，禁硬编码 147 / 1932 / 旧指纹。
"""
from __future__ import annotations

import importlib
import json
import re
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
SCRIPTS = ROOT / "scripts"
NOVA = ROOT.parent / "pyside-nova"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from nova_forge.prescript import stages  # noqa: E402
from nova_forge.prescript.catalog import (  # noqa: E402
    APP_ICON_FILES,
    INCUBABLE_SHELLS,
    INCUBATOR_HUE,
    INCUBATOR_SHELL,
    KIND_CODES,
    KINDS,
)

ICON_GEN = importlib.import_module("gen_app_icons")

QMLDIR = NOVA / "src/pyside_nova/qml/Nova/Composite/LayoutShell/qmldir"
NOVA_ICONS = NOVA / "src/pyside_nova/resources/icons"
NOVA_IMAGES = NOVA / "src/pyside_nova/resources/images"
NOVA_QRC = NOVA / "src/pyside_nova/resources/resources.qrc"
FORGE_ICONS = SRC / "nova_forge/resources/icons"
FORGE_QRC = SRC / "nova_forge/resources/resources.qrc"
DOCS = NOVA / "docs/components"
FREEZE_DIR = NOVA / "api"
SMART_QML = NOVA / "src/pyside_nova/qml/Nova/Composite/LayoutShell/NovaSmart.qml"
MAIN_TPL = SRC / "nova_forge/templates/tmpl_host_main_qml.py"
RENDER = SRC / "nova_forge/prescript/render.py"
READMES = (NOVA / "README.md", NOVA / "README_zh.md")
INCUBATOR_CODE = "incubator"


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _aliases(path: Path) -> set[str]:
    return {a for a in re.findall(r'alias="([^"]+)"', _text(path)) if a.startswith("app-")}


def _exports() -> set[str]:
    return set(re.findall(r"^([A-Za-z]\w*)\s+1\.0\s+", _text(QMLDIR), re.M))


def _latest_freeze() -> dict:
    files = sorted(
        FREEZE_DIR.glob("nova-api-*.json"),
        key=lambda p: tuple(int(x) for x in re.findall(r"\d+", p.stem)),
    )
    assert files, f"未找到冻结面：{FREEZE_DIR}"
    return json.loads(_text(files[-1]))


def _hue_map() -> dict[str, int]:
    rows = {k.code: k.hue for k in KINDS}
    rows[INCUBATOR_CODE] = INCUBATOR_HUE
    return rows


class TestShellRegistration(unittest.TestCase):
    """A/B：可孵化壳 ↔ 配方 ↔ 舞台 ↔ 图标字形，四表双向对齐。"""

    def test_incubable_shells_match_kinds(self) -> None:
        self.assertEqual(set(INCUBABLE_SHELLS), {k.shell for k in KINDS})
        self.assertEqual(len(INCUBABLE_SHELLS), len(KINDS))
        self.assertEqual(len(set(INCUBABLE_SHELLS)), len(INCUBABLE_SHELLS))

    def test_codes_match_stages_and_glyphs(self) -> None:
        codes = set(KIND_CODES)
        glyphs = set(ICON_GEN.GLYPHS) - {INCUBATOR_CODE}
        self.assertEqual(codes, set(stages.STAGES))
        self.assertEqual(codes, glyphs)

    def test_incubator_host_is_not_a_recipe(self) -> None:
        self.assertNotIn(INCUBATOR_SHELL, INCUBABLE_SHELLS)
        self.assertNotIn(INCUBATOR_CODE, KIND_CODES)
        self.assertIn(INCUBATOR_CODE, ICON_GEN.GLYPHS)

    def test_every_kind_has_component_doc(self) -> None:
        for k in KINDS:
            self.assertTrue((DOCS / f"{k.shell}.md").is_file(), k.shell)


class TestIconAndQrcChain(unittest.TestCase):
    """C/D：13 枚图标 ↔ 双仓实体 ↔ 双 qrc 别名 ↔ qmldir ↔ 冻结面。"""

    def test_icon_files_match_catalog_in_both_repos(self) -> None:
        expected = set(APP_ICON_FILES)
        self.assertEqual({p.name for p in NOVA_ICONS.glob("app-*.svg")}, expected)
        self.assertEqual({p.name for p in FORGE_ICONS.glob("app-*.svg")}, expected)

    def test_qrc_alias_forms_are_repo_specific(self) -> None:
        # pyside-nova 无后缀 / nova-forge 带 .svg 后缀：历史惯例，禁统一
        self.assertEqual(_aliases(NOVA_QRC), {n[:-4] for n in APP_ICON_FILES})
        self.assertEqual(_aliases(FORGE_QRC), set(APP_ICON_FILES))

    def test_every_shell_is_exported_in_qmldir(self) -> None:
        exports = _exports()
        self.assertTrue(set(INCUBABLE_SHELLS) <= exports)
        self.assertIn(INCUBATOR_SHELL, exports)
        self.assertEqual(len(exports), 23, "13 孵化壳 + 10 布局原语 = 23 导出")

    def test_freeze_records_all_incubable_shells(self) -> None:
        freeze = _latest_freeze()
        types = freeze["types"]
        for shell in INCUBABLE_SHELLS:
            self.assertIn(f"Nova.Composite.LayoutShell.{shell}", types, shell)
        self.assertEqual(freeze["counts"]["modules"]["Nova.Composite.LayoutShell"], 23)
        self.assertEqual(freeze["counts"]["total"], len(types))


class TestShellQmlContract(unittest.TestCase):
    """E：每个壳 QML 具备专属暗色令牌 + 已注册的应用图标引用。"""

    def test_signature_dark_and_app_icon(self) -> None:
        aliases = _aliases(NOVA_QRC)
        rows = [(k.code, k.shell) for k in KINDS]
        rows.append((INCUBATOR_CODE, INCUBATOR_SHELL))
        for code, shell in rows:
            with self.subTest(shell=shell):
                qml = _text(QMLDIR.parent / f"{shell}.qml")
                self.assertIn("_themeHue", qml, f"{shell} 缺专属色相令牌")
                self.assertIn("_signatureOn", qml, f"{shell} 缺专属暗色态令牌")
                self.assertIn(f"qrc:/icons/app-{code}", qml, f"{shell} 图标引用悬空")
                self.assertIn(f"app-{code}", aliases, f"{shell} qrc 未注册")


class TestEmblemsAndReadmes(unittest.TestCase):
    """F/G：13 枚徽标 ↔ catalog 色相 ↔ 双 README 引用。"""

    def test_emblem_set_is_exact_and_xml_parseable(self) -> None:
        hues = _hue_map()
        expected = {f"emblem-{code}.svg" for code in hues}
        self.assertEqual({p.name for p in NOVA_IMAGES.glob("emblem-*.svg")}, expected)
        for code, hue in hues.items():
            with self.subTest(code=code):
                text = _text(NOVA_IMAGES / f"emblem-{code}.svg")
                root = ET.fromstring(text)
                self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
                self.assertIn(f"hue {hue}°", text, f"{code} 色相与 catalog 不符")

    def test_hues_are_unique(self) -> None:
        hues = _hue_map()
        self.assertEqual(len(set(hues.values())), len(hues), "专属色相不得重复")

    def test_generator_check_is_green(self) -> None:
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / "gen_shell_emblems.py"), "--check"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_both_readmes_reference_all_emblems(self) -> None:
        for path in READMES:
            text = _text(path)
            for code in _hue_map():
                with self.subTest(readme=path.name, code=code):
                    self.assertIn(f"emblem-{code}.svg", text)


class TestSignatureDarkChrome(unittest.TestCase):
    """H：专属暗色态 + Windows 原生暗标题栏链路（约定 3）。"""

    def test_main_template_starts_in_signature_dark(self) -> None:
        main = _text(MAIN_TPL)
        for token in (
            'property string themeMode: "signature"',
            "NovaTheme.setDark",
            "signal darkChromeChanged",
            "darkChromeChanged(true)",
        ):
            self.assertIn(token, main, token)

    def test_bootstrap_syncs_native_title_bar(self) -> None:
        render = _text(RENDER)
        for token in (
            "def _sync_title_bar(dark: bool)",
            "DwmSetWindowAttribute",
            "darkChromeChanged.connect(_sync_title_bar)",
            "QTimer.singleShot(10, lambda: _sync_title_bar(True))",
        ):
            self.assertIn(token, render, token)


class TestNovaSmartZeroHmiSemantics(unittest.TestCase):
    """J：`NovaSmart` 封版口径 —— 零具体 HMI 信息（T59 · CSA 12-01 明示）。

    判据是**精确的、非放宽的**：只扫「去掉 `//` 注释后的本体代码」。理由：
    `NovaSmart.qml` 文件头本就用**否定式**声明「不含告警分级 / 角色权限 /
    写操作 / 联锁 / 断连 / 工艺点位 / 行业产线」，若连注释一起扫，正向的
    否定声明会被误判成违规 —— 那是判据粗糙，不是实现有问题（T53 先例）。
    """

    HMI_WORDS = (
        "告警分级", "三级告警", "四角色", "角色权限", "写操作", "写操作审计",
        "联锁", "断连冻结", "高危二次确认", "工艺点位", "产线", "熔炉",
        "铝电解", "发电", "离散装配", "中控调度",
    )
    SLOTS = (
        "brandSlot", "horizonSlot", "navSlot", "stageSlot",
        "detailSlot", "statusSlot", "gateSlot",
    )
    INTENT_SIGNALS = (
        "laneRequested", "viewRequested", "actionIntent",
        "reviewRequested", "suspendRequested", "exportRequested",
    )
    LAW_SOURCE = ("六", "主线", "五", "问", "闭环", "L1", "L5", "可证伪", "可降级", "可审计")

    @staticmethod
    def _body(path: Path) -> str:
        """剥掉整行 `//` 注释，只留可执行/声明本体。"""
        out = []
        for line in _text(path).splitlines():
            if line.lstrip().startswith("//"):
                continue
            out.append(line)
        return "\n".join(out)

    def test_shell_body_has_no_hmi_business_words(self) -> None:
        body = self._body(SMART_QML)
        self.assertTrue(body.strip(), "NovaSmart.qml 本体为空")
        hits = [w for w in self.HMI_WORDS if w in body]
        self.assertEqual(
            hits, [],
            f"NovaSmart 壳本体出现具体 HMI 业务语义（须移到注入槽位）：{hits}",
        )

    def test_shell_exposes_seven_neutral_slots(self) -> None:
        body = self._body(SMART_QML)
        for slot in self.SLOTS:
            self.assertIn(f"property alias {slot}", body, slot)

    def test_shell_emits_only_neutral_intents(self) -> None:
        body = self._body(SMART_QML)
        for sig in self.INTENT_SIGNALS:
            self.assertRegex(body, rf"signal\s+{sig}\s*\(", sig)

    def test_shell_header_declares_law_source(self) -> None:
        """正向锁：头部必须指明著作法源与认知骨架，而非空泛描述。"""
        text = _text(SMART_QML)
        for token in self.LAW_SOURCE:
            self.assertIn(token, text, f"头部缺法源锚点：{token}")
        self.assertIn("智慧工厂", text)
        self.assertTrue(
            ("零具体 HMI" in text) or ("不含任何具体 HMI" in text),
            "头部须显式声明「零具体 HMI 信息」边界",
        )

    def test_smart_stage_body_has_no_hmi_business_words(self) -> None:
        stage = stages.STAGES["smart"]
        body = "\n".join(
            ln for ln in stage.splitlines() if not ln.lstrip().startswith("//")
        )
        hits = [w for w in self.HMI_WORDS if w in body]
        self.assertEqual(hits, [], f"STAGES['smart'] 舞台出现具体行业/HMI 语义：{hits}")

    def test_smart_kind_does_not_enumerate_industries(self) -> None:
        kind = next(k for k in KINDS if k.code == "smart")
        blob = " ".join(
            [kind.zh, kind.en, kind.tagline, kind.pitch, kind.role]
            + [f"{a}{b}" for a, b in kind.metrics]
            + [f"{a}{b}" for a, b in kind.gates]
            + [f"{a}{b}" for a, b in kind.deliverables]
            + list(kind.focus)
        )
        hits = [w for w in self.HMI_WORDS if w in blob]
        self.assertEqual(hits, [], f"P12 配方出现具体行业枚举：{hits}")
        for token in ("认知底座", "五", "闭环"):
            self.assertIn(token, blob, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
