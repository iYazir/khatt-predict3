---
name: khatt-predict3
description: "خَطّ (Khatt Predict-3) — Arabic-first & bilingual (Arabic/English) zero-browser image generation, editing, and RTL visual verification skill powered by Google's Gemini Image API."
---

# خَطّ — Khatt Predict-3 (Zero-Browser Arabic & Bilingual Visual Skill)

Generate, edit, and visually inspect Arabic and English artwork directly inside your workspace without opening a browser.

## 1. Khatt Predict-3 Workflow (التوقّع الثلاثي)

When the user requests any banner, poster, UI asset, icon, or calligraphy piece:

1. **Formulate 3 Arabic-inspired visual directions silently:**
   - **(1) Kufic Geometric / Minimal UI (`كوفي هندسي مُبسّط`)**: Architectural balance, crisp grid alignment, clean modern surfaces, high-contrast ink/gold accents.
   - **(2) Andalusi Editorial / Cinematic (`طابع أندلسي سينمائي`)**: Warm directional light, tactile paper/stone textures, museum-grade depth and framing.
   - **(3) Bold Calligraphic Poster (`لوحة خط عربي جريئة`)**: Expressive modern Thuluth/Diwani-inspired hierarchy, commanding RTL headline, poster-grade contrast.
2. **Select the best angle and tier** (or generate all 3 variants when the user asks to compare options):
   - `fast` / `سريع` (**البرق** → `gemini-2.5-flash-image`): Rapid wireframes, drafts, quick iterations.
   - `smart` / `متوازن` (**الميزان** → `gemini-3.1-flash-image-preview`): Balanced default for bilingual UI assets and marketing banners.
   - `pro` / `احترافي` (**العميد** → `gemini-3-pro-image-preview`): Complex Arabic calligraphy, dense layouts, 4K hero visuals, strict typography.
3. **Execute `gen.py`** (use `python` on Windows or `python3` on macOS/Linux):
   ```bash
   python3 ~/.skills/khatt-predict3/gen.py "<enhanced_prompt>" "<output_path.png>" "<fast|smart|pro>" ["<optional_ref_image>"]
   ```
   - On **Windows PowerShell**, escape inner quotes (`\"...\"`) or store the prompt in `$p = '...'` before passing `$p` so Windows does not split arguments.
   - Each user brings their own `GEMINI_API_KEY` (auto-loaded from `.env` or `~/.skills/khatt-predict3/.env`, UTF-8/BOM safe) and has an isolated daily quota (`KHATT_DAILY_LIMIT`, default `20` images/day in `~/.khatt_usage.json`; set `0` for unlimited).

## 2. Arabic & English RTL Typography Rules

- Always wrap exact visible copy in `"double quotes"`.
- Whenever Arabic script appears, inject:
  `"connected modern Arabic calligraphy, accurate RTL letterforms, natural Arabic ligatures, high contrast, crisp legible script, zero disconnected or reversed characters"`
- Keep Arabic and English lines cleanly separated in the layout description (specify `RTL right-aligned Arabic headline` and `clean geometric sans-serif English subtext`).

## 3. Zero-Browser Inline Render & Self-Correction Loop

1. Immediately after `gen.py` outputs `{"status": "ok"}`, open `<output_path.png>` with your native file/image read tool so it appears directly in the IDE or chat.
2. Inspect the rendered image carefully:
   - Verify every Arabic word is connected, unmirrored, properly ordered RTL, and spelled accurately.
   - Verify English copy, spacing, margins, and aspect ratio.
3. If any Arabic or English letter is disconnected, reversed, misspelled, or clipped, refine the prompt and regenerate automatically up to **2 times** using `pro`, then re-read to confirm.
