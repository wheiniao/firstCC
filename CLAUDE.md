# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Two independent projects in one repo:

1. **Pomodoro Timer** (`pomodoro/`) — Tauri v2 desktop app (番茄钟). Rust backend, Vanilla JS/HTML/CSS frontend. Implements Pomodoro technique: 25min work / 5min short break / 15min long break with system notifications.
2. **AI Workflows & Scripts** (`workflows/`, `create_ppt.py`) — ComfyUI face-blending workflows (latent space blend of two faces), a Python submit script, and a `python-pptx` slide deck generator.

## Build & Run Commands

### Pomodoro App
```bash
cd pomodoro
npm install          # Install Tauri CLI
npm run tauri dev    # Dev mode with hot reload
npm run tauri build  # Production build -> src-tauri/target/release/
```

### AI Workflows
```bash
# Submit ComfyUI face blend job (edit API JSON first for file names)
python workflows/submit_two_face_blend.py

# Generate AI赛道变现指南 PPTX
python create_ppt.py
```

## Key Architecture

### Pomodoro Timer
- **Entry**: `pomodoro/src-tauri/src/main.rs` → `lib.rs` (Tauri builder with notification + opener plugins)
- **Frontend**: Single-page app in `pomodoro/src/`. `main.js` manages all state (`{mode, timeLeft, isRunning, pomodoroCount}`) and DOM updates. `styles.css` uses CSS custom properties for theming (red for work, green for break, blue for long break).
- **Cycle logic**: 4 work sessions → long break, otherwise work → short break → work. Auto-notifies on phase transitions via `tauri-plugin-notification`.
- **Window**: Fixed 400×500px, no resize.

### AI Workflows
- `two_face_blend_ui.json` / `two_face_blend_api.json` — ComfyUI workflows for latent-space face blending (resize → VAE encode → LatentBlend → KSampler → VAE decode).
- `submit_two_face_blend.py` — POSTs the API JSON to `http://127.0.0.1:8188/prompt`.
- `create_ppt.py` — Generates a 28-slide deck using `python-pptx` with helper functions (`add_title_slide`, `add_content_slide`, `add_two_column_slide`).

## Notes
- No test suite configured.
- No linter/formatter config.
- `SPEC.md` (in Chinese) has detailed acceptance criteria for the Pomodoro app.
- Tauri v2 uses `"@tauri-apps/cli": "^2"` (npm) and `tauri = "2"` (Cargo).
- Release build suppresses the Windows console via `#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]`.
