import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense


text = "shakespeare was a great playwright and poet"


chars = sorted(list(set(text)))
char_to_idx = {c:i for i,c in enumerate(chars)}
idx_to_char = {i:c for c,i in char_to_idx.items()}


seq_length = 5
X = []
y = []

for i in range(len(text) - seq_length):
    seq = text[i:i+seq_length]
    target = text[i+seq_length]
    
    X.append([char_to_idx[c] for c in seq])
    y.append(char_to_idx[target])

X = np.array(X)
y = np.array(y)


X = tf.keras.utils.to_categorical(X, num_classes=len(chars))
y = tf.keras.utils.to_categorical(y, num_classes=len(chars))


model = Sequential([
    LSTM(128, input_shape=(seq_length, len(chars))),
    Dense(len(chars), activation='softmax')
])

model.compile(loss='categorical_crossentropy', optimizer='adam')


model.fit(X, y, epochs=20, batch_size=32)


def predict_next(input_text):
    input_seq = [char_to_idx[c] for c in input_text]
    input_seq = tf.keras.utils.to_categorical(input_seq, num_classes=len(chars))
    input_seq = np.reshape(input_seq, (1, seq_length, len(chars)))
    
    pred = model.predict(input_seq, verbose=0)
    return idx_to_char[np.argmax(pred)]


print("Next char for 'shake':", predict_next("shake"))