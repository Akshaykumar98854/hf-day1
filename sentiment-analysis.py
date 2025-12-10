from transformers import pipeline
sentiment = pipeline("sentiment-analysis",model="gpt2")
print(sentiment("I love learning AI!"))
