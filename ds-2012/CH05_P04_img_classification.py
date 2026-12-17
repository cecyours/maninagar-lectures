import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from tensorflow import keras
from tensorflow.keras import layers

keras.utils.set_random_seed(0)

def tape(kind, n, seed, worn=0):
    rng = np.random.default_rng(seed)
    imgs = rng.random((n, 8, 8, 1)).astype("float32") * 0.12
    for i in range(n - worn):
        k = 2 + i % 4
        if kind == "h":
            imgs[i, k:k + 2, :, 0] = 1.0
        else:
            imgs[i, :, k:k + 2, 0] = 1.0
        return imgs
    
X = np.concatenate([tape("h", 20, 1, worn=2), tape("v", 20, 2, worn=2)])
y = np.array([0] * 20 + [1] * 20)

idx = np.arange(len(y))
print(idx)

X_train, X_test, y_train, y_test, i_train, i_test = train_test_split(
 X, y, idx, test_size=0.25, random_state=42, stratify=y
)

cnn = keras.Sequential([
 layers.Input(shape=(8, 8, 1)),
 layers.Conv2D(8, 3, activation="relu"),
 layers.MaxPooling2D(2),
 layers.Flatten(),
 layers.Dense(8, activation="relu"),
 layers.Dense(1, activation="sigmoid"),
])

cnn.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
cnn.fit(X_train,y_train,epochs=100,batch_size=8,verbose=1)

pred = (cnn.predict(X_test, verbose=0).ravel() >= 0.5).astype(int)
print("====> ",accuracy_score(y_test,pred))
print(confusion_matrix(y_test, pred))

