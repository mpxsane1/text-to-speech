import base64
import io

from flask import Flask, jsonify, render_template, request
from gtts import gTTS
from gtts.lang import tts_langs
from mutagen.mp3 import MP3
from pypdf import PdfReader

app = Flask(__name__)


def compute_timings(words, duration):
    """Distribute audio duration across words proportionally by character length."""
    if not words:
        return []
    weights = [len(w) + 1 for w in words]
    total = sum(weights)
    timings, t = [], 0.0
    for word, weight in zip(words, weights):
        dur = (weight / total) * duration
        timings.append({"word": word, "start": t, "end": t + dur})
        t += dur
    return timings


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/languages")
def languages():
    return jsonify(tts_langs())


@app.route("/speak", methods=["POST"])
def speak():
    data = request.get_json() or {}
    text = data.get("text", "").strip()
    lang = data.get("lang", "en").strip()

    if not text:
        return jsonify({"status": "error", "message": "No text provided"}), 400

    tts = gTTS(text=text, lang=lang)
    buf = io.BytesIO()
    tts.write_to_fp(buf)

    audio_bytes = buf.getvalue()
    buf.seek(0)
    duration = MP3(buf).info.length

    lines = text.splitlines() or [text]
    timings = compute_timings(lines, duration)
    audio_b64 = base64.b64encode(audio_bytes).decode()
    return jsonify({"audio": audio_b64, "timings": timings})


@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if not file:
        return jsonify({"error": "No file provided"}), 400

    name = file.filename.lower()
    if name.endswith(".txt"):
        text = file.read().decode("utf-8", errors="replace")
    elif name.endswith(".pdf"):
        reader = PdfReader(io.BytesIO(file.read()))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    else:
        return jsonify({"error": "Only .txt and .pdf files are supported"}), 400

    return jsonify({"text": text.strip()})


if __name__ == "__main__":
    app.run(debug=True)
