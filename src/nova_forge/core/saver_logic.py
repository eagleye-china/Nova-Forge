# src/nova_forge/core/saver_logic.py
# 创建时间：星期二 2026-11-24 21:39
"""
Nova Multi-Block 源码/文档保存工具 - 业务解析层
负责正则提取、路径安全校验、文件读写操作。
v1.1.0 升级：支持 Markdown 四反引号包裹，支持相对任意目录路径（如写书），去除强制注释头。
"""

import re
from pathlib import Path

EXTENSION_LANG_MAP = {
    ".py": "Python",
    ".qml": "QML",
    ".md": "Markdown",
    ".json": "JSON",
    ".txt": "Text",
}

# 升级版正则：
# 1. 允许没有任何前缀的裸路径
# 2. 允许带有 # 或 // 前缀
# 3. 移除了对 src, tools 等特定目录的死限制，支持 卷一/第01章.md 这样的相对路径
PATH_PATTERN = re.compile(
    r"^\s*(?:(?://|#)\s*)?([^\s]+?\.(?:qml|py|md|json|txt|qmldir))\s*$",
    re.MULTILINE,
)


def extract_blocks(text: str) -> list[dict]:
    """从原始文本中提取代码块元数据。"""
    blocks = []
    lines = text.splitlines()

    # 1. 剥离最外层的四个反引号 ````markdown 和 ````
    if lines and lines[0].strip().startswith("````"):
        lines = lines[1:]
    if lines and lines[-1].strip() == "````":
        lines = lines[:-1]

    current_path = None
    current_lang = None
    code_lines = []

    for line in lines:
        match = PATH_PATTERN.match(line)
        if match:
            # 遇到新的路径标识，结算上一个文件
            if current_path and code_lines:
                blocks.append(_finalize_block(current_path, current_lang, code_lines))
                code_lines = []

            current_path = match.group(1).strip()
            file_name = Path(current_path).name
            ext = Path(current_path).suffix.lower()

            current_lang = None
            if file_name == "qmldir":
                current_lang = "QML-Dir"
            elif ext in EXTENSION_LANG_MAP:
                current_lang = EXTENSION_LANG_MAP[ext]

            # 注意：路径行本身不加入 code_lines，它只是元数据
            continue

        if current_path:
            # 之前这里有对 ``` 的状态机切换，在 Markdown 写作中会导致内部代码块丢失，
            # 既然我们已经用路径行做切割，直接保留原样即可（让 Markdown 保持原有的代码块）
            code_lines.append(line)

    if current_path and code_lines:
        blocks.append(_finalize_block(current_path, current_lang, code_lines))

    return blocks


def _finalize_block(rel_path: str, lang: str, code_lines: list) -> dict:
    """结算单个块，清理首尾多余空行，不再强制注入注释头"""
    # 去除首尾的空行
    while code_lines and not code_lines[0].strip():
        code_lines.pop(0)
    while code_lines and not code_lines[-1].strip():
        code_lines.pop()

    # 【修改点】不再拼接 expected_header（如 // path 或 # path）
    # 直接将提取到的纯内容作为文档/代码的正文
    raw_code = "\n".join(code_lines) + "\n"

    return {"lang": lang, "path": rel_path, "raw_code": raw_code}