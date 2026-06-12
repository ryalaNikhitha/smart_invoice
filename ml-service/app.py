import re
import spacy
import joblib

from flask import Flask, request, jsonify
from utils import extract_text_from_image

app = Flask(__name__)

# Load trained spaCy model
nlp = spacy.load("model/ner_model")

# Load classification model
classifier = joblib.load("model/classifier.pkl")
tfidf = joblib.load("model/tfidf.pkl")
label_encoder = joblib.load("model/label_encoder.pkl")


# --------------------------------
# Extraction Functions
# --------------------------------

def extract_invoice_number(text):
    pattern = r"Invoice\s*No\s*[:\n.\-]*\s*#?\s*([0-9A-Z\-]+)"

    match = re.search(pattern, text, re.IGNORECASE)

    if match:
        value = match.group(1).strip()
        value = value.replace(" ", "")
        return value

    return ""

def extract_amount(text):
    amounts = re.findall(r"\$\s*([\d\s,]+\.?\d*)", text)

    if amounts:
        cleaned = amounts[-1].replace(" ", "").replace(",", "")
        return cleaned

    return ""


def extract_date(text):
    pattern = r"Date\s*of\s*issue[:\n\s]*([0-9]{2}[/-][0-9]{2}[/-][0-9]{4})"

    match = re.search(pattern, text, re.IGNORECASE)

    if match:
        return match.group(1).strip()

    return ""


def extract_vendor(text):
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    for i, line in enumerate(lines):
        if "seller" in line.lower():
            if i + 1 < len(lines):
                return lines[i + 1]

    for i, line in enumerate(lines):
        if "vendor" in line.lower():
            if i + 1 < len(lines):
                return lines[i + 1]

    return ""


def classify_category(vendor, description):
    combined_text = vendor + " " + description

    transformed_text = tfidf.transform([combined_text])

    prediction = classifier.predict(transformed_text)

    category = label_encoder.inverse_transform(prediction)[0]

    return category


# --------------------------------
# Routes
# --------------------------------

@app.route("/")
def home():
    return "ML Service Running Successfully!"


@app.route("/process-invoice", methods=["POST"])
def process_invoice():
    if "file" not in request.files:
        return jsonify({
            "error": "No file uploaded"
        }), 400

    import os

    file = request.files["file"]

    uploads_dir = "debug_uploads"
    os.makedirs(uploads_dir, exist_ok=True)

    file_path = os.path.join(
        uploads_dir,
        file.filename
    )

    file.save(file_path)

    print("Saved file path:", file_path)
    print("Original filename:", file.filename)
    print("File size:", os.path.getsize(file_path))

    # PaddleOCR extraction
    extracted_text = extract_text_from_image(file_path)
    print("\n===== OCR RAW TEXT =====\n")
    print(extracted_text)
    print("\n========================\n")

    vendor = extract_vendor(extracted_text)
    invoice_id = extract_invoice_number(extracted_text)
    amount = extract_amount(extracted_text)
    date = extract_date(extracted_text)

    # Category classification
    category = classify_category(
        vendor,
        extracted_text
    )

    return jsonify({
        "vendor": vendor,
        "invoice_id": invoice_id,
        "amount": amount,
        "date": date,
        "category": category,
        "raw_text": extracted_text
    })


if __name__ == "__main__":
    app.run(debug=False, port=5000)