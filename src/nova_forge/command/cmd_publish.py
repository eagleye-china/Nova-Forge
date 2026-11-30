# src/nova_forge/command/cmd_publish.py
# 创建时间：星期二 2026-11-24 21:39

import sys

from ..utils.project_meta import (
    ensure_git_repo,
    ensure_origin,
    ensure_push_base,
    get_project_info,
)
from ._runner import run
from .cmd_git import _push_or_die, build_commit_message


def run_publish(commit_msg: str | None = None, feature: str | None = None):
    """⭐ 高手专属:一键提交、同步、推 GitHub、打 Tag 触发 Actions"""
    github_user, repo_name, project_name, version = get_project_info()
    tag_name = f"v{version}"

    message = build_commit_message(tag_name, commit_msg, feature)

    print(f"🚀 开始自动提交流水线【{project_name}】 (v{version})...")
    print(f"📦 关联仓库: {github_user}/{repo_name}")
    print(f"💬 提交信息: {message}")

    # 自愈：确保 Git 仓库 + origin 就绪（scaffold 创建的项目从未 git init，
    # 历史版本在此处以 exit 128 抛裸 traceback）。
    if ensure_git_repo():
        print("🆕 检测到项目尚未初始化 Git 仓库，已自动执行 `git init -b main`。")
    try:
        remote_url = ensure_origin(github_user, repo_name)
    except RuntimeError as exc:
        print(f"\n❌ 发版前置准备失败：{exc}", file=sys.stderr)
        raise SystemExit(1) from None
    print(f"🔗 远程地址: {remote_url}")

    run(["git", "add", "."])
    run(["git", "commit", "-m", message], ignore_error=True)

    # 自愈：与 `nova-forge git` 共用同一条推送基线，行为对齐。
    # 旧实现 `git pull --rebase origin main` 对 unrelated histories 无效，
    # 且 ignore_error=True + 空 except 把失败静默吞掉，push 仍被 (fetch first) 拒。
    try:
        base_status = ensure_push_base("main")
    except RuntimeError as exc:
        print(f"\n❌ 推送基线准备失败：{exc}", file=sys.stderr)
        raise SystemExit(1) from None
    print(f"🔀 推送基线: {base_status}")

    _push_or_die(["git", "push", "origin", "main"], "推送 main 分支")

    tags = run(["git", "tag"]).stdout.split()
    if tag_name not in tags:
        run(["git", "tag", tag_name])
        print(f"✅ 标签 {tag_name} 创建成功。")
    else:
        print(f"⚠️ 标签 {tag_name} 已存在，将直接推送。")

    _push_or_die(["git", "push", "origin", tag_name], f"推送标签 {tag_name}")
    print("\n🎉 推送成功！请前往 GitHub Actions 查看自动发版流水线！")
