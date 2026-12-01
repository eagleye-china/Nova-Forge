# src/nova_forge/templates/tmpl_config.py
# 创建时间：星期二 2026-11-24 21:39

DEFAULT_GITHUB_USER = "eagleye-china"
DEFAULT_REAL_NAME = "单保录"
# 生成工程 pyproject 的初始版本 / 作者邮箱（prescript 与 scaffold 两条链路共用）
DEFAULT_VERSION = "0.1.0"
DEFAULT_AUTHOR_EMAIL = "zdt168@sina.cn"
DEFAULT_DESC_EN = "A stunning, GPU-accelerated desktop application for PySide6."
DEFAULT_DESC_ZH = "基于 PySide6 和 QML 打造的炫酷桌面级应用框架。"
DEFAULT_DEPS = '["PySide6>=6.6", "openai>=1.0", "markdown>=3.5"]'

# GitHub 仓库轻量赞赏主页（仅 custom，不加入 GitHub Sponsors）。
# T53：scaffold / prescript 两条生成链路挂链的网址唯一事实源；换主页只改这一行。
# 说明：这是「请我喝杯咖啡」式的自愿入口，不是收款系统、不需 Stripe / W-8BEN / 律师。
DEFAULT_SPONSOR_URL = "https://ifdian.net/a/eagleye168600"

# ✅ 核心防截断变量
CB = "`" * 3
