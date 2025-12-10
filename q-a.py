qa = pipeline("question-answering")
qa({
    "question": "Who founded SpaceX?",
    "context": "SpaceX was founded by Elon Musk in 2002."
})