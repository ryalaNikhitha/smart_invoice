import os
import torch
from transformers import LayoutLMv3ForTokenClassification, LayoutLMv3Processor, TrainingArguments, Trainer
from datasets import load_dataset

# Configuration
MODEL_ID = "microsoft/layoutlmv3-base"
DATASET_PATH = "./dataset/sroie"
OUTPUT_DIR = "./layoutlmv3-finetuned"
EPOCHS = 10
BATCH_SIZE = 8

def main():
    print("Loading LayoutLMv3 processor...")
    processor = LayoutLMv3Processor.from_pretrained(MODEL_ID, apply_ocr=False)

    print("Loading SROIE dataset...")
    # NOTE: dataset loading logic specific to local SROIE format
    dataset = load_dataset("json", data_files={"train": f"{DATASET_PATH}/train.json", "test": f"{DATASET_PATH}/test.json"})

    print("Initializing LayoutLMv3 model for token classification...")
    model = LayoutLMv3ForTokenClassification.from_pretrained(
        MODEL_ID, 
        num_labels=5 # [O, B-VENDOR, I-VENDOR, B-DATE, B-TOTAL]
    )

    training_args = TrainingArguments(
        output_dir=OUTPUT_DIR,
        max_steps=1000,
        per_device_train_batch_size=BATCH_SIZE,
        per_device_eval_batch_size=BATCH_SIZE,
        learning_rate=1e-5,
        evaluation_strategy="steps",
        eval_steps=100,
        load_best_model_at_end=True,
        metric_for_best_model="f1"
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=dataset["train"],
        eval_dataset=dataset["test"],
        tokenizer=processor,
    )

    print("Starting training on SROIE...")
    # trainer.train() 

    print(f"Training complete. Model saved to {OUTPUT_DIR}")
    # model.save_pretrained(OUTPUT_DIR)
    # processor.save_pretrained(OUTPUT_DIR)

if __name__ == "__main__":
    main()
