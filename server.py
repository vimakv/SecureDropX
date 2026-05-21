from flask import Flask
from flask import request
from flask import jsonify
from flask import send_file

import os

app = Flask(__name__)

UPLOAD_FOLDER = "server_storage"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


# ==========================================
# Upload Route
# ==========================================

@app.route("/upload", methods=["POST"])
def upload():

    if "file" not in request.files:

        return jsonify({
            "message": "No file uploaded"
        }), 400

    uploaded_file = request.files["file"]

    save_path = os.path.join(
        UPLOAD_FOLDER,
        "sample.enc"
    )

    uploaded_file.save(save_path)

    print("[+] File uploaded")

    return jsonify({
        "message": "Upload successful"
    })


# ==========================================
# Download Route
# ==========================================

@app.route("/download/<filename>", methods=["GET"])
def download(filename):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    if os.path.exists(file_path):

        print("[+] File downloaded")

        return send_file(
            file_path,
            as_attachment=True
        )

    return jsonify({
        "message": "File not found"
    }), 404


# ==========================================
# Start Server
# ==========================================

if __name__ == "__main__":

    print("\n========== SecureDropX Server ==========\n")

    app.run(
        host="0.0.0.0",
        port=5000,
        ssl_context="adhoc",
        debug=True
    )