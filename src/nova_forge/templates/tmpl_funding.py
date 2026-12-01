# src/nova_forge/templates/tmpl_funding.py
# 创建时间：星期二 2026-12-01 06:45

"""GitHub 仓库轻量赞赏挂链模板（T53 · 交由 scaffold 自动生成）。

单一事实源：``tmpl_config.DEFAULT_SPONSOR_URL`` 是网址的唯一落点；
``FUNDING_TMPL`` 只留 ``$SPONSOR_URL`` 占位，由 ``build_context`` 注入，
因此 scaffold 与 prescript 两条生成链路共用同一份配置、零模板漂移。

口径与工作区四仓已生效的 ``.github/FUNDING.yml`` 逐字一致：仅写
``custom``、不写 ``github``（未加入 GitHub Sponsors），无需 Stripe /
W-8BEN / 律师；README 小字「完全自愿、不设回报」。
"""

FUNDING_TMPL = """\
# GitHub 仓库页 Sponsor 按钮：仅跳转至自定义赞助页，不启用 GitHub 托管收款计划。
# 仅写 custom，不写 github（未加入 GitHub Sponsors），无需 Stripe / W-8BEN / 律师。
custom: ["$SPONSOR_URL"]
"""

_SPONSOR_LINE_EN = (
    '<p align="center"><sub>If this project helps you, you can '
    '<a href="{url}">buy me a coffee</a> ☕ — entirely optional, '
    "no strings attached.</sub></p>"
)
_SPONSOR_LINE_ZH = (
    '<p align="center"><sub>如果这个项目帮到你，欢迎 '
    '<a href="{url}">请我喝杯咖啡</a> ☕ —— 完全自愿，不设任何回报。</sub></p>'
)


def sponsor_lines(url: str) -> tuple[str, str]:
    """返回 (英文, 中文) 两行低调赞助小字；URL 由调用方单一事实源注入。"""
    return _SPONSOR_LINE_EN.format(url=url), _SPONSOR_LINE_ZH.format(url=url)
