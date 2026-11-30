# Nova-Forge 🛠️

> **PySide6 生态的终极项目锻造工具。数秒内搭建、发版并打包企业级桌面与移动端应用。**

[English](https://github.com/eagleye-china/Nova-Forge/blob/main/README.md) | **简体中文**

[![PyPI version](https://img.shields.io/pypi/v/nova-forge?color=blue&label=PyPI)](https://pypi.org/project/nova-forge/)
[![Python Version](https://img.shields.io/pypi/pyversions/nova-forge)](https://pypi.org/project/nova-forge/)
[![License](https://img.shields.io/badge/license-MIT-green)](https://github.com/eagleye-china/Nova-Forge/blob/main/LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/eagleye-china/Nova-Forge?style=social)](https://github.com/eagleye-china/Nova-Forge)

📖 **[阅读完整使用手册 (USAGE_zh.md)](https://github.com/eagleye-china/Nova-Forge/blob/main/docs/USAGE_zh.md)**

**Nova-Forge** 是一款专为现代 Python 应用打造的极速 CLI 锻造工具。

告别复制粘贴 `pyproject.toml`、手动配置 WSL2 环境、或痛苦地新建几百个空文件夹的日子。只需一行命令，Nova-Forge 就能为你生成企业级工程架构、接管 Git/PyPI 自动发版，甚至**在 Windows 上一键将项目打包为 Android APK**。

## ✨ 核心特性

- 🏗️ **`nova-forge scaffold`**:交互式生成企业级桌面端/移动端项目，自带 GitHub Actions 自动发版流水线。
- 📱 **`nova-forge apk`**:**(Windows 专属黑科技)** 全自动安卓打包。自动穿透 Windows 和 WSL2 底层，无感注入 NDK、Python 虚拟环境与专属轮子，一键编译出 `.apk` 并回传 Windows 目录。
- 🌲 **`nova-forge tree`**:根据一段简单的树形文本，瞬间生成完整的工程目录结构。
- 🔄 **`nova-forge rename`**:一键重命名项目文件夹、包名与全局依赖引用。
- 🚀 **`nova-forge publish` / `git` / `pypi`**:企业级发版流水线。自动提交、打 Tag、推 GitHub 触发 Actions，或直传 PyPI。
- 🧬 **`nova-forge prescript`**:**一键孵化的是应用，不是骨架。** 用 pyside-nova 的 `NovaIncubator` 七槽工作台承载十类企业级 PySide6 应用（智能体任务台 / 协作副驾 / 数字员工队伍 / 意图轨道 / 企业桌面 / 对话工作台 / 移动触控 / 自适应工作区 / 部署向导 / 智能报表工作台），每类都有真实业务舞台、配方清单、CARF 四阶段、三重校验与「必须人工点击」的封版闸门。
- 🔄 **`nova-forge migrate2nova`**:**100% 覆盖迁移，零静默遗漏。** 一键 QtWidgets → pyside-nova 迁移助手，默认 **dry-run**；`--scaffold` 在五道契约门全绿后才写 `Main.qml` / `main.py` / `MIGRATION_TODO.md` / `migration-report.json`。映射表由 pyside-nova API 冻结面（`nova-api-1.11.0.json`，147 类型）自动生成、**不手写 Nova 类型清单**；未知 Qt 名一律兜底 `MANUAL` 而非悄悄消失。原 `.py` 零改动，QML 加载失败自动降级回原窗口。旧名 `migrate_to_nova` 保留为隐藏 alias。

## 📦 安装

```bash
pip install nova-forge
```

## 🛠️ 使用指南

### 1. 交互式脚手架
```bash
nova-forge scaffold
```
根据提示输入项目信息，瞬间获得包含文档、LICENSE 和 CI/CD 的标准化工程。

### 2. 魔法时刻:一键打包安卓 APK
如果您在 Windows 下开发 PySide6 移动应用，请忘掉配置 WSL2、NDK 和 Gradle 的噩梦，直接运行:

```bash
nova-forge apk
```
*输入您的 Windows 项目绝对路径，Nova-Forge 会全自动唤醒 WSL2，分配 Linux 编译沙盒，打包完成后将 `.apk` 悄悄放回您的项目目录，并自动关闭 WSL 释放内存。*

### 3. 目录树生成
把你的 AI 架构规划粘贴到 `project_structure.txt`，然后运行:
```bash
nova-forge tree
```

### 4. 一键孵化 Prescript 应用
```bash
nova-forge prescript --list                               # 十类配方 P1–P10
nova-forge prescript --kind chat --path ./mei-chat        # 生成并跑三重校验
nova-forge prescript --kind aireport --path ./ai-report   # P10 · 智能报表工作台
cd mei-chat && python -m mei_chat.app                     # 直接运行
```
生成的应用需要 `pyside-nova>=1.2.0`；`--gui` 工作台（README 文档由 `NovaMarkdown` 渲染）需要 `pyside-nova>=1.4.0`。十类舞台实拍见 [PRESCRIPT_GALLERY.md](https://github.com/eagleye-china/Nova-Forge/blob/main/docs/PRESCRIPT_GALLERY.md)。

### 5. 迁移存量 QtWidgets 应用
```bash
nova-forge migrate2nova --path ./my_app              # dry-run：逐项 100% 处置报告
nova-forge migrate2nova --path ./my_app --scaffold   # 五道契约门全绿后才落盘
nova-forge migrate2nova --list-mapping               # 审计冻结面驱动的映射表
nova-forge migrate2nova --restore <backup-id>       # 回滚产物
```
默认 dry-run、原 `.py` 零改动、QML 加载失败自动降级回原窗口，旧名 `migrate_to_nova` 保留为隐藏 alias。逐控件处置见 `MIGRATION_TODO.md`，机读报告见 `migration-report.json`。

## 📜 开源协议

MIT License，允许商用和二次修改。

<p align="center"><sub>如果这个项目帮到你，欢迎 <a href="https://ifdian.net/a/eagleye168600">请我喝杯咖啡</a> ☕ —— 完全自愿，不设任何回报。</sub></p>