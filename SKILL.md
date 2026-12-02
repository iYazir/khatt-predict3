---
name: khatt-predict3
description: "خَطّ (Khatt Predict-3 v1.0.1) — Arabic-first & bilingual (Arabic/English) zero-browser image generation, surgical RTL text-fix editing, UI banners, posters, icons, and visual verification skill powered by Google's Gemini Image API."
---

# خَطّ — Khatt Predict-3 (v1.0.1 · Zero-Browser Arabic & Bilingual Visual Skill)

Generate, surgically edit, and visually inspect Arabic and English artwork directly inside your workspace without opening a browser.

## 1. Khatt Predict-3 Workflow (التوقّع الثلاثي)

When the user requests any image, banner, hero visual, poster, logo, icon, illustration, UI asset, or image edit:

1. **Formulate 3 Arabic-inspired visual directions silently:**
   - **(1) Kufic Geometric / Minimal UI (`كوفي هندسي مُبسّط`)**: Architectural balance, crisp grid alignment, clean modern surfaces, high-contrast ink/gold accents.
   - **(2) Andalusi Editorial / Cinematic (`طابع أندلسي سينمائي`)**: Warm directional light, tactile paper/stone textures, museum-grade depth and framing.
   - **(3) Bold Calligraphic Poster (`لوحة خط عربي جريئة`)**: Expressive modern Thuluth/Diwani-inspired hierarchy, commanding RTL headline, poster-grade contrast.
2. **Select the best angle and tier** (or generate all 3 variants when the user asks to compare options):
   - `fast` / `سريع` (**البرق** → `gemini-2.5-flash-image`): Rapid wireframes, drafts, quick iterations.
   - `smart` / `متوازن` (**الميزان** → `gemini-3.1-flash-image-preview`): Balanced default for bilingual UI assets and marketing banners.
   - `pro` / `احترافي` (**العميد** → `gemini-3-pro-image-preview`): Complex Arabic calligraphy, surgical text edits, dense layouts, high-resolution hero visuals.
3. **Execute `gen.py`** (use `python` on Windows or `python3` on macOS/Linux):
   ```bash
   python3 ~/.skills/khatt-predict3/gen.py "<enhanced_prompt>" "<output_path.png>" "<fast|smart|pro>" ["<optional_ref_image>"]
   ```
   - **Arabic / Emoji / Multi-line Prompts (Zero Quoting Bugs):** Pass `-` to read the prompt via UTF-8 `stdin` or `@prompt.txt` to read from a file—avoiding Windows PowerShell quote-splitting on Arabic headlines, double quotes, or emojis:
     ```powershell
     @'
     Fix Line 2 to "بتسويها زمان لما تقدم لي وظيفة،" while keeping layout and colors identical.
     '@ | python "$HOME\.skills\khatt-predict3\gen.py" - fixed.png pro original.webp
     ```
   - Each user brings their own `GEMINI_API_KEY` (auto-loaded from `.env` or `~/.skills/khatt-predict3/.env`, UTF-8/BOM safe) and has an isolated daily quota (`KHATT_DAILY_LIMIT`, default `20` images/day in `~/.khatt_usage.json`; set `0` for unlimited).

## 2. Surgical Arabic Text-Fix Mode (تعديل النصوص العربية بدقة)

When fixing typos or missing words inside an existing image (`.png`, `.jpg`, `.webp`) passed as `<optional_ref_image>`:
- State explicitly: `"Keep the original layout, typography style, background, color highlights, illustrations, and footer completely intact; only update Line <N> to: \"<exact_arabic_line>\""`.
- List all headline lines in exact top-to-bottom order and name which words carry accent highlights (e.g., gold highlight on specific words) plus collision guards (e.g., `"do not overlap right-side illustrations"`).

## 3. Arabic & English RTL Typography Rules

- Always wrap exact visible copy in `"double quotes"` (prefer `stdin` `-` or `@file` on Windows).
- Whenever Arabic script appears, inject:
  `"connected modern Arabic calligraphy, accurate RTL letterforms, natural Arabic ligatures, high contrast, crisp legible script, zero disconnected or reversed characters"`
- Keep Arabic and English lines cleanly separated (`RTL right-aligned Arabic headline` and `clean geometric sans-serif English subtext`).

## 4. Zero-Browser Inline Render, Fallback & Self-Correction Loop

1. **Billing / Quota Fallback (`HTTP 402` or `limit: 0`):** If `gen.py` reports `Billing required (HTTP 402)` or `Quota limit:0`, inform the user clearly (top up at `https://ai.studio/projects` or switch project key) and offer to complete the edit using the host agent's built-in image generator if a free run is requested.
2. **Inline Visual Check:** Immediately after `gen.py` outputs `{"status": "ok"}`, open `<output_path.png>` with your native file/image read tool so it appears directly in the IDE or chat.
3. **Self-Correction:** Verify every Arabic word is connected, unmirrored, properly ordered RTL, accurately highlighted, and free of overlap with illustrations. If any flaw appears, refine the prompt and regenerate up to **2 times** using `pro`, then re-read to confirm.
