# tests/test_sponsor_scaffold.py
# 创建时间：星期二 2026-12-01 06:50
"""T53：GitHub 轻量赞赏挂链交由 scaffold 自动生成的契约回归。

纯逻辑层，不导入 PySide6（规避坑位 49）。守护三件事：
① 网址单一事实源 + FUNDING.yml 与四仓已生效口径逐字一致；
② scaffold / prescript 两条链路同源，双语 README 各带一行低调小字；
③ ``include_sponsor=False`` 三项一并退场、零残留，``sponsor_url`` 可覆盖。
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from nova_forge.command.cmd_scaffolder import scaffold_project  # noqa: E402
from nova_forge.core.scaffold_logic import (  # noqa: E402
    prescript_overlay_plan,
    scaffold_file_plan,
)
from nova_forge.prescript.render import plan_project  # noqa: E402
from nova_forge.templates import DEFAULT_SPONSOR_URL  # noqa: E402

URL = "https://ifdian.net/a/eagleye168600"
FUNDING_BODY = (
    "# GitHub 仓库页 Sponsor 按钮：仅跳转至自定义赞助页，不启用 GitHub 托管收款计划。\n"
    "# 仅写 custom，不写 github（未加入 GitHub Sponsors），无需 Stripe / W-8BEN / 律师。\n"
    f'custom: ["{URL}"]\n'
)


class TestSponsorSingleSource(unittest.TestCase):
    """网址只有一个落点，改一处全链生效。"""

    def test_default_url_is_ifdian_creator_page(self) -> None:
        self.assertEqual(DEFAULT_SPONSOR_URL, URL)

    def test_funding_template_matches_four_repos_verbatim(self) -> None:
        plan = scaffold_file_plan("/tmp/T53Demo")
        self.assertIn(".github/FUNDING.yml", plan)
        self.assertEqual(plan[".github/FUNDING.yml"], FUNDING_BODY)

    def test_funding_has_no_github_key_or_stale_domain(self) -> None:
        body = scaffold_file_plan("/tmp/T53Demo")[".github/FUNDING.yml"]
        self.assertIn("custom:", body)
        self.assertNotIn("\ngithub:", body)
        self.assertNotIn("afdian.com", body)
        self.assertNotIn("换成你的主页", body)

    def test_sponsor_url_override_flows_everywhere(self) -> None:
        alt = "https://example.org/a/mine"
        plan = scaffold_file_plan("/tmp/T53Demo", sponsor_url=alt)
        self.assertIn(alt, plan[".github/FUNDING.yml"])
        self.assertIn(alt, plan["README.md"])
        self.assertIn(alt, plan["README_zh.md"])
        self.assertNotIn(URL, plan[".github/FUNDING.yml"])


class TestSponsorInBothChains(unittest.TestCase):
    """scaffold 与 prescript 共用 COMMON_FILES 单一事实源，零模板漂移。"""

    def test_bilingual_readmes_each_carry_one_low_key_line(self) -> None:
        plan = scaffold_file_plan("/tmp/T53Demo")
        for rel, lang in (("README.md", "buy me a coffee"),
                          ("README_zh.md", "请我喝杯咖啡")):
            text = plan[rel]
            self.assertIn(URL, text, rel)
            self.assertIn(lang, text, rel)
            self.assertIn("no strings attached" if rel == "README.md"
                          else "完全自愿", text, rel)
            self.assertEqual(text.count(URL), 1, rel)  # 恰一行，不堆叠

    def test_prescript_overlay_and_plan_are_same_source(self) -> None:
        overlay = prescript_overlay_plan("/tmp/T53Demo", app_name="Demo",
                                         package="demo_app")
        self.assertIn(".github/FUNDING.yml", overlay)
        self.assertEqual(overlay[".github/FUNDING.yml"], FUNDING_BODY)

        project = plan_project("chat", "/tmp/T53Demo", "Demo", "demo_app", "0.6.0")
        self.assertEqual(project.files[".github/FUNDING.yml"], FUNDING_BODY)
        for rel in ("README.md", "README_zh.md"):
            self.assertIn(URL, project.files[rel], rel)
        # 账实同源：manifest.files / README 结构树 / 实际落盘清单三方一致
        self.assertEqual(set(project.manifest["files"]), set(project.files))
        for rel in project.files:
            self.assertIn(rel, project.files["README.md"], rel)
        self.assertEqual(len(project.files), 18)


class TestSponsorOptOut(unittest.TestCase):
    """不招摇、可自选：关闭时三项一并退场，零残留。"""

    def test_scaffold_plan_opt_out_has_no_sponsor_artifacts(self) -> None:
        plan = scaffold_file_plan("/tmp/T53Demo", include_sponsor=False)
        self.assertNotIn(".github/FUNDING.yml", plan)
        for rel in ("README.md", "README_zh.md"):
            self.assertNotIn("ifdian.net", plan[rel], rel)
            self.assertNotIn("buy me a coffee", plan[rel], rel)
            self.assertNotIn("请我喝杯咖啡", plan[rel], rel)
            self.assertNotIn("SPONSOR_LINE", plan[rel], rel)  # 占位符零残留

    def test_prescript_overlay_opt_out_has_no_sponsor_artifacts(self) -> None:
        overlay = prescript_overlay_plan("/tmp/T53Demo", app_name="Demo",
                                         package="demo_app", include_sponsor=False)
        self.assertNotIn(".github/FUNDING.yml", overlay)
        self.assertNotIn("ifdian.net", overlay["README_zh.md"])
        project = plan_project("chat", "/tmp/T53Demo", "Demo", "demo_app", "0.6.0",
                               include_sponsor=False)
        self.assertNotIn(".github/FUNDING.yml", project.files)
        for rel in ("README.md", "README_zh.md"):
            self.assertNotIn("ifdian.net", project.files[rel], rel)
        self.assertEqual(set(project.manifest["files"]), set(project.files))
        self.assertEqual(len(project.files), 17)

    def test_opt_out_is_idempotent_with_disk(self) -> None:
        """非交互落盘：默认带挂链；关闭时磁盘上零 FUNDING.yml。"""
        with tempfile.TemporaryDirectory() as tmp:
            with_link = Path(tmp) / "with_link"
            scaffold_project(with_link, quiet=True)
            self.assertTrue((with_link / ".github" / "FUNDING.yml").is_file())
            self.assertEqual(
                (with_link / ".github" / "FUNDING.yml").read_text(encoding="utf-8"),
                FUNDING_BODY,
            )
            no_link = Path(tmp) / "no_link"
            scaffold_project(no_link, quiet=True, include_sponsor=False)
            self.assertFalse((no_link / ".github" / "FUNDING.yml").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
