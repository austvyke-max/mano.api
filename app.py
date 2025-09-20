from flask import Flask, request, jsonify, send_from_directory
import os, uuid

app = Flask(__name__)
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "file field is required"}), 400

    f = request.files["file"]
    filename = f"{uuid.uuid4().hex}.png"
    path = os.path.join(UPLOAD_DIR, filename)
    f.save(path)

    url = f"https://YOUR-DOMAIN/files/{filename}"
    return jsonify({"url": url})

@app.route("/files/<path:name>")
def files(name):
    return send_from_directory(UPLOAD_DIR, name)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
