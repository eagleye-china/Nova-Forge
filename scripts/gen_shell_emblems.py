# scripts/gen_shell_emblems.py
# 创建时间：2026-12-01
# 法源：knowledge-base/壳组件创建与孵化接入SOP-v1.0.0.md §1 约定 1
"""生成 13 枚壳组件横幅徽标 SVG（幂等 · 单一事实源）。

十三个组件 = 十二配方壳（``catalog.KINDS``）+ ``NovaIncubator`` 宿主。
色相 ``hue`` 直接取自 catalog，与 ``gen_app_icons.py`` 的图标台账同源，
禁止在徽标里另写死色值。产物落在 ``pyside-nova`` 的
``src/pyside_nova/resources/images/``，供两个 README 的壳组件矩阵引用；
脚本留在 nova-forge 侧，避免 pyside-nova 反向依赖孵化器。

设计约束：
- 纯几何底 + 专属色相环 + ASCII 组件名（中文 / 公式一律不进 SVG，零字体依赖）；
- 头部注释固定 ``hue <N>°``，供 tests/test_shell_incubation.py 双向核对；
- 徽标只用于 README（浏览器渲染），故可用 ``<text>``；应用图标仍须纯几何
  （QtSvg 不渲染 textPath）且不用渐变，二者约束不同，不得互相套用。

用法：
    python scripts/gen_shell_emblems.py            # 生成（内容一致则跳过）
    python scripts/gen_shell_emblems.py --check   # 只校验，不落盘；不一致 exit 1
"""
from __future__ import annotations

import colorsys
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from nova_forge.prescript.catalog import (  # noqa: E402
    INCUBATOR_HUE,
    INCUBATOR_SHELL,
    KINDS,
)

OUT_DIR = (
    ROOT.parent / "pyside-nova" / "src" / "pyside_nova" / "resources" / "images"
)
INCUBATOR_CODE = "incubator"


def specs() -> list[tuple[str, str, int]]:
    """十三枚徽标规格：从 catalog 单一事实源派生，不另立台账。"""
    rows = [(k.code, k.shell, k.hue) for k in KINDS]
    rows.append((INCUBATOR_CODE, INCUBATOR_SHELL, INCUBATOR_HUE))
    return rows


def _hsv_hex(hue: int, sat: float, val: float) -> str:
    r, g, b = colorsys.hsv_to_rgb(hue / 360.0, sat, val)
    return f"#{round(r * 255):02X}{round(g * 255):02X}{round(b * 255):02X}"


def render(code: str, shell: str, hue: int) -> str:
    bright = _hsv_hex(hue, 0.62, 0.98)
    mid = _hsv_hex(hue, 0.72, 0.78)
    dim = _hsv_hex(hue, 0.55, 0.42)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<!-- emblem-{code}.svg · {shell} · hue {hue}° · 由 nova-forge/scripts/gen_shell_emblems.py 生成，禁手改 -->
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 88" width="320" height="88"
     role="img" aria-label="{shell} shell emblem">
  <rect x="1" y="1" width="318" height="86" rx="14" fill="#0D1424" stroke="#23304A"/>
  <rect x="10" y="12" width="64" height="64" rx="14" fill="{dim}"/>
  <circle cx="42" cy="44" r="22" fill="none" stroke="{bright}" stroke-width="6"/>
  <circle cx="42" cy="44" r="9" fill="#F4F8FF"/>
  <path d="M42 20 L42 29 M42 59 L42 68 M18 44 L27 44 M57 44 L66 44"
        stroke="{bright}" stroke-width="3" stroke-linecap="round"/>
  <text x="88" y="40" fill="#EAF2FF" font-family="Inter, 'Segoe UI', sans-serif"
        font-size="19" font-weight="700" letter-spacing="0.4">{shell}</text>
  <text x="88" y="62" fill="#8FA3C4" font-family="Inter, 'Segoe UI', sans-serif"
        font-size="11" letter-spacing="1.6">SHELL EMBLEM · {code.upper()}</text>
  <rect x="268" y="26" width="40" height="36" rx="9" fill="{dim}" stroke="{mid}"/>
  <text x="288" y="50" text-anchor="middle" fill="{bright}"
        font-family="Inter, 'Segoe UI', sans-serif" font-size="13" font-weight="700">{hue}°</text>
  <rect x="10" y="79" width="300" height="3" rx="1.5" fill="{bright}"/>
</svg>
'''


def main(argv: list[str]) -> int:
    check = "--check" in argv
    rows = specs()
    drift: list[str] = []

    if not check:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
    for code, shell, hue in rows:
        name = f"emblem-{code}.svg"
        path = OUT_DIR / name
        text = render(code, shell, hue)
        if path.exists() and path.read_text(encoding="utf-8") == text:
            continue
        drift.append(name)
        if not check:
            path.write_text(text, encoding="utf-8")

    if check:
        if drift:
            print(f"[check] ✗ {len(drift)} 枚徽标与 catalog 色相台账不一致：{', '.join(drift)}")
            return 1
        print(f"[check] ✓ {len(rows)} 枚壳组件徽标与 catalog 色相台账一致")
        return 0

    print(f"[gen] {len(rows)} 枚壳组件徽标已同步 · {len(drift)} 项写入 · 目录 {OUT_DIR}")
    for code, shell, hue in rows:
        print(f"  emblem-{code}.svg{'':<12} {shell:<20} hue {hue}°")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
