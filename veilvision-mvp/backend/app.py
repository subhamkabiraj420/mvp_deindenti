from flask import Flask, request, send_file, jsonify
from werkzeug.utils import secure_filename
import os
from veilvision_blur import detect_and_anonymize

app = Flask(__name__)
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.route("/anonymize", methods=["POST"])
def anonymize():
    if 'file' not in request.files:
        return jsonify({"error": "file required"}), 400
    f = request.files['file']
    filename = secure_filename(f.filename)
    inpath = os.path.join(UPLOAD_DIR, filename)
    outpath = os.path.join(UPLOAD_DIR, "anon_" + filename)
    f.save(inpath)
    detect_and_anonymize(inpath, outpath)
    return send_file(outpath, mimetype="image/jpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
