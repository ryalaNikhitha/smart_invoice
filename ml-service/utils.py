from paddleocr import PaddleOCR

ocr = PaddleOCR(
    use_angle_cls=False,
    lang="en"
)


def extract_text_from_image(image_path):
    result = ocr.ocr(image_path)

    print("\n===== FULL OCR RESULT =====\n")
    print(result)
    print("\n===========================\n")

    extracted_text = ""

    try:
        if result and isinstance(result, list):
            first_result = result[0]

            if "rec_texts" in first_result:
                extracted_text = "\n".join(
                    first_result["rec_texts"]
                )

    except Exception as e:
        print("OCR Parsing Error:", str(e))

    return extracted_text