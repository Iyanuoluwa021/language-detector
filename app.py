from flask import Flask, render_template, request, jsonify

from langdetect import detect_langs

app = Flask(__name__)

# Language codes → names + emoji flags
LANGUAGE_MAP = {
    "en": {"name": "English", "flag": "🇬🇧"},
    "fr": {"name": "French", "flag": "🇫🇷"},
    "es": {"name": "Spanish", "flag": "🇪🇸"},
    "de": {"name": "German", "flag": "🇩🇪"},
    "it": {"name": "Italian", "flag": "🇮🇹"},
    "pt": {"name": "Portuguese", "flag": "🇵🇹"},
    "ru": {"name": "Russian", "flag": "🇷🇺"},
    "zh-cn": {"name": "Chinese (Simplified)", "flag": "🇨🇳"},
    "ja": {"name": "Japanese", "flag": "🇯🇵"},
    "ko": {"name": "Korean", "flag": "🇰🇷"},
    "ar": {"name": "Arabic", "flag": "🇸🇦"},
    # Add more as needed
}

def detect_top_languages(text, top_n=3):
    try:
        langs = detect_langs(text)
        top_langs = []
        for lang in langs[:top_n]:
            code = lang.lang
            info = LANGUAGE_MAP.get(code, {"name": code, "flag": ""})
            top_langs.append({
                "language_code": code,
                "language_name": info["name"],
                "flag": info["flag"],
                "confidence": round(lang.prob * 100, 2)
            })
        return top_langs
    except:
        return []

@app.route("/", methods=["GET", "POST"])
def home():
    results = []
    if request.method == "POST":
        text = request.form.get("text")
        if text:
            results = detect_top_languages(text, top_n=3)
    return render_template("index.html", results=results)

# 🌐 API endpoint
@app.route("/api/detect", methods=["POST"])
def api_detect():
    data = request.get_json()
    text = data.get("text", "")
    if not text:
        return jsonify({"error": "No text provided"}), 400
    results = detect_top_languages(text, top_n=3)
    return jsonify({"results": results})

if __name__ == "__main__":
    app.run(debug=True)