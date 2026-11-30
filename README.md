# Nova-Forge 🛠️

> **The ultimate project forging tool for PySide6 ecosystems. Scaffold, deploy, and publish enterprise-grade applications in seconds.**

**English** | [简体中文](https://github.com/eagleye-china/Nova-Forge/blob/main/README_zh.md)

[![PyPI version](https://img.shields.io/pypi/v/nova-forge?color=blue&label=PyPI)](https://pypi.org/project/nova-forge/)
[![Python Version](https://img.shields.io/pypi/pyversions/nova-forge)](https://pypi.org/project/nova-forge/)
[![License](https://img.shields.io/badge/license-MIT-green)](https://github.com/eagleye-china/Nova-Forge/blob/main/LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/eagleye-china/Nova-Forge?style=social)](https://github.com/eagleye-china/Nova-Forge)

📖 **[Read the Full User Guide (USAGE.md)](https://github.com/eagleye-china/Nova-Forge/blob/main/docs/USAGE.md)**

**Nova-Forge** is a blazing-fast CLI tool designed to eliminate the boilerplate of modern Python desktop and mobile applications. 

Stop copying and pasting `pyproject.toml`, fumbling with MIT licenses, or manually configuring WSL2 for Android deployment. With a single command, Nova-Forge generates complete architectures, automates Git/PyPI publishing, and cross-compiles Android APKs seamlessly on Windows.

## ✨ Core Features

- 🏗️ **`nova-forge scaffold`**: Interactively creates a complete, production-ready desktop or mobile project equipped with CI/CD and bilingual docs.
- 📱 **`nova-forge apk`**: **(Windows Only)** Zero-config Android APK builder. Automatically bridges Windows and WSL2, injecting NDK, Python environments, and dependencies to compile `.apk` files in one click.
- 🌲 **`nova-forge tree`**: Builds an entire directory structure instantly from a simple text-based tree diagram.
- 🔄 **`nova-forge rename`**: Safely rename project folders, package names, and global references in one go.
- 🚀 **`nova-forge publish` / `git` / `pypi`**: Enterprise-grade release pipelines. Automatically commit, push, tag, trigger GitHub Actions, or publish directly to PyPI.
- 🧬 **`nova-forge prescript`**: **Hatch an app, not a skeleton.** Generates one of ten production-grade PySide6 applications hosted by pyside-nova's `NovaIncubator` seven-slot workbench — each with a real business stage (agent console, inline copilot, digital-employee fleet, intent orbit, enterprise desktop, chat workbench, touch-first mobile, adaptive workspace, deployment wizard, AI report workbench), a prescript manifest, CARF pipeline, three-way validation and a human-only freeze gate.
- 🔄 **`nova-forge migrate2nova`**: **100% coverage migration, zero silent omissions.** One-shot QtWidgets → pyside-nova assistant. Default **dry-run**; `--scaffold` writes `Main.qml` / `main.py` / `MIGRATION_TODO.md` / `migration-report.json` only after five contract gates pass. The mapping is generated from the pyside-nova API freeze (`nova-api-1.11.0.json`, 147 types) — never hand-written; unknown Qt names fall back to `MANUAL` instead of silently disappearing. Original `.py` files are never modified, and a QML load failure degrades back to the original window. Old name `migrate_to_nova` stays as a hidden alias.

## 📦 Installation

```bash
pip install nova-forge
```

## 🛠️ Quick Start

### 1. Scaffold a New Project
```bash
nova-forge scaffold
```
Follow the interactive prompts. It will generate `pyproject.toml`, bilingual READMEs, a robust `.gitignore`, and GitHub Actions workflows.

### 2. The Magic: One-Click Android APK
If you are on Windows and developing a mobile app with PySide6, forget the nightmare of configuring WSL2, NDK, and Gradle manually. Just run:

```bash
nova-forge apk
```
*Enter your Windows project path, and Nova-Forge will automatically spin up WSL2, build the APK using the isolated Linux toolchain, copy the `.apk` back to your Windows folder, and gracefully shut down WSL to save memory.*

### 3. Generate Directory Structure
Paste your layout into `project_structure.txt` and run:
```bash
nova-forge tree
```

### 4. Hatch a Prescript Application
```bash
nova-forge prescript --list                              # ten recipes P1–P10
nova-forge prescript --kind chat --path ./mei-chat       # generate & self-check
nova-forge prescript --kind aireport --path ./ai-report  # P10 · AI report workbench
cd mei-chat && python -m mei_chat.app                    # run it
```
Requires `pyside-nova>=1.2.0` for the generated apps. The `--gui` workbench extra (which renders component docs with `NovaMarkdown`) requires `pyside-nova>=1.4.0`. See [PRESCRIPT_GALLERY.md](https://github.com/eagleye-china/Nova-Forge/blob/main/docs/PRESCRIPT_GALLERY.md) for screenshots of all ten stages.

### 5. Migrate an Existing QtWidgets App
```bash
nova-forge migrate2nova --path ./my_app              # dry-run: 100% disposition report
nova-forge migrate2nova --path ./my_app --scaffold   # write scaffold after all five gates pass
nova-forge migrate2nova --list-mapping               # audit the freeze-driven mapping
nova-forge migrate2nova --restore <backup-id>       # roll back artifacts
```
Dry-run by default, original `.py` files untouched, QML load failure degrades back to the original window, and `migrate_to_nova` remains a hidden alias. See `MIGRATION_TODO.md` for the human-readable per-control disposition and `migration-report.json` for the machine-readable one.

## 📜 License

MIT License. See [LICENSE](https://github.com/eagleye-china/Nova-Forge/blob/main/LICENSE) for details.

<p align="center"><sub>If this project helps you, you can <a href="https://ifdian.net/a/eagleye168600">buy me a coffee</a> ☕ — entirely optional, no strings attached.</sub></p>