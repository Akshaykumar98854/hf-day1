ner = pipeline("ner", grouped_entities=True)
ner("Elon Musk founded SpaceX in the United States.")