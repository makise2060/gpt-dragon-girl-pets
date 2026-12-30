# GPT小龙娘宠物 · Codex/ChatGPT 多形象宠物合集

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](LICENSE)

**简体中文** · [English](README.en.md)

白发、紫瞳的小龙娘，陪你工作、等待和庆祝。本仓库是一个社区制作的 **Codex v2 多角色自定义宠物合集**，同时收录 **元气 Q 版（GPT小龙娘）** 与 **降智呆萌版（降智GPT小龙娘）** 两套无损透明 WebP 图集，支持**单独安装**或**一键全部安装**并在宿主中共存切换，无需 API Key。

本项目灵感来自网络社区的 DeepSeek 鲸鱼娘形象及其衍生的 `dsh-pet` 相关插件创作，角色灵感与参考来源致谢 bilibili 社区创作者 @ZipZipPipe 与 @这个刀子真甜。

> 谁不想领养一只白毛龙娘 GPT 娘呢？（或者再多领养一只理直气壮流口水的降智版？）

---

## 收录角色一览

| 角色目录 / ID | 宿主显示名 | 风格定位 | 全部帧总览 |
|---|---|---|---|
| `chatgpt-dragon-girl` | **GPT小龙娘** | 白发紫瞳元气 Q 版：微笑呼吸、悬停招手、抱轻薄本连续敲键盘 | [查看 73 帧总览](docs/images/chatgpt-dragon-girl/contact-sheet.jpg) |
| `nerfed-gpt-dragon-girl` | **降智GPT小龙娘** | 2 头身降智呆萌版：白眼犯困、口水挂在嘴边还没擦，理直气壮摸鱼又努力敲键盘 | [查看 73 帧总览](docs/images/nerfed-gpt-dragon-girl/contact-sheet.jpg) |

---

## 效果展示

### 1. GPT小龙娘（`chatgpt-dragon-girl`）

| 待机：呼吸与眨眼 | 工作：连续敲键盘 | 悬停：微笑招手 | 完成：拍手点赞 |
| :---: | :---: | :---: | :---: |
| ![GPT小龙娘待机](docs/images/chatgpt-dragon-girl/idle.webp) | ![GPT小龙娘工作](docs/images/chatgpt-dragon-girl/running.webp) | ![GPT小龙娘悬停](docs/images/chatgpt-dragon-girl/jumping.webp) | ![GPT小龙娘完成](docs/images/chatgpt-dragon-girl/review.webp) |

<details>
<summary>展开 GPT小龙娘 全部动作与 16 个视角</summary>

![GPT小龙娘完整动画帧展示](docs/images/chatgpt-dragon-girl/contact-sheet.jpg)

</details>

### 2. 降智GPT小龙娘（`nerfed-gpt-dragon-girl`）

| 待机：豆袋沙发葛优躺 | 工作：葛优躺敲键盘 | 悬停：坐地举抱枕摇晃 | 完成：沙发理直气壮点赞 |
| :---: | :---: | :---: | :---: |
| ![降智GPT小龙娘待机](docs/images/nerfed-gpt-dragon-girl/idle.webp) | ![降智GPT小龙娘工作](docs/images/nerfed-gpt-dragon-girl/running.webp) | ![降智GPT小龙娘悬停](docs/images/nerfed-gpt-dragon-girl/jumping.webp) | ![降智GPT小龙娘完成](docs/images/nerfed-gpt-dragon-girl/review.webp) |

<details>
<summary>展开 降智GPT小龙娘 全部动作与 16 个视角</summary>

![降智GPT小龙娘完整动画帧展示](docs/images/nerfed-gpt-dragon-girl/contact-sheet.jpg)

</details>

GitHub 页面若未自动播放 WebP 动画，可以下载项目并双击根目录 `preview.html` 查看多角色离线交互演示（页面同时收录成年版 GPT 娘立绘与三视图档案）。

---

## 安装方法

适用于支持本地 v2 宠物的 Codex 桌面版。格式以 Windows 应用 `26.930.2377.0` 的本地适配记录为依据；宿主更新可能改变行为。两套角色拥有独立 ID，可同时安装在 Codex 中随时切换。

### Windows：脚本安装（支持一键全装与单独安装）

1. 从本仓库 **Releases** 下载最新合集包（如 `gpt-dragon-girl-pets-v0.0.2.zip`）并解压；也可以直接下载仓库源码 ZIP。
2. 在解压后的根目录打开 PowerShell，按需执行：

   **一键安装全部角色（默认）：**
   ```powershell
   .\install.ps1
   ```

   **仅单独安装某一角色：**
   ```powershell
   # 仅安装元气 Q 版（GPT小龙娘）
   .\install.ps1 -Pet chatgpt-dragon-girl

   # 仅安装降智版（降智GPT小龙娘）
   .\install.ps1 -Pet nerfed-gpt-dragon-girl
   ```

   **指定自定义 Codex 数据目录：**
   ```powershell
   .\install.ps1 -CodexHome 'D:\CodexData'
   .\install.ps1 -Pet nerfed-gpt-dragon-girl -CodexHome 'D:\CodexData'
   ```

