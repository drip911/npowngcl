import spacy

nlp = spacy.load("en_core_web_sm")


headlines = [
    "Apple launches new iPhone in California",
    "Prime Minister Narendra Modi visits USA",
    "Google invests in AI startup in London"
]

for headline in headlines:
    doc = nlp(headline)
    print("\nHeadline:", headline)
    
    print("Entities:")
    for ent in doc.ents:
        print(ent.text, "-", ent.label_)