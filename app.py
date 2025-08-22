from flask import Flask, request, send_file, render_template, redirect, url_for, flash
from cryptosteganography import CryptoSteganography
import tempfile

app = Flask(__name__)
app.secret_key = "super_secret_key"

SECRET_KEY = "dOUtbeRzxfL9S0UWQnl0OmViCxBzuy7yehzOisTTDL"
stego = CryptoSteganography(SECRET_KEY)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/hide", methods=["POST"])
def hide():
    if "image" not in request.files or "message" not in request.form:
        flash("Не выбрано изображение или сообщение!")
        return redirect(url_for("index"))

    img = request.files["image"]
    message = request.form["message"]

    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as in_file:
        img.save(in_file.name)
        out_path = in_file.name.replace(".png", "_out.png")
        stego.hide(in_file.name, out_path, message.encode())

    return send_file(out_path, as_attachment=True, download_name="hidden.png")

@app.route("/retrieve", methods=["POST"])
def retrieve():
    if "image" not in request.files or "key" not in request.form:
        flash("Не выбрано изображение или ключ!")
        return redirect(url_for("index"))

    img = request.files["image"]
    key = request.form["key"]

    if key != SECRET_KEY:
        return "Неверный ключ!", 400

    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as in_file:
        img.save(in_file.name)
        encrypted_msg = stego.retrieve(in_file.name)

    if encrypted_msg:
        return encrypted_msg.decode()
    else:
        return "Сообщение не найдено!", 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
