from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, A3, letter, portrait, landscape
from reportlab.lib.utils import ImageReader
from io import BytesIO
import base64

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Website Screenshot to PDF Server Running!"

@app.route("/create-pdf", methods=["POST"])
def create_pdf():
    try:
        data = request.json

        image_data = data["image"].split(",")[1]
        image = Image.open(
            BytesIO(base64.b64decode(image_data))
        ).convert("RGB")

        sizes = {
            "A4": A4,
            "A3": A3,
            "Letter": letter
        }

        page = sizes.get(data["page_size"], A4)

        if data["orientation"] == "landscape":
            page = landscape(page)
        else:
            page = portrait(page)

        output = BytesIO()
        pdf = canvas.Canvas(output, pagesize=page)

        width, height = page
        img_w, img_h = image.size

        margin = 24
        scale = min(
            (width - 2 * margin) / img_w,
            (height - 2 * margin) / img_h
        )

        draw_w = img_w * scale
        draw_h = img_h * scale

        x = (width - draw_w) / 2
        y = (height - draw_h) / 2

        pdf.drawImage(
            ImageReader(image),
            x, y,
            width=draw_w,
            height=draw_h
        )

        pdf.save()
        output.seek(0)

        return send_file(
            output,
            mimetype="application/pdf",
            as_attachment=True,
            download_name="Website-Screenshot.pdf"
        )

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )