import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

from data import load_data
from preprocessing import clean_text


# Load dataset
data = load_data()


# Clean text
data["text"] = data["text"].apply(
    clean_text
)


# Input and output
X = data["text"]
y = data["label"]


# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)


# TF-IDF
tfidf = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1, 2)
)


X_train_tfidf = tfidf.fit_transform(
    X_train
)

X_test_tfidf = tfidf.transform(
    X_test
)


# Machine Learning
model = LogisticRegression(
    max_iter=1000
)

model.fit(
    X_train_tfidf,
    y_train
)


# Accuracy
y_pred = model.predict(
    X_test_tfidf
)

accuracy = accuracy_score(
    y_test,
    y_pred
)

print(
    "Accuracy:",
    round(accuracy * 100, 2),
    "%"
)


# Prediction function
def predict_news(news):

    cleaned_news = clean_text(news)

    news_tfidf = tfidf.transform(
        [cleaned_news]
    )

    prediction = model.predict(
        news_tfidf
    )[0]

    probability = model.predict_proba(
        news_tfidf
    )[0]

    confidence = np.max(
        probability
    ) * 100

    return {
        "prediction": str(prediction),
        "confidence": round(
            confidence,
            2
        )
    }