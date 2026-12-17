import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from tensorflow import keras
from tensorflow.keras import layers
keras.utils.set_random_seed(0)

def tokens(text):
    t = text.lower()
    for ch in ".,!?":
        t =t.replace(ch," ")

    stop = {"a", "an", "the", "to", "and", "is", "it", "with", "this", "i"}
    return [w for w in t.split() if w not in stop]

POS = {"great", "loved", "excellent", "happy", "wonderful", "fast"}
NEG = {"bad", "poor", "worst", "broken", "terrible", "damaged", "late"}
reviews = [
 ("Great kit, easy to use.", 1),
 ("Loved the fast delivery!", 1),
 ("Excellent quality cloth.", 1),
 ("Happy with this mug.", 1),
 ("Wonderful, and fast.", 1),
 ("Great, happy purchase.", 1),
 ("Bad stitch, came torn.", 0),
 ("Late and damaged box.", 0),
 ("Poor quality, not happy.", 0),
 ("Worst mug I bought.", 0),
 ("Broken zip. Terrible.", 0),
 ("Damaged, poor, late parcel.", 0),
]


def cues(text):
    toks = tokens(text)
    return [sum(w in POS for w in toks),sum(w in NEG for w in toks)]

# print(cue(reviews[-1][0]))

X = np.array([cues(t) for t, _ in reviews], dtype="float32")
y = np.array([k for _, k in reviews])

X_train, X_test, y_train, y_test = train_test_split(
 X, y, test_size=0.33, random_state=0, stratify=y
)

sent = keras.Sequential([
 layers.Input(shape=(2,)),
 layers.Dense(1, activation="sigmoid"),
])

sent.compile(
 optimizer=keras.optimizers.Adam(0.1),
 loss="binary_crossentropy",
 metrics=["accuracy"],
)


sent.fit(X_train,y_train,epochs=200, batch_size=4,verbose=1)
proba = sent.predict(X_test, verbose=0).ravel()
pred = (proba >= 0.5).astype(int)

print(accuracy_score(y_test,pred))

print("cues ", X_test.astype(int).tolist())
print("label ", y_test.tolist())
print("chance", np.round(proba.astype(float), 2).tolist())