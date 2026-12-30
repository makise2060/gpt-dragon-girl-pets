# 更新记录

## 0.0.2 — 2026-12-30

- 将项目许可协议更换为 **MIT + No Capture License (MITNC-1.1)**（SPDX: `LicenseRef-MITNC-1.1`），并同步更新中英文说明与安全检查文档。

## 0.0.1 — 2026-12-30

- 首个公开合集版本，采用多角色目录结构（`pets/<id>/` + `docs/images/<id>/`），支持多套宠物在 Codex 宿主中共存切换。
- 收录两套完整 Codex v2 无损透明 WebP 图集（`1536 × 2288`，8 × 11 格，73 有效帧 + 15 全透明空格）：
  - **GPT小龙娘（`chatgpt-dragon-girl`）**：白发紫瞳元气 Q 版，微笑呼吸、悬停招手、抱轻薄本连续敲键盘。
  - **降智GPT小龙娘（`nerfed-gpt-dragon-girl`）**：全程大白眼不闭眼 + 流口水，融入豆袋沙发葛优躺、怀抱 OpenAI Logo 抱枕、受阻融化摊成“白毛龙娘饼”及葛优躺敲键盘等摆烂反差演出。
- 提供统一 Windows 安装脚本 `install.ps1`，支持一键安装全部角色（默认）或按 `-Pet <id>` 单独安装，内置清单白名单校验、VP8L 图集头校验、旧目录备份与 SHA-256 复制核验。
- 提供离线交互展厅 `preview.html`（零网络请求，双击 `file://` 可用），支持多角色切换、双宠同台对比、4 场景背景、逐帧步进与倍速检视，并收录成年版 GPT 娘角色档案与立绘/三视图灯箱预览。
- 提供 `tools/gen_previews.py` 图集校验与预览生成工具，以及仅依赖 Python 标准库的可复现合集打包脚本 `tools/build_release.py`（输出 `gpt-dragon-girl-pets-v0.0.1.zip` 与 `SHA256SUMS.txt`）。
