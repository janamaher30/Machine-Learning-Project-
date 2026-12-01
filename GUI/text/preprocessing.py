import os
import re

import joblib
import nltk
from nltk.corpus import stopwords

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.abspath(os.path.join(_HERE, "..", ".."))

VECTORIZER_CANDIDATES = [
    os.path.join(_ROOT, "models", "text", "tfidf_vectorizer.joblib"),
    os.path.join(_ROOT, "models", "tfidf_vectorizer.joblib"),
    os.path.join(_ROOT, "Models", "tfidf_vectorizer.joblib"),
    os.path.join(_HERE, "models", "tfidf_vectorizer.joblib"),
    os.path.join(_HERE, "tfidf_vectorizer.joblib"),
]


def _find_vectorizer_path():
    for path in VECTORIZER_CANDIDATES:
        if os.path.exists(path):
            return path
    raise FileNotFoundError(
        "tfidf_vectorizer.joblib not found. Looked in:\n  "
        + "\n  ".join(VECTORIZER_CANDIDATES)
    )


def _load_stop_words():
    try:
        words = set(stopwords.words("english"))
    except LookupError:
        nltk.download("stopwords", quiet=True)
        words = set(stopwords.words("english"))
    # keep negations.
    negations = {"not", "no", "nor"}
    return words - negations


STOP_WORDS = _load_stop_words()

_tfidf = None


def _get_vectorizer():
   
    global _tfidf
    if _tfidf is None:
        _tfidf = joblib.load(_find_vectorizer_path())
    return _tfidf


def clean_text(review: str) -> str:
    text = str(review)

    # lowercase
    text = text.lower()

    # contractions
    text = text.replace("won't", "will not")
    text = text.replace("can't", "cannot")
    text = re.sub(r"n't\b", " not", text)

    # remove html tags, punctuation, digits
    text = re.sub(r"<.*?>", " ", text)
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\d+", " ", text)

    # remove stopwords
    text = " ".join(word for word in text.split() if word not in STOP_WORDS)

    # remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()
    return text


def preprocess(review: str):
    if review is None or not str(review).strip():
        raise ValueError("Please enter a review.")

    cleaned = clean_text(review)
    if not cleaned:
        raise ValueError(
            "The review has no meaningful words after cleaning. "
            "Please write a longer review."
        )

    
    return _get_vectorizer().transform([cleaned])


if __name__ == "__main__":
    sample = "I didn't like this movie, it's <br /> NOT good at all! 10/10 won't watch again."
    print("Cleaned:", clean_text(sample))
    features = preprocess(sample)
    print("Features shape:", features.shape)
