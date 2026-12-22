import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.model_selection import train_test_split
from tensorflow.keras import layers, models
from tensorflow.keras.utils import to_categorical

# 1. Dataset paths
source = r"D:\archive\PetImages"

cats = os.path.join(source, "Cat")
dogs = os.path.join(source, "Dog")

test_imgs = ["./assets/test.jpg","./assets/a.jpg"]


# 2. Configuration
IMG_SIZE = 128
MAX_IMAGES = 5000
BATCH_SIZE = 64
EPOCHS = 15

labels = ['cats','dogs']
# dogs = 1
# cats = 0

# 3. Function to load and resize images
def load_images(folder, label, max_images=500):

    images = []
    labels = []

    files = os.listdir(folder)

    # Select maximum 500 images
    files = files[:max_images]

    for file in files:

        img_path = os.path.join(folder, file)

        try:
            img = cv2.imread(img_path)

            if img is None:
                continue

            # Resize image
            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

            # Convert BGR to RGB
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            images.append(img)
            labels.append(label)

        except Exception as e:
            print("Error loading:", file)

    print(f"Loaded {len(images)} images from {folder}")

    return images, labels



# 4. Load Cat images
cat_images, cat_labels = load_images(
    cats, label=0, max_images=MAX_IMAGES
)

# 5. Load Dog images
dog_images, dog_labels = load_images(
    dogs, label=1, max_images=MAX_IMAGES
)



# 6. Combine datasets
X = np.array(cat_images + dog_images, dtype=np.uint8)

y = np.array(cat_labels + dog_labels)
# 7. Normalize images
X = X.astype("float32") / 255.0

# 8. Split dataset (80% training, 20% testing)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training Images:", len(X_train))
print("Testing Images:", len(X_test))


model = models.Sequential([

    layers.Input(shape=(128, 128, 3)),

    # First convolution layer
    layers.Conv2D(32, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # Second convolution layer
    layers.Conv2D(64, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # Third convolution layer
    layers.Conv2D(128, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # Flatten layer
    layers.Flatten(),

    # Fully connected layer
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.5),

    # Output layer
    layers.Dense(1, activation="sigmoid")
])


# 10. Compile model
model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)

# 11. Display model
# model.summary()
# 12. Train CNN
history = model.fit(
    X_train,
    y_train,
    batch_size=BATCH_SIZE,
    epochs=EPOCHS,
    validation_split=0.2,
    verbose=1
)

# 13. Evaluate model
loss, accuracy = model.evaluate(X_test, y_test)

print("\nTest Loss:", loss)
print("Test Accuracy:", accuracy * 100, "%")

# 14. Plot accuracy
plt.figure(figsize=(8, 5))

plt.plot(history.history["accuracy"], label="Training Accuracy")
plt.plot(history.history["val_accuracy"], label="Validation Accuracy")

plt.title("CNN Model Accuracy")
plt.xlabel("Epochs")
plt.ylabel("Accuracy")
plt.legend()
plt.show()

# 15. Plot loss
plt.figure(figsize=(8, 5))

plt.plot(history.history["loss"], label="Training Loss")
plt.plot(history.history["val_loss"], label="Validation Loss")

plt.title("CNN Model Loss")
plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.legend()
plt.show()

# 16. Predict test images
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

# 17. Save model
model.save("cat_dog_cnn_model.keras")

print("\nCNN Model Saved Successfully!")