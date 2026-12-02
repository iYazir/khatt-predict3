<div align="center">

# خَطّ — Khatt Predict-3

**Arabic-first, zero-browser image generation and RTL visual verification for coding agents.**  
Powered by Google's Gemini Image API in **47 lines** of standard-library Python.

[![Release: v1.0.1](https://img.shields.io/badge/Release-v1.0.1-0969da.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-black.svg)](LICENSE)
[![Python 3 Stdlib](https://img.shields.io/badge/Python-3.x%20Stdlib%20Only-1f6feb.svg)](gen.py)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-2da44e.svg)](#installation)
[![Agents](https://img.shields.io/badge/Works%20In-Antigravity%20%7C%20Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20ChatGPT-111111.svg)](#installation)

[English Guide](#predict-3-architecture) | [الدليل العربي](#النسخة-العربية) | [Prompt Examples](#prompt-examples) | [Changelog](CHANGELOG.md) | [ChatGPT Action](#chatgpt-custom-gpt-action)

</div>

---

## Why Khatt Predict-3?

- **Zero Browser Required:** Generates PNGs straight into your project and opens them inline via your agent's native image reader.
- **Arabic-First Craft:** Routes prompts through 3 visual schools — *Kufic Geometric Minimal*, *Andalusi Editorial*, and *Bold Calligraphic Poster* — while enforcing connected RTL Arabic letterforms.
- **Self-Healing Typography Loop:** Inspects every generated image automatically; if Arabic letters are disconnected or reversed, refines the prompt and retries on `pro`.
- **Surgical Arabic Text-Fix & Editing:** Pass any `.png`, `.jpg`, or `.webp` reference image as the 4th argument to fix missing words or typos in Arabic headlines while keeping the original layout, highlights, and illustrations intact.
- **Zero-Quoting Stdin / `@file` Input:** Pass `-` (reads UTF-8 `stdin`) or `@prompt.txt` so Windows PowerShell never splits Arabic quotes or emojis.
- **Per-User Keys & Daily Quota:** Each user connects their own Google AI Studio key (`.env` with UTF-8 / UTF-8 BOM auto-loading) and gets an isolated daily counter (`KHATT_DAILY_LIMIT`, default `20` images per day in `~/.khatt_usage.json`), with clear `HTTP 402` / `limit: 0` fallback diagnostics.

---

## Predict-3 Architecture

| Tier | Arabic Persona | Google Gemini API Model | Best For |
| :--- | :--- | :--- | :--- |
| `fast` / `سريع` | **البرق** (*Al-Barq*) | `gemini-2.5-flash-image` | Rapid drafts, wireframes, quick iterations |
| `smart` / `متوازن` | **الميزان** (*Al-Mizan*) | `gemini-3.1-flash-image-preview` | Balanced default for UI assets & bilingual banners |
| `pro` / `احترافي` | **العميد** (*Al-Ameed*) | `gemini-3-pro-image-preview` | Complex Arabic calligraphy, high-res hero art, strict typography |

---

## Installation

Installs once into `~/.skills/khatt-predict3` and links across **Google Antigravity**, **Claude Code**, **OpenAI Codex CLI**, and **Cursor** simultaneously:

### macOS / Linux / Git Bash
```bash
git clone https://github.com/iYazir/khatt-predict3.git
cd khatt-predict3
./install.sh
```

### Windows (PowerShell)
```powershell
git clone https://github.com/iYazir/khatt-predict3.git
cd khatt-predict3
.\install.ps1
```

### `skills` CLI
```bash
npx skills add iYazir/khatt-predict3 -g
```

---

## API Key & Personal Daily Limit

1. Create a free or Tier 1 API key at **[Google AI Studio](https://aistudio.google.com/api-keys)**.
2. Save it once in `~/.skills/khatt-predict3/.env` (or export `GEMINI_API_KEY` in your shell):

```powershell
# PowerShell (Windows)
"GEMINI_API_KEY=YOUR_API_KEY" | Set-Content "$HOME\.skills\khatt-predict3\.env"
$env:KHATT_DAILY_LIMIT = "20"   # Optional per-user daily cap (0 = unlimited)
```

```bash
# Bash (macOS / Linux)
printf 'GEMINI_API_KEY=YOUR_API_KEY\nKHATT_DAILY_LIMIT=20\n' > ~/.skills/khatt-predict3/.env
```

---

## Prompt Examples

Ask your agent naturally in Arabic or English—no browser needed:

| Category | Example Prompt | Tier |
| :--- | :--- | :--- |
| **Arabic Fintech Banner** | *Design a 16:9 dark-ink fintech hero banner with the Arabic headline "مستقبل المدفوعات" and save it to `public/hero.png`.* | `smart` |
| **Calligraphic Poster** | *Create an editorial poster with connected gold Arabic calligraphy "بالعلم نرتقي" on a deep charcoal textured surface.* | `pro` |
| **Bilingual SaaS Card** | *Generate a 16:9 SaaS launch visual featuring the Arabic title "خَطّ — ذكاء بصري" and English subtitle "Zero-Browser Studio".* | `smart` |
| **Minimal App Icon** | *Create a crisp geometric Arabic calligraphy icon for "Khatt" on a pure `#FFFFFF` surface.* | `fast` |
| **Image-to-Image Edit** | *Edit `public/hero.png` to add warm studio rim lighting while keeping the Arabic text sharp and legible.* | `smart` |

Manual CLI invocation (or pass `-` via `stdin` / `@prompt.txt` for complex Arabic + emoji prompts on Windows):
```bash
python3 ~/.skills/khatt-predict3/gen.py "Minimal Kufic geometric fintech banner with connected modern Arabic calligraphy \"مستقبل المدفوعات\", accurate RTL letterforms" public/hero.png smart
```

```powershell
# PowerShell zero-quoting surgical text-fix example
@'
Keep the original layout, gold word highlights, illustrations, and footer intact.
Fix Line 2 to: "بتسويها زمان لما تقدم لي وظيفة،"
'@ | python "$HOME\.skills\khatt-predict3\gen.py" - fixed.png pro original.webp
```

---

## ChatGPT Custom GPT Action

Run **Khatt Predict-3** inside **ChatGPT (Web/Desktop)** without local files:
1. Go to **Explore GPTs → Create → Configure → Create new action**.
2. Set **Authentication** to **API Key** → **Custom** header `X-goog-api-key` (or Query parameter `key`) with your Google AI Studio key.
3. Paste this OpenAPI 3.1 schema:

```yaml
openapi: 3.1.0
info:
  title: Khatt Predict-3 (Google Gemini Image API)
  version: 1.0.0
servers:
  - url: https://generativelanguage.googleapis.com/v1beta
paths:
  /models/gemini-3.1-flash-image-preview:generateContent:
    post:
      operationId: generateKhattImage
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                contents:
                  type: array
                  items:
                    type: object
                    properties:
                      parts:
                        type: array
                        items:
                          type: object
                          properties:
                            text: { type: string }
                generationConfig:
                  type: object
                  default:
                    responseModalities: ["TEXT", "IMAGE"]
      responses:
        "200":
          description: Generated image inlineData
```

---

<div dir="rtl">

## النسخة العربية

**خَطّ (Khatt Predict-3)** هو Skill مفتوح المصدر بطابع عربي أصيل لتوليد الصور والتحقّق من سلامة الخط العربي والإنجليزي مباشرةً داخل مشروعك **دون فتح المتصفح**.

### المميزات الرئيسية
- **طابع عربي أصيل:** 3 مدارس بصرية مستوحاة من الخط العربي (الكوفي الهندسي المُبسّط، الطابع الأندلسي السينمائي، واللوحة الخطّية الجريئة).
- **بدون متصفح:** يحفظ الصورة بصيغة PNG داخل مشروعك ويعرضها مباشرةً عبر أداة القراءة البصرية للوكيل.
- **تصحيح تلقائي للخط العربي (RTL):** يفرض اتصال الحروف وسلامة الاتجاه من اليمين إلى اليسار، وإذا ظهر أي حرف مقطوع أو معكوس يعيد التوليد تلقائياً عبر مستوى `pro` (**العميد**).
- **حدود استخدام مستقلة لكل مستخدم:** كل مستخدم يعتمد على مفتاحه الخاص من Google AI Studio مع حد يومي شخصي (`KHATT_DAILY_LIMIT`، الافتراضي `20` صورة يومياً).
- **اعتماد صفري:** ملف بايثون واحد من 47 سطراً باستخدام المكتبة القياسية فقط.

### التثبيت والتشغيل السريع
1. ثبّت المهارة في **Antigravity** و **Claude Code** و **Codex CLI** و **Cursor** بأمر واحد (`./install.sh` أو `.\install.ps1` على ويندوز).
2. احصل على مفتاح API من [Google AI Studio](https://aistudio.google.com/api-keys) واحفظه في `~/.skills/khatt-predict3/.env`.
3. اطلب من الوكيل مباشرةً:
   > *صمّم بنر عرضي 16:9 لشركة تقنية مالية بطابع داكن وعنوان «مستقبل المدفوعات» واحفظه في `public/hero.png`.*

</div>
