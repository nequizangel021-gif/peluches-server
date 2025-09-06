from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import os
import qrcode

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def index():
    images = os.listdir(app.config["UPLOAD_FOLDER"])
    return render_template("index.html", images=images)

@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return redirect(url_for("index"))
    file = request.files["file"]
    if file.filename != "":
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)
    return redirect(url_for("index"))

@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

@app.route("/qr")
def qr_code():
    url = request.url_root
    img = qrcode.make(url)
    qr_path = os.path.join(app.config["UPLOAD_FOLDER"], "qr.png")
    img.save(qr_path)
    return send_from_directory(app.config["UPLOAD_FOLDER"], "qr.png")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
