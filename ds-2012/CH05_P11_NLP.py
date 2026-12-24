
import numpy as np
import tensorflow as tf

from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout

# 1. Training dataset
text = """
Artificial intelligence is changing the world.
Machine learning helps computers learn from data.
Natural language processing helps computers understand human language.
Python is a popular programming language.
Deep learning is a part of artificial intelligence.
Artificial intelligence can generate new text.
Python is useful for data science and machine learning.
I love python programming.
"""

tokenizer = Tokenizer()
tokenizer.fit_on_texts([text])

total_words = len(tokenizer.word_index)+1

# print(tokenizer)
# print(total_words)

# 3. Create input sequences
input_sequences = []

for line in text.strip().split("\n"):
    token_list = tokenizer.texts_to_sequences([line])[0]

    for i in range(1, len(token_list)):
        n_gram_sequence = token_list[:i+1]
        input_sequences.append(n_gram_sequence)

# 4. Padding
max_sequence_len = max(len(seq) for seq in input_sequences)

print(input_sequences)
print(max_sequence_len)


input_sequences = pad_sequences(
    input_sequences,
    maxlen=max_sequence_len,
    padding='pre'
)

print("---------------")
print(input_sequences)

# 5. Split input and output
X = input_sequences[:, :-1]
y = input_sequences[:, -1]

y = tf.keras.utils.to_categorical(
    y,
    num_classes=total_words
)

print("=======")
print(X) ## input
print("=======")
print(y) ## output

# 6. Build LSTM model
model = Sequential([
    Embedding(total_words, 64),
    LSTM(100),
    Dropout(0.2),
    Dense(total_words, activation='softmax')
])

model.compile(
    loss='categorical_crossentropy',
    optimizer='adam',
    metrics=['accuracy']
)

# 7. Train model
model.fit(X, y, epochs=200, verbose=1)
# 8. Generate new text
def generate_text(seed_text, next_words=15):

    for _ in range(next_words):

        token_list = tokenizer.texts_to_sequences(
            [seed_text]
        )[0]

        token_list = pad_sequences(
            [token_list],
            maxlen=max_sequence_len - 1,
            padding='pre'
        )

        predicted = model.predict(token_list, verbose=0)

        predicted_word_index = np.argmax(predicted, axis=-1)[0]

        output_word = ""

        for word, index in tokenizer.word_index.items():
            if index == predicted_word_index:
                output_word = word
                break

        if not output_word:
            break

        seed_text += " " + output_word

    return seed_text


# 9. Test text generation
print(generate_text("artificial intelligence", 1))
print(generate_text("python is", 1))
print(generate_text("machine learning", 20))