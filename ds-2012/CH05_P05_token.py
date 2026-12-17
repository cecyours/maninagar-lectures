
def tokens(text):
    t = text.lower()
    for ch in ".,!?":
        t =t.replace(ch," ")

    stop = {"a", "an", "the", "to", "and", "is", "it", "with", "this", "i"}
    return [w for w in t.split() if w not in stop]

docs = [
 "Great mug, great price!", # 1
 "The mug is late.", # 2
 "Late again, and the box is torn.", # 3
]

for text in docs:
    print(tokens(text))

vocab = sorted({w for d in docs for w in tokens(d)})
print(vocab)
for d in docs:
 toks = tokens(d)
 print([toks.count(w) for w in vocab])