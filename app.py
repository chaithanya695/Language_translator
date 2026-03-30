from flask import Flask, render_template, request
from googletrans import Translator
import os

app = Flask(__name__)
translator = Translator()

lang_dict = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "French": "fr",
    "Spanish": "es"
}

@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""

    if request.method == "POST":
        text = request.form["text"]
        lang = request.form["language"]

        translated = translator.translate(text, dest=lang_dict[lang])
        translated_text = translated.text

    return render_template("index.html", translated_text=translated_text)

# ✅ IMPORTANT (for Render)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))