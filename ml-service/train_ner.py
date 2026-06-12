import spacy
from spacy.training.example import Example
from training_data import TRAIN_DATA
import random

# Create blank English model
nlp = spacy.blank("en")

# Create NER pipeline
if "ner" not in nlp.pipe_names:
    ner = nlp.add_pipe("ner")
else:
    ner = nlp.get_pipe("ner")

# Add labels
for _, annotations in TRAIN_DATA:
    for ent in annotations["entities"]:
        ner.add_label(ent[2])

# Begin training
optimizer = nlp.begin_training()

# Training loop
for i in range(30):
    random.shuffle(TRAIN_DATA)
    losses = {}

    for text, annotations in TRAIN_DATA:
        doc = nlp.make_doc(text)
        example = Example.from_dict(doc, annotations)
        nlp.update([example], drop=0.2, losses=losses)

    print(f"Iteration {i+1}, Losses: {losses}")

# Save trained model
nlp.to_disk("model/ner_model")

print("NER model trained and saved successfully!")