3. 在应用设置的 **Pets / 宠物** 中选择 **GPT小龙娘** 或 **降智GPT小龙娘**。旧版本入口可能位于 **Appearance / 外观**；未出现时刷新列表或重启应用。[官方宠物设置说明](https://learn.chatgpt.com/docs/reference/settings#pets)

> 若 Windows 提示脚本被下载标记阻止，检查脚本内容后可执行 `Unblock-File .\install.ps1` 再运行；若组织策略禁止脚本，可使用下方手动安装方式。

脚本默认安装到 `$HOME/.codex/pets/<id>/`（设置了 `CODEX_HOME` 时使用 `$CODEX_HOME/pets/<id>/`）。安装前会校验 `pet.json` 与无损 WebP 图集尺寸，已有同名宠物会先备份到 `pet-backups/`，复制完成后逐文件比对 SHA-256，无需管理员权限。

### 手动安装（Windows / macOS / Linux）

在 Codex 数据目录（Windows 默认 `%USERPROFILE%\.codex`，macOS/Linux 默认 `~/.codex`，若设置了 `CODEX_HOME` 则以其为准）下按需复制对应角色目录到 `pets/`：

```text
<CODEX_HOME>/pets/
├── chatgpt-dragon-girl/
│   ├── pet.json
│   └── spritesheet.webp
└── nerfed-gpt-dragon-girl/
    ├── pet.json
    └── spritesheet.webp
```

手动方式适用于支持相同 v2 加载格式的宿主（非 Windows 平台未做实机应用验证）。升级前建议先备份同名目录；卸载时先在应用里切换到其他宠物，再删除对应子目录即可。

---

## 动画状态与技术规格

两套角色均严格遵守 Codex v2 图集规格：**1536 × 2288** 无损透明静态 WebP（VP8L），**8 列 × 11 行**，每格 **192 × 208**，共 **73 个有效帧**与 **15 个全透明空格**。

| 状态 | 帧数 | GPT小龙娘 | 降智GPT小龙娘（全程大白眼不闭眼） |
| --- | ---: | --- | --- |
| `idle` | 6 | 微笑、呼吸、眨眼、尾巴轻摆 | 葛优躺靠在淡紫豆袋沙发上放空、流口水、摇尾巴 |
| `running-right` / `running-left` | 各 8 | 左右独立奔跑，保留左侧 OpenAI Logo 发饰方向 | 怀抱软萌抱枕左右独立小跑，保留左侧 OpenAI Logo 发饰方向 |
| `waving` | 4 | 挥手、脸红、眨眼打招呼 | 坐地怀抱 OpenAI Logo 抱枕，单手呆萌打招呼 |
| `jumping` | 5 | 悬停站立微笑招手（双脚落地） | 坐地双手把 OpenAI Logo 抱枕举高左右摇晃 |
| `failed` | 8 | 担心、低头、鼓劲重试 | 滑下抱枕融化摊成“白毛龙娘饼”灵魂出窍，再扒抱枕重启 |
| `waiting` | 6 | 歪头、询问手势、等待回应 | 坐地趴在 OpenAI Logo 抱枕上歪头摇尾巴发呆等待 |
| `running` | 6 | 抱着轻薄本连续敲键盘 | 葛优躺豆袋沙发架轻薄本，大白眼流口水敲键盘 |
| `review` | 6 | 拍手、点赞、眨眼庆祝 | 葛优躺豆袋沙发，脸红理直气壮高竖大拇指 |
| `look` | 16 | 16 个鼠标跟随视角（每隔 22.5° 一格） | 坐地怀抱 OpenAI Logo 抱枕，16 个大白眼鼠标跟随视角 |

- `jumping` 为宿主要求的悬停槽位名，两套角色画面均为双脚落地的站立招手。
- 在实测版本（`26.930.2377.0`）中，宿主将命令执行与模型思考共同映射到 `running`，固定读取第 7 行前 **6 帧**（前 5 帧各 120 ms，末帧 220 ms，总计 820 ms）。
- 原生单格尺寸为 `192 × 208`，在宿主中放大后可能略显柔和，可在 Codex 的 **Mini 与虚拟宠物** 设置中按需调节显示尺寸。

### 离线预览与成年版角色档案

- 双击根目录 [preview.html](preview.html)，可在 **GPT小龙娘** 与 **降智GPT小龙娘** 间即时切换，体验 9 种状态、悬停、拖拽左右奔跑、16 方向鼠标跟随、浅色背景、慢速检视与 1.5× 放大；页面下方同时收录了成年版白发龙娘设定档案与高清立绘/三视图（详见 [character/adult-dragon-girl.md](character/adult-dragon-girl.md)）。
- 仓库结构与隐私检查详见 [docs/SECURITY-AUDIT.md](docs/SECURITY-AUDIT.md)；版本变更详见 [CHANGELOG.md](CHANGELOG.md)。

### 本地打包与预览生成（开发者）

```bash
# 校验全部角色图集并重新生成 docs/images/<id>/ 展示动图与总览表（需 Pillow + NumPy）
python -I tools/gen_previews.py

# 构建可复现合集 Release ZIP 与 SHA256SUMS.txt（仅需 Python 标准库）
python -I tools/build_release.py --version 0.0.2
```

---

## 许可证与素材说明

采用 [MIT + No Capture License (MITNC-1.1)](LICENSE)（SPDX: `LicenseRef-MITNC-1.1`，源码可用协议，非 OSI 开源协议），覆盖本仓库代码、文档及项目提供的宠物图集与展示素材。对所有非排除方（包括个人用户、研究者、独立开发者与普通团队），本协议授予与 MIT 同等的自由使用、复制、修改、分发与商用权限，同时依法保留文本与数据挖掘权利（TDM）以防止不对称限制研究或 VIP 封闭门控的 AI 机构无偿抓取。角色宠物图集基于社区公开角色设定使用 AI 图像生成与后期规范化制作；原始参考草图、生成中间稿与提示词均隔离在未入库的本地 `source/` 目录，不包含在公开仓库与 Release ZIP 中。本项目与 OpenAI 无隶属关系，相关产品名称与商标属于各自权利人。
