
import joblib
from pathlib import Path

from .preprocessing import preprocess

MODEL_DIR = (
    Path(__file__).resolve().parents[2]
    / "Models"
    / "Text"
)
def load_models():
    models = {
        "logistic_regression": joblib.load(
            MODEL_DIR / "logistic_regression.pkl"
        ),
        "linear_svm": joblib.load(
            MODEL_DIR / "linear_svm.pkl"
        ),
        "voting_classifier": joblib.load(
            MODEL_DIR / "voting_classifier.pkl"
        )
    }
    return models
def predict(review, model_name, models):
    if model_name not in models:
        raise ValueError("Invalid model name.")

    processed_review = preprocess(review)
    model = models[model_name]

    prediction = model.predict(processed_review)[0]
    sentiment = str(prediction).capitalize()

    return {
        "model": model_name,
        "prediction": str(prediction),
        "sentiment": sentiment
    }
