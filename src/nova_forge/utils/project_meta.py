# src/nova_forge/utils/project_meta.py
# 创建时间：星期二 2026-11-24 21:39

import os
import re
import subprocess
from pathlib import Path

try:
    import tomllib  # Python 3.11+
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib


_VERSION_RE = re.compile(r'^__version__\s*=\s*["\']([^"\']+)["\']', re.MULTILINE)


def _resolve_dynamic_version(root: Path, data: dict) -> str | None:
    """解析 PEP 621 dynamic version（当前支持 hatchling 的 path 模式）。"""
    project = data.get("project") or {}
    if "version" not in (project.get("dynamic") or []):
        return None

    version_conf = data.get("tool", {}).get("hatch", {}).get("version", {})
    rel_path = version_conf.get("path")
    if not rel_path:
        raise ValueError(
            "pyproject.toml 声明 version 为 dynamic，"
            "但缺少 [tool.hatch.version].path，无法确定版本号。"
        )

    version_file = root / rel_path
    if not version_file.exists():
        raise FileNotFoundError(f"动态版本文件不存在：{version_file}")

    match = _VERSION_RE.search(version_file.read_text(encoding="utf-8"))
    if not match:
        raise ValueError(f"未能从 {version_file} 中解析 __version__。")
    return match.group(1)


def read_project_meta(root: Path | None = None) -> tuple[str, str]:
    """返回 (项目名, 版本号)。唯一解析入口，解析失败直接抛错，绝不静默兜底。"""
    root = root or Path.cwd()
    toml_path = root / "pyproject.toml"
    if not toml_path.exists():
        raise FileNotFoundError(f"未找到 {toml_path}，无法确定版本号。")

    with open(toml_path, "rb") as f:
        data = tomllib.load(f)

    # 兼容 PEP 621 [project] 与 Poetry [tool.poetry]
    section = data.get("project") or data.get("tool", {}).get("poetry", {})
    name = section.get("name")
    version = section.get("version") or _resolve_dynamic_version(root, data)
    if not name or not version:
        raise ValueError("pyproject.toml 中缺少 name 或 version，拒绝继续发版。")
    return name, version


def read_github_owner(root: Path | None = None) -> tuple[str, str]:
    """从 git remote 解析 (owner, repo)，失败回退默认值。"""
    root = root or Path.cwd()
    fallback = ("eagleye-china", root.name)
    try:
        result = subprocess.run(
            ["git", "remote", "get-url", "origin"],
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            cwd=root,
        )
        remote_url = result.stdout.strip()
        if "github.com" not in remote_url:
            return fallback
        if remote_url.startswith("git@"):
            parts = remote_url.split(":")[1].split("/")
        else:
            parts = remote_url.split("/")
        return parts[0] if remote_url.startswith("git@") else parts[-2], parts[
            -1
        ].replace(".git", "")
    except Exception:
        return fallback


def get_project_info(root: Path | None = None) -> tuple[str, str, str, str]:
    """统一获取当前项目的基本信息 (GitHub用户, 仓库名, 项目名, 版本号)"""
    github_user, repo_name = read_github_owner(root)
    project_name, version = read_project_meta(root)
    return github_user, repo_name, project_name, version


def _origin_url(owner: str, repo: str) -> tuple[str, str]:
    """按协议偏好构造 (ssh_url, https_url)。协议由 NOVA_GIT_PROTOCOL 决定（默认 ssh）。"""
    ssh = f"git@github.com:{owner}/{repo}.git"
    https = f"https://github.com/{owner}/{repo}.git"
    return ssh, https


def _repo_key_from_url(url: str) -> str | None:
    """从 remote URL 提取 'owner/repo' 归一化键，用于校验指向。非 GitHub 返回 None。"""
    url = (url or "").strip()
    if "github.com" not in url:
        return None
    if url.startswith("git@"):
        path = url.split(":", 1)[-1]
    else:
        # https://github.com/owner/repo(.git)
        path = url.split("github.com/", 1)[-1]
    path = path.strip("/").removesuffix(".git")
    parts = path.split("/")
    if len(parts) < 2:
        return None
    return f"{parts[0]}/{parts[1]}".lower()


