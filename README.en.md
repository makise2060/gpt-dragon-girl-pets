# GPT Dragon Girl Pets · Multi-Character Codex/ChatGPT Pet Pack

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](LICENSE)

[简体中文](README.md) · **English**

White-haired, violet-eyed dragon girls here to work, wait, and celebrate with you. This community-made **Codex v2 multi-pet collection** includes both the classic **Chibi GPT Dragon Girl (`chatgpt-dragon-girl`)** and the derpy **Nerfed GPT Dragon Girl (`nerfed-gpt-dragon-girl`)**, using lossless transparent WebP sprite sheets with no API key required. Supports **single-pet installation** or **one-click install-all**, allowing both pets to coexist in Codex.

Inspired by the community's DeepSeek whale girl and the related `dsh-pet` plugin, with character design credit to Bilibili creators @ZipZipPipe and @这个刀子真甜.

---

## Included Pets

| Directory / ID | Display Name | Style | Contact Sheet |
|---|---|---|---|
| `chatgpt-dragon-girl` | **GPT小龙娘** | Cheerful chibi dragon girl smiling, waving, and typing on a slim laptop | [All 73 frames](docs/images/chatgpt-dragon-girl/contact-sheet.jpg) |
| `nerfed-gpt-dragon-girl` | **降智GPT小龙娘** | Plump 2-head-tall "nerfed" chibi with blank sleepy eyes, drool, and shameless cozy energy | [All 73 frames](docs/images/nerfed-gpt-dragon-girl/contact-sheet.jpg) |

---

## Preview

### 1. GPT Dragon Girl (`chatgpt-dragon-girl`)

| Idle: breathing & blinking | Working: typing | Hover: smiling & waving | Done: clapping & thumbs-up |
| :---: | :---: | :---: | :---: |
| ![GPT Dragon Girl idle](docs/images/chatgpt-dragon-girl/idle.webp) | ![GPT Dragon Girl running](docs/images/chatgpt-dragon-girl/running.webp) | ![GPT Dragon Girl hover](docs/images/chatgpt-dragon-girl/jumping.webp) | ![GPT Dragon Girl review](docs/images/chatgpt-dragon-girl/review.webp) |

<details>
<summary>See all animations and 16 viewing directions for GPT Dragon Girl</summary>

![Contact sheet for GPT Dragon Girl](docs/images/chatgpt-dragon-girl/contact-sheet.jpg)

</details>

### 2. Nerfed GPT Dragon Girl (`nerfed-gpt-dragon-girl`)

| Idle: beanbag slouch | Working: slouch typing | Hover: pillow shake | Done: sofa thumbs-up |
| :---: | :---: | :---: | :---: |
| ![Nerfed GPT Dragon Girl idle](docs/images/nerfed-gpt-dragon-girl/idle.webp) | ![Nerfed GPT Dragon Girl running](docs/images/nerfed-gpt-dragon-girl/running.webp) | ![Nerfed GPT Dragon Girl hover](docs/images/nerfed-gpt-dragon-girl/jumping.webp) | ![Nerfed GPT Dragon Girl review](docs/images/nerfed-gpt-dragon-girl/review.webp) |

<details>
<summary>See all animations and 16 viewing directions for Nerfed GPT Dragon Girl</summary>

![Contact sheet for Nerfed GPT Dragon Girl](docs/images/nerfed-gpt-dragon-girl/contact-sheet.jpg)

</details>

If animated WebP files do not play automatically on GitHub, download the project and open `preview.html` locally to test both pets interactively (alongside the adult dragon girl profile and 3-view sheet).

---

## Installation

For desktop versions of Codex that support local v2 pets. Checked against Windows app version `26.930.2377.0`; later app updates may change host behavior. Each pet has its own unique ID so both can be installed side by side.

### Windows: PowerShell Installer (Single or Install-All)

1. Download the latest bundle (e.g., `gpt-dragon-girl-pets-v0.0.2.zip`) from **Releases** and extract it (or extract the repository source ZIP).
2. Open PowerShell in the extracted root folder and run:

   **Install all pets at once (default):**
   ```powershell
   .\install.ps1
   ```

   **Install a single pet:**
   ```powershell
   .\install.ps1 -Pet chatgpt-dragon-girl
   .\install.ps1 -Pet nerfed-gpt-dragon-girl
   ```

   **Use a custom Codex data directory:**
   ```powershell
   .\install.ps1 -CodexHome 'D:\CodexData'
   .\install.ps1 -Pet nerfed-gpt-dragon-girl -CodexHome 'D:\CodexData'
   ```

