import base64, json, mimetypes, os, sys, urllib.error, urllib.request

MODELS = {
    "fast": "gemini-2.5-flash-image", "سريع": "gemini-2.5-flash-image",
    "smart": "gemini-3.1-flash-image-preview", "متوازن": "gemini-3.1-flash-image-preview",
    "pro": "gemini-3-pro-image-preview", "احترافي": "gemini-3-pro-image-preview",
}

def generate(prompt, out="khatt_output.png", tier="smart", ref=None):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("Missing GEMINI_API_KEY. Get a free key at https://aistudio.google.com")
    model = MODELS.get(tier, tier if tier.startswith("gemini-") else MODELS["smart"])
    parts = [{"text": prompt}]
    if ref:
        mime = mimetypes.guess_type(ref)[0] or "image/png"
        with open(ref, "rb") as f:
            parts.append({"inlineData": {"mimeType": mime, "data": base64.b64encode(f.read()).decode()}})
    body = json.dumps({"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["TEXT", "IMAGE"]}}).encode("utf-8")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=90) as res:
            data = json.loads(res.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"API error {e.code}: {e.read().decode(errors='ignore')}")
    for part in data.get("candidates", [{}])[0].get("content", {}).get("parts", []):
        inline = part.get("inlineData") or part.get("inline_data")
        if inline and "data" in inline:
            os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
            with open(out, "wb") as f:
                f.write(base64.b64decode(inline["data"]))
            print(json.dumps({"status": "ok", "file": out, "model": model}, ensure_ascii=False))
            return
    sys.exit(f"No image returned by {model}: {json.dumps(data, ensure_ascii=False)[:300]}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: gen.py <prompt> [out.png] [fast|smart|pro] [ref_image]")
    generate(*sys.argv[1:5])
