from transformers import pipeline
pipeline=("summarization",model="gpt2")
print(pipeline("summerize about google",max_lenght=50))