3. Open **Pets** in Codex settings and select **GPT小龙娘** or **降智GPT小龙娘** (older versions may list this under **Appearance**; refresh or restart if missing). See the [official pet settings guide](https://learn.chatgpt.com/docs/reference/settings#pets).

If Windows blocks downloaded scripts, inspect `install.ps1`, run `Unblock-File .\install.ps1`, and try again. Otherwise follow the manual installation steps below.

The installer writes to `$HOME/.codex/pets/<id>/` (or `$CODEX_HOME/pets/<id>/` when `CODEX_HOME` is set), validates each `pet.json` and lossless `1536 × 2288` WebP atlas before writing, backs up existing directories to `pet-backups/`, and verifies SHA-256 hashes after copying. Administrator privileges are not required.

### Manual Installation (Windows / macOS / Linux)

Copy one or both pet directories into `<CODEX_HOME>/pets/` (default `%USERPROFILE%\.codex` on Windows, `~/.codex` on macOS/Linux):

```text
<CODEX_HOME>/pets/
├── chatgpt-dragon-girl/
│   ├── pet.json
│   └── spritesheet.webp
└── nerfed-gpt-dragon-girl/
    ├── pet.json
    └── spritesheet.webp
```

Platforms other than Windows were not tested directly in the Codex desktop app. Back up existing folders before upgrading; to uninstall, switch to another pet first and delete the corresponding directory.

---

## Animations & v2 Sprite Sheet Spec

Both pets use strict Codex v2 sprite sheets: **1536 × 2288** static lossless transparent WebP (`VP8L`), **8 columns × 11 rows** of **192 × 208** cells, containing **73 active frames** and **15 fully transparent empty cells**.

| State | Frames | Description |
| --- | ---: | --- |
| `idle` | 6 | Breathing, blinking/squinting, gentle tail sway |
| `running-right` / `running-left` | 8 each | Separately drawn left/right run cycles preserving hair-ornament asymmetry |
| `waving` | 4 | Friendly waving greeting |
| `jumping` | 5 | Standing hover wave (both feet on the ground; host hover slot name) |
| `failed` | 8 | Worried / brain-crashed slump followed by a retry rally |
| `waiting` | 6 | Head-tilted questioning gesture waiting for user input |
| `running` | 6 | Continuous laptop typing (mapped to both command execution & thinking, 820 ms loop) |
| `review` | 6 | Clapping and thumbs-up completion celebration |
| `look` | 16 | 16 pointer-tracking head angles spaced 22.5° apart |

### Offline Preview & Adult Character Profile

- Open [preview.html](preview.html) locally to switch between both pets, test all 9 states, hover, drag-to-run, 16-direction pointer tracking, light background, slow motion, and 1.5× zoom. It also features the adult GPT Dragon Girl lore and 3-view artwork ([character/adult-dragon-girl.md](character/adult-dragon-girl.md)).
- See [docs/SECURITY-AUDIT.md](docs/SECURITY-AUDIT.md) for privacy/security review details and [CHANGELOG.md](CHANGELOG.md) for release notes.

### Developer Tooling

```bash
# Validate all sprite sheets and regenerate docs/images/<id>/ previews (requires Pillow + NumPy)
python -I tools/gen_previews.py

# Build a reproducible combined release ZIP and SHA256SUMS.txt (Python stdlib only)
python -I tools/build_release.py --version 0.0.2
```

---

## License and Artwork

Licensed under the [MIT + No Capture License (MITNC-1.1)](LICENSE) (SPDX: `LicenseRef-MITNC-1.1`, a source-available license, not OSI Open Source), covering code, documentation, sprite sheets, and preview assets included in this repository. Non-Excluded individuals, researchers, and teams receive MIT-style permissions to use, copy, modify, distribute, and commercialize the Work, while TDM and capture rights are reserved against Excluded Parties under Section 2. Intermediate reference drawings, raw strips, and generation prompts are kept outside the repository in ignored `source/` directories and excluded from releases. This project is unaffiliated with OpenAI; product names and trademarks belong to their respective owners.
