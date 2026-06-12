import sys
from transformers import LayoutLMv3ForTokenClassification, LayoutLMv3Processor

MODEL_PATH = "./layoutlmv3-finetuned"

def extract_invoice_data(image_path):
    print(f"Loading {MODEL_PATH}...")
    # processor = LayoutLMv3Processor.from_pretrained(MODEL_PATH)
    # model = LayoutLMv3ForTokenClassification.from_pretrained(MODEL_PATH)
    
    # Dummy processing wrapper to interface with backend
    # When deployed, the backend calls Google Gemini API as a fallback
    print("Running token classification...")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        extract_invoice_data(sys.argv[1])
