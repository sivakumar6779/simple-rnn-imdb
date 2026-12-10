
import streamlit as st
import tensorflow as tf

from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing import sequence
from tensorflow.keras.preprocessing.text import text_to_word_sequence
from tensorflow.keras.models import load_model as keras_load_model

# IMDB preprocessing settings
MAX_WORDS = 10000
MAX_LENGTH = 500

# Load model only once
@st.cache_resource
def get_model():
    return keras_load_model(
        "simple_rnn_imdb.h5",
        compile=False
    )

# Load vocabulary
@st.cache_data
def get_word_index():
    return imdb.get_word_index()

model = get_model()
word_index = get_word_index()

# Convert review text into model input
def preprocess_text(text):
    words = text_to_word_sequence(text)

    # IMDB reserves 1 for start and 2 for unknown words
    encoded_review = [1]

    for word in words:
        word_id = word_index.get(word)

        if word_id is None or word_id + 3 >= MAX_WORDS:
            encoded_review.append(2)
        else:
            encoded_review.append(word_id + 3)

    padded_review = sequence.pad_sequences(
        [encoded_review],
        maxlen=MAX_LENGTH,
        padding="pre",
        truncating="pre"
    )

    return padded_review

# Streamlit interface
st.title("IMDB Movie Review Sentiment Analysis")

st.write(
    "Enter a movie review to classify it as positive or negative."
)

user_input = st.text_area(
    "Enter your movie review:",
    height=150
)

if st.button("Classify Sentiment"):

    if not user_input.strip():
        st.warning("Please enter a movie review.")
    else:
        processed_input = preprocess_text(user_input)

        prediction = model.predict(
            processed_input,
            verbose=0
        )

        score = float(prediction[0][0])

        if score >= 0.5:
            st.success("Sentiment: Positive 😊")
        else:
            st.error("Sentiment: Negative 😞")

        st.write(f"Positive probability: {score:.4f}")

