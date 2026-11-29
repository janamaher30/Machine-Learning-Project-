import joblib
from pathlib import Path
from .preprocessing import preprocess

MODEL_DIR = (
<<<<<<< HEAD
    Path(__file__).resolve().parents[1]
=======
    Path(__file__).resolve().parents[2]
>>>>>>> b54a7c9c289c815c4eb5fc04e9abac3185fb29f7
    / "Models"
    / "Numerical"
)

def load_models():
    """
    Load previously trained models and saved preprocessing artifacts.
    """

    models = {
        "linear_regression": joblib.load(
            MODEL_DIR / "linear_regression.pkl"
        ),
        "knn": joblib.load(
            MODEL_DIR / "knn_model.pkl"
        ),
        "scaler": joblib.load(
            MODEL_DIR / "scaler.pkl"
        ),
        "feature_columns": joblib.load(
            MODEL_DIR / "feature_columns.pkl"
        )
    }

    return models

def predict(input_data, model_name, models):
    """
    Generate a prediction using the selected trained model.
    """

    if model_name not in ["linear_regression", "knn"]:
        raise ValueError("Invalid model name.")

    processed_input = preprocess(
        input_data,
        models["scaler"],
        models["feature_columns"]
    )

    model = models[model_name]

    prediction = float(
        model.predict(processed_input)[0]
    )

    return {
        "model": model_name,
        "prediction": prediction
    }