# ✒️ خَطّ — Khatt Predict-3

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3 Stdlib](https://img.shields.io/badge/Python-3.x%20Stdlib%20Only-blue.svg)](gen.py)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)](#installation)
[![Platforms](https://img.shields.io/badge/Works%20With-Antigravity%20%7C%20Claude%20%7C%20Codex%20%7C%20ChatGPT-black.svg)](#installation)

**خَطّ (Khatt Predict-3)** هو Skill مفتوح المصدر بطابع عربي أصيل لتوليد الصور والتحقّق من سلامة الخط العربي والإنجليزي مباشرةً داخل مشروعك **دون فتح المتصفح**.  
**An Arabic-themed, zero-browser, bilingual (Arabic & English) image generation and RTL visual-verification skill** powered by Google's Gemini Image API in **45 lines** of standard-library Python—with **isolated per-user keys and daily limits** (`KHATT_DAILY_LIMIT`, default `20`/day).

---

## ✨ لماذا خَطّ؟ | Why Khatt Predict-3?

- **طابع عربي أصيل (Arabic-First Craft):** 3 مدارس تصميمية مستوحاة من الخط والفن العربي (**كوفي هندسي مُبسّط**، **طابع أندلسي سينمائي**، **لوحة خط جريئة**).
- **بدون متصفح (Zero Browser):** يحفظ الصورة بصيغة PNG داخل مشروعك ويعرضها مباشرةً عبر أداة القراءة البصرية للوكيل.
- **حماية الخط العربي (RTL Self-Healing Loop):** يفرض اتصال الحروف واتجاه RTL، وإذا ظهر أي حرف مقطوع أو معكوس يعيد الوكيل التوليد تلقائياً عبر مستوى `pro` (**العميد**).
- **حدود استخدام مستقلة لكل مستخدم (Per-User Quota & Key):** كل مستخدم يستخدم مفتاحه المجاني من Google AI Studio (مع دعم التحميل التلقائي من `.env`) وحدّ يومي مستقل (`KHATT_DAILY_LIMIT`، الافتراضي `20` صورة يومياً لكل مستخدم).
- **تعديل الصور (Image-to-Image):** يدعم تمرير صورة مرجعية كمعامل رابع للتعديل أو نقل الأسلوب البصري.
- **نصف الكود، صفر مكتبات خارجية:** 45 سطراً فقط بلغة بايثون القياسية (`urllib` + `json` + `base64`).

---

## 🎯 مستويات التوقع الثلاثي | Predict-3 Tiers

| Tier | الاسم العربي | Google Gemini API Model | Best For |
| :--- | :--- | :--- | :--- |
| `fast` / `سريع` | **البرق** | `gemini-2.5-flash-image` | مسودات سريعة وتجارب أولية |
| `smart` / `متوازن` | **الميزان** | `gemini-3.1-flash-image-preview` | الافتراضي لواجهات UI والبنرات ثنائية اللغة |
| `pro` / `احترافي` | **العميد** | `gemini-3-pro-image-preview` | الخط العربي المعقّد، لوحات 4K، النصوص الدقيقة |

---

## 🚀 التثبيت | Installation (Antigravity, Claude Code & Codex CLI)

### Linux / macOS / Git Bash
```bash
git clone https://github.com/<username>/khatt-predict3.git
cd khatt-predict3
./install.sh
```

### `skills` CLI
```bash
npx skills add <username>/khatt-predict3 -g
```

### Windows (PowerShell)
```powershell
$d="$HOME\.skills\khatt-predict3"; mkdir $d -Force; copy SKILL.md,gen.py $d
"$HOME\.gemini\config\skills","$HOME\.claude\skills","$HOME\.agents\skills" | % { mkdir $_ -Force; copy $d "$_\khatt-predict3" -Recurse -Force }
```

---

## 🔑 مفتاح Google AI Studio المجاني | Free API Key Setup

1. احصل على مفتاح مجاني من **[Google AI Studio](https://aistudio.google.com/)** ← **Get API key**.
2. عرّف المتغير في الطرفية:

**PowerShell (Windows):**
```powershell
$env:GEMINI_API_KEY="AIzaSy_YOUR_FREE_KEY"
```

**Bash (macOS / Linux):**
```bash
export GEMINI_API_KEY="AIzaSy_YOUR_FREE_KEY"
```

---

## 💬 الاستخدام | Usage

اطلب من الوكيل مباشرةً بالعربية أو الإنجليزية:
> *"صمّم بنر عرضي 16:9 لشركة تقنية مالية بطابع داكن وعنوان «مستقبل المدفوعات» واحفظه في `public/hero.png`."*

أو شغّل المحرّك يدوياً:
```bash
python3 ~/.skills/khatt-predict3/gen.py "Minimal Kufic geometric fintech banner with connected Arabic calligraphy \"مستقبل المدفوعات\"" public/hero.png smart
```

---

## 🤖 ChatGPT Custom GPT Action (بدون ملفات محلية)

لتشغيل **خَطّ (Khatt Predict-3)** مباشرةً داخل **ChatGPT**:
1. افتح **Explore GPTs → Create → Configure → Create new action**.
2. اضبط المصادقة **Authentication** على **API Key** ← Query parameter باسم `key` وضع مفتاح `GEMINI_API_KEY`.
3. الصق مخطط OpenAPI 3.1 التالي:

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
