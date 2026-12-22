import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.model_selection import train_test_split
from tensorflow.keras import layers, models
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.models import load_model

# 2. Configuration
IMG_SIZE = 128
MAX_IMAGES = 5000
BATCH_SIZE = 64
EPOCHS = 15

model_path = "cat_dog_cnn_model.keras"

model = load_model(model_path)

# 1. Dataset paths
source = r"D:\archive\PetImages"

cats = os.path.join(source, "Cat")
dogs = os.path.join(source, "Dog")

test_imgs = ["./assets/test.jpg","./assets/a.jpg","./assets/b.jpg","./assets/c.jpg"]

print("\nModel Loaded Successfully!")

# 17. Test the same images again
for image_path in test_imgs:

    img = cv2.imread(image_path)

    if img is None:
        print("Image not found:", image_path)
        continue

    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Normalize
    img = img.astype("float32") / 255.0

    # Add batch dimension
    img = np.expand_dims(img, axis=0)

    # Prediction
    prediction = model.predict(img, verbose=0)[0][0]

    if prediction >= 0.5:
        result = "DOG"
        confidence = prediction * 100
    else:
        result = "CAT"
        confidence = (1 - prediction) * 100

    print("\nImage:", image_path)
    print("Prediction:", result)
    print("Confidence:", round(float(confidence), 2), "%")