def ensure_git_repo(root: Path | None = None) -> bool:
    """确保 ``root`` 是 Git 仓库；不是则初始化并把 HEAD 显式落到 main。

    历史故障：``nova-forge scaffold`` 创建的项目从未执行 ``git init``，
    随后 ``nova-forge git`` / ``publish`` 在 ``ensure_origin()`` 的
    ``git remote add`` 处以 exit 128（fatal: not a git repository）崩溃，
    并抛出裸 ``CalledProcessError`` traceback。此函数作为发版前置步骤自愈。

    - 已是 Git 仓库 → 直接返回 False，零副作用（幂等）；
    - 不是仓库 → ``git init -b main``（后续流程统一 push origin main）；
      兼容 git < 2.28 时回退为 ``git init`` + ``symbolic-ref``。

    Returns:
        True 表示本次新建了仓库；False 表示原本已是仓库。
    """
    root = root or Path.cwd()
    probe = subprocess.run(
        ["git", "rev-parse", "--git-dir"],
        check=False, capture_output=True, text=True,
        encoding="utf-8", errors="replace", cwd=root,
    )
    if probe.returncode == 0:
        return False

    init = subprocess.run(
        ["git", "init", "-b", "main"],
        check=False, capture_output=True, text=True,
        encoding="utf-8", errors="replace", cwd=root,
    )
    if init.returncode != 0:
        # git < 2.28 不支持 -b：普通 init 后手动把 HEAD 指向 main
        init = subprocess.run(
            ["git", "init"],
            check=False, capture_output=True, text=True,
            encoding="utf-8", errors="replace", cwd=root,
        )
        if init.returncode == 0:
            subprocess.run(
                ["git", "symbolic-ref", "HEAD", "refs/heads/main"],
                check=False, capture_output=True, text=True,
                encoding="utf-8", errors="replace", cwd=root,
            )
    if init.returncode != 0:
        detail = (init.stderr or init.stdout or "").strip()
        raise RuntimeError(f"自动初始化 Git 仓库失败（{root}）：{detail}")
    return True


def ensure_origin(owner: str, repo: str, root: Path | None = None) -> str:
    """确保 Git 仓库与 origin remote 就绪，返回最终使用的 URL。

    历史故障（两层）：
    1. ``nova-forge scaffold`` 创建的项目从未 ``git init``，导致
       ``git remote add`` 以 exit 128 崩溃并抛裸 traceback；
    2. 工作区重置 / 新环境后 origin 丢失，``git push origin main`` 直接失败。

    此函数作为 push 前置步骤自愈两层状态，绝不静默改写既有配置：

    - 目录不是 Git 仓库 → 先 ``ensure_git_repo()`` 初始化（main 分支）；
    - origin 不存在 → 按 NOVA_GIT_PROTOCOL（默认 ssh，可设 https）添加；
    - origin 已存在且指向本仓库 → 原样复用（尊重用户既有配置，不覆盖）；
    - origin 已存在但指向别的仓库 → 抛错，绝不静默改写 / 误推到错误仓库。
    """
    root = root or Path.cwd()
    ensure_git_repo(root)

    ssh_url, https_url = _origin_url(owner, repo)
    protocol = (os.environ.get("NOVA_GIT_PROTOCOL") or "ssh").strip().lower()
    preferred = https_url if protocol in ("https", "http") else ssh_url
    target_key = f"{owner}/{repo}".lower()

    probe = subprocess.run(
        ["git", "remote", "get-url", "origin"],
        check=False, capture_output=True, text=True,
        encoding="utf-8", errors="replace", cwd=root,
    )
    if probe.returncode != 0:
        added = subprocess.run(
            ["git", "remote", "add", "origin", preferred],
            check=False, capture_output=True, text=True,
            encoding="utf-8", errors="replace", cwd=root,
        )
        if added.returncode != 0:
            detail = (added.stderr or added.stdout or "").strip()
            raise RuntimeError(
                f"添加 origin 失败：{detail}。"
                f"请确认目录 {root} 是有效 Git 仓库，且对 {preferred} 有访问权限。"
            )
        return preferred

    current = probe.stdout.strip()
    existing_key = _repo_key_from_url(current)
    if existing_key is not None and existing_key != target_key:
        raise RuntimeError(
            f"origin 已指向 {existing_key}（{current}），与目标仓库 {target_key} 不符。"
            f"请人工确认后执行 `git remote set-url origin {preferred}`。"
        )
    # 非 GitHub URL（如内网镜像）无法确定归属，尊重用户配置，原样复用
    return current


# GitHub 建仓时勾选生成的文件（Initial commit 的典型内容）。
# 仅当远端 **全部** 文件都在此白名单内，才允许自动并入本地历史。
_INIT_REPO_FILES = frozenset({
    ".gitignore", ".gitattributes", ".editorconfig",
    "LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE",
    "README", "README.md", "README.rst", "README_zh.md",
    "CONTRIBUTING.md",
})


def _run_git(args: list[str], root: Path) -> subprocess.CompletedProcess:
    """仓库内执行 git，统一 UTF-8 且绝不抛异常（由调用方判定 returncode）。"""
    return subprocess.run(
        ["git", *args],
        check=False, capture_output=True, text=True,
        encoding="utf-8", errors="replace", cwd=root,
    )


def ensure_push_base(branch: str = "main", root: Path | None = None) -> str:
    """确保本地 ``branch`` 可 fast-forward 推到远端，返回可读状态串。

    历史故障（第三层）：``scaffold`` 创建的项目首次推到 GitHub 时，远端往往
    已有建仓时生成的 ``Initial commit``（.gitignore / LICENSE 等），与本地
    脚手架历史 **无共同祖先**。此时 ``git push`` 被 ``(fetch first)`` 拒绝，
    而 ``git pull --rebase`` 对 unrelated histories 无效（且失败曾以
    ``ignore_error=True`` 被静默吞掉），发版必然中断。

    自愈策略（严格限定，绝不静默覆盖他人提交、绝不自动强推）：

    - 远端 HEAD 已是本地 HEAD 的祖先 → 无需处理，可直接 fast-forward 推送；
    - 远端领先 / 真分叉（有共同祖先）→ 抛可读诊断，交人工 rebase / merge；
    - 无共同祖先，且远端 **仅含初始化白名单文件** →
      ``git merge --allow-unrelated-histories -X ours`` 把远端初始提交接进
      本地历史：双方历史均保留、零强推、同名文件保留本地版本；
    - 无共同祖先但远端含真实内容 → 抛错，绝不自动覆盖。

    ``NOVA_GIT_NO_AUTO_MERGE=1`` 可关闭自动合并（只诊断、不改本地历史）。
    fetch 失败时返回 ``skipped``，让后续 push 给出最准确的原始错误。
    """
    root = root or Path.cwd()
    if _run_git(["fetch", "origin", branch], root).returncode != 0:
        return "skipped: 远端不可达或无该分支，交由 push 给出原始诊断"

    if _run_git(["rev-parse", "HEAD"], root).returncode != 0:
        return "skipped: 本地尚无提交，交由首次 push 处理"
    if _run_git(["merge-base", "--is-ancestor", "FETCH_HEAD", "HEAD"], root).returncode == 0:
        return "up-to-date: 远端 HEAD 已是本地祖先，可直接 fast-forward 推送"

    has_common = _run_git(["merge-base", "HEAD", "FETCH_HEAD"], root).returncode == 0
    if has_common:
        raise RuntimeError(
            "本地与远端存在真实分叉（有共同祖先），自动合并可能覆盖他人提交。\n"
            f"  请人工执行 `git pull --rebase origin {branch}` 后再重试，"
            "或由你确认强推策略。"
        )

    # unrelated histories：仅允许远端为「空仓库初始化提交」
    tree = _run_git(["ls-tree", "-r", "--name-only", "FETCH_HEAD"], root)
    remote_files = [p.strip() for p in tree.stdout.splitlines() if p.strip()]
    if not remote_files or not all(p in _INIT_REPO_FILES for p in remote_files):
        preview = ", ".join(remote_files[:8]) or "(空树)"
        raise RuntimeError(
            f"远端与本地无共同祖先，且远端含非初始化文件（{preview} ...），"
            "自动合并会覆盖他人内容。\n"
            f"  请人工合并 `git merge --allow-unrelated-histories origin/{branch}`，"
            "或明确授权强推策略。"
        )

    if (os.environ.get("NOVA_GIT_NO_AUTO_MERGE") or "").strip().lower() in ("1", "true", "yes"):
        raise RuntimeError(
            "已通过 NOVA_GIT_NO_AUTO_MERGE 关闭自动合并；"
            f"远端为初始化提交（{len(remote_files)} 文件），请人工合并或确认强推策略。"
        )

    merge = _run_git(
        [
            "merge", "--allow-unrelated-histories", "-X", "ours", "--no-edit",
            "-m", "chore: 合并远端初始化提交（nova-forge 首次推送自愈）",
            "FETCH_HEAD",
        ],
        root,
    )
    if merge.returncode != 0:
        _run_git(["merge", "--abort"], root)
        detail = f"{merge.stdout}\n{merge.stderr}".strip()
        raise RuntimeError(f"自动合并远端初始化提交失败，已回滚（merge --abort）：{detail}")
    return (
        f"merged: 已安全并入远端初始化提交（{len(remote_files)} 文件）；"
        "未强推、双方历史均保留、同名文件沿用本地版本"
    )
