from flask import Flask, send_file, Response, jsonify
import subprocess
import sys
import os
import re
import tempfile
app = Flask(__name__)
folder = os.path.dirname(os.path.abspath(__file__))
@app.route("/")
def home():
    return send_file(os.path.join(folder, "index.html"))
@app.route("/style.css")
def css():
    return send_file(os.path.join(folder, "style.css"))
@app.route("/script.js")
def javascript():
    return send_file(os.path.join(folder, "script.js"))
@app.route("/generate", methods=["POST"])
def generate():
    try:
        with tempfile.TemporaryDirectory() as temp:
            result = subprocess.run(
                [sys.executable, os.path.join(folder, "aurora.py")],
                cwd=temp,
                capture_output=True,
                text=True,
                check=True
            )
            match = re.search(r"Wallpaper seed:\s*(\d+)", result.stdout)
            if match is None:
                return jsonify({"error": "Seed not found"}), 500
            seed = match.group(1)
            filename = os.path.join(temp, "Aurora-" + seed + ".png")
            with open(filename, "rb") as file:
                image_data = file.read()
        return Response(
            image_data,
            mimetype="image/png",
            headers={"X-Seed": seed}
        )
    except Exception as error:
        return jsonify({"error": str(error)}), 500
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)