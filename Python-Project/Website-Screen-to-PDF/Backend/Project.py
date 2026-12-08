from flask import Flask, request, send_file
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import io

app = Flask(__name__)

# Allow frontend connection
@app.after_request
def add_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response

@app.route("/")
def home():
    return "Screenshot to PDF Backend Running!"

@app.route("/convert", methods=["POST"])
def convert():
    try:
        image_file = request.files["image"]

        img = Image.open(image_file).convert("RGB")

        output = io.BytesIO()
        pdf = canvas.Canvas(output)

        pdf.drawImage(
            ImageReader(img),
            50, 100,
            width=500,
            height=600,
            preserveAspectRatio=True
        )

        pdf.save()
        output.seek(0)

        return send_file(
            output,
            mimetype="application/pdf",
            as_attachment=True,
            download_name="Website.pdf"
        )

    except Exception as e:
        return str(e), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)