import base64, datetime, json, mimetypes, os, sys, urllib.error, urllib.request

MODELS = {"fast": "gemini-2.5-flash-image", "سريع": "gemini-2.5-flash-image", "smart": "gemini-3.1-flash-image-preview", "متوازن": "gemini-3.1-flash-image-preview", "pro": "gemini-3-pro-image-preview", "احترافي": "gemini-3-pro-image-preview"}
USAGE = os.path.expanduser("~/.khatt_usage.json")

def load_env():
    for p in (".env", os.path.expanduser("~/.skills/khatt-predict3/.env")):
        if os.path.isfile(p):
            for ln in open(p, encoding="utf-8-sig"):
                if "=" in ln and not ln.lstrip().startswith("#"):
                    k, v = ln.strip().split("=", 1)
                    os.environ.setdefault(k.strip(), v.strip().strip("\"'"))

def generate(prompt, out="khatt_output.png", tier="smart", ref=None):
    load_env()
    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not key:
        sys.exit("Missing GEMINI_API_KEY. Get a key at https://aistudio.google.com/api-keys")
    prompt = sys.stdin.read().strip() if prompt == "-" else (open(prompt[1:], encoding="utf-8-sig").read().strip() if prompt.startswith("@") else prompt)
    limit, today = int(os.environ.get("KHATT_DAILY_LIMIT", "20")), datetime.date.today().isoformat()
    used = json.load(open(USAGE, encoding="utf-8")) if os.path.isfile(USAGE) else {}
    count = used.get("count", 0) if used.get("date") == today else 0
    if limit > 0 and count >= limit:
        sys.exit(f"Daily personal limit reached ({count}/{limit}). Set KHATT_DAILY_LIMIT to adjust.")
    model = MODELS.get(tier, tier if tier.startswith("gemini-") else MODELS["smart"])
    parts = [{"text": prompt}]
    if ref:
        parts.append({"inlineData": {"mimeType": mimetypes.guess_type(ref)[0] or "image/png", "data": base64.b64encode(open(ref, "rb").read()).decode()}})
    body = json.dumps({"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["TEXT", "IMAGE"]}}).encode("utf-8")
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=body, headers={"Content-Type": "application/json", "X-goog-api-key": key})
    try:
        data = json.loads(urllib.request.urlopen(req, timeout=90).read())
    except urllib.error.HTTPError as e:
        msg = e.read().decode(errors="ignore")
        sys.exit(f"Billing required (HTTP 402) for {model} — top up credits at https://ai.studio/projects or fall back to built-in generator" if e.code == 402 else (f"Quota limit:0 for {model} on Free Tier — enable Tier 1 billing at https://aistudio.google.com/api-keys" if "limit: 0" in msg else f"API error {e.code}: {msg[:300]}"))
    for part in data.get("candidates", [{}])[0].get("content", {}).get("parts", []):
        inline = part.get("inlineData") or part.get("inline_data")
        if inline and "data" in inline:
            os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
            open(out, "wb").write(base64.b64decode(inline["data"]))
            json.dump({"date": today, "count": count + 1}, open(USAGE, "w", encoding="utf-8"))
            print(json.dumps({"status": "ok", "file": out, "model": model, "quota": f"{count + 1}/{limit or 'inf'}"}, ensure_ascii=False))
            return
    sys.exit(f"No image returned by {model}: {json.dumps(data, ensure_ascii=False)[:300]}")

if __name__ == "__main__":
    generate(*sys.argv[1:5]) if len(sys.argv) >= 2 else sys.exit("Usage: gen.py <prompt|-|@file> [out.png] [fast|smart|pro] [ref_image]")
