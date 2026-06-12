from transformers import AutoProcessor, LayoutLMv3ForTokenClassification
from PIL import Image
import torch

MODEL_NAME = "nielsr/layoutlmv3-finetuned-funsd"

print("Loading LayoutLMv3 model...")

processor = AutoProcessor.from_pretrained(
    MODEL_NAME,
    apply_ocr=True
)

model = LayoutLMv3ForTokenClassification.from_pretrained(
    MODEL_NAME
)

print("LayoutLMv3 loaded successfully.")


def extract_invoice_fields(image_path):
    image = Image.open(image_path).convert("RGB")

    encoding = processor(
        images=image,
        return_tensors="pt"
    )

    with torch.no_grad():
        outputs = model(**encoding)

    predictions = outputs.logits.argmax(-1).squeeze().tolist()
    tokens = processor.tokenizer.convert_ids_to_tokens(
        encoding["input_ids"].squeeze().tolist()
    )

    print("\n===== TOKENS + PREDICTIONS =====\n")

    for token, pred in zip(tokens, predictions):
        print(token, "->", pred)

    print("\n===============================\n")

    return {
        "vendor": None,
        "issueDate": None,
        "total": None,
        "invoiceNo": None
    }


if __name__ == "__main__":
    result = extract_invoice_fields("sample_invoice.jpg")
    print(result)