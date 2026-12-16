import streamlit as st
import joblib
import re
import string
import nltk

from nltk.corpus import stopwords

# Page configuration
st.set_page_config(
    page_title="Sentiment Analysis",
    page_icon="😊",
    layout="centered"
)

# Load model
model = joblib.load('sentiment_model.pkl')

encoder = joblib.load('label_encoder.pkl')

# Load stopwords
stop_words = set(stopwords.words('english'))


# Preprocessing function
def preprocess_text(text):

    text = text.lower()

    text = text.translate(
        str.maketrans('', '', string.punctuation)
    )

    text = re.sub(r'\d+', '', text)

    text = text.encode(
        'ascii', 'ignore'
    ).decode()

    words = text.split()

    words = [
        word for word in words
        if word not in stop_words
    ]

    return ' '.join(words)


# Main heading
st.title("😊 Sentiment Analysis System")

st.write(
    "Enter a sentence below to predict the emotion "
    "using Machine Learning."
)

st.divider()


# User input
user_input = st.text_area(
    "Enter your text here:",
    placeholder="Example: I am feeling very happy today..."
)


# Prediction button
if st.button("Predict Sentiment"):

    if user_input.strip():

        cleaned_text = preprocess_text(user_input)

        if not cleaned_text.strip():
            st.warning("Please enter meaningful text.")
        else:
            prediction = model.predict([cleaned_text])

            emotion = encoder.inverse_transform(
                prediction
            )[0]

            # Display result
            st.success("Prediction Completed!")

            st.subheader("Predicted Emotion:")

            st.markdown(
                f"## 🎯 {emotion.upper()}"
            )

    else:
        st.warning("Please enter some text first.")


st.divider()

st.caption(
    "Sentiment Analysis Project | Machine Learning "
    "| TF-IDF + Logistic Regression"
)