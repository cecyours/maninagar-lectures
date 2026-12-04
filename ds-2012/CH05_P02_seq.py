import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from tensorflow import keras
from tensorflow.keras import layers
keras.utils.set_random_seed(0)

hours = np.array(
 [1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 8, 9, 10, 10], dtype="float32"
).reshape(-1, 1)
passed = np.array(
 [0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1], dtype="float32"
)

X_train,X_test,y_train,y_test = train_test_split(hours,passed,test_size=0.25,stratify=passed)

model = keras.Sequential([
 layers.Input(shape=(1,)),
 layers.Dense(1, activation="sigmoid"),
])

model.compile(
 optimizer=keras.optimizers.Adam(0.1),
 loss="binary_crossentropy",
 metrics=["accuracy"],
)

hist = model.fit(X_train, y_train, epochs=300, batch_size=4, verbose=1)
loss = hist.history["loss"]
print("loss", [round(loss[e - 1], 3) for e in (1, 50, 100, 150, 200, 250, 300)])
proba = model.predict(X_test, verbose=0).ravel()
pred = (proba >= 0.5).astype(int)

print(proba)
print(pred.tolist())