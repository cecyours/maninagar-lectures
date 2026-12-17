from textblob import TextBlob
data = "Loved the fast delivery!"
sent = TextBlob(data)
x = sent.sentiment
print(x)

data = "Worst mug I bought."
sent = TextBlob(data)
x = sent.sentiment
print(x)