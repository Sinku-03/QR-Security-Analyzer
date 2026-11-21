import os
import cv2

from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

from security_analyzer import analyze_qr_content

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def decode_qr(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return None

    detector = cv2.QRCodeDetector()

    data, points, _ = detector.detectAndDecode(image)

    if data:
        return data

    return None


@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    error = None

    if request.method == "POST":

        if "qr_image" not in request.files:
            error = "No image was uploaded."

        else:
            file = request.files["qr_image"]

            if file.filename == "":
                error = "Please select an image."

            elif not allowed_file(file.filename):
                error = "Only PNG, JPG and JPEG images are allowed."

            else:
                filename = secure_filename(file.filename)

                filepath = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )

                file.save(filepath)

                qr_content = decode_qr(filepath)

                if not qr_content:
                    error = "QR code could not be detected."
                else:
                    result = analyze_qr_content(qr_content)
                       

    return render_template(
        "index.html",
        result=result,
        error=error
    )
@app.route("/analyze-content", methods=["POST"])
def analyze_content():

    data = request.get_json(silent=True)

    if not data or "content" not in data:

        return jsonify({
            "error": "No QR content received."
        }), 400

    content = str(
        data["content"]
    ).strip()

    if not content:

        return jsonify({
            "error": "QR code contained no data."
        }), 400

    result = analyze_qr_content(content)

    return jsonify(result)

# -------------------------------------------------
# CAMERA RESULT PAGE
# -------------------------------------------------

@app.route("/camera-result")
def camera_result():

    return render_template("camera_result.html")


# -------------------------------------------------
# START FLASK APPLICATION
# -------------------------------------------------



if __name__ == "__main__":
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    app.run(debug=True)