import pandas as pd
import re
import string
import joblib
import nltk

from nltk.corpus import stopwords
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

# Download stopwords
nltk.download('stopwords')

# Load dataset
df = pd.read_csv(
    'train.txt',
    sep=';',
    header=None,
    names=['text', 'emotions']
)

# Remove missing values
df.dropna(inplace=True)

# Text preprocessing
stop_words = set(stopwords.words('english'))

def preprocess_text(text):

    text = str(text).lower()

    # Remove punctuation
    text = text.translate(
        str.maketrans('', '', string.punctuation)
    )

    # Remove numbers
    text = re.sub(r'\d+', '', text)

    # Remove non-ASCII characters
    text = text.encode('ascii', 'ignore').decode()

    # Remove stopwords
    words = text.split()

    words = [
        word for word in words
        if word not in stop_words
    ]

    return ' '.join(words)


df['text'] = df['text'].apply(preprocess_text)

# Encode emotions
encoder = LabelEncoder()

y = encoder.fit_transform(df['emotions'])

X = df['text']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# Create ML Pipeline
model = Pipeline([
    ('tfidf', TfidfVectorizer()),
    ('classifier', LogisticRegression(max_iter=1000))
])

# Train model
model.fit(X_train, y_train)

# Prediction
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", accuracy)

# Save model and encoder
joblib.dump(model, 'sentiment_model.pkl')

joblib.dump(encoder, 'label_encoder.pkl')

print("Model saved successfully!")