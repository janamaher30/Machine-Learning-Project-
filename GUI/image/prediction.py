import joblib
from pathlib import Path
import numpy as np
from .preprocessing import preprocess, preprocess_raw
MODEL_DIR = Path(__file__).resolve().parents[2] / "Models" / "Image"
MODEL_OPTIONS = {
    "color knn": ("color_knn", "Color KNN"),
    "knn": ("color_knn", "Color KNN"),
    "color logistic regression": ("color_lr", "Color Logistic Regression"),
    "logistic regression": ("color_lr", "Color Logistic Regression"),
    "color lr": ("color_lr", "Color Logistic Regression"),
    "lr": ("color_lr", "Color Logistic Regression"),
}
def load_models():
    models = {
        "color_knn": joblib.load(MODEL_DIR / "color_knn_model.pkl"),
        "color_lr": joblib.load(MODEL_DIR / "color_lr_model.pkl"),
        "scaler": joblib.load(MODEL_DIR / "color_scaler.pkl"),
        "class_names": joblib.load(MODEL_DIR / "class_names.pkl")
    }
    return models
def predict(image, model_name, models):
    """
    Predict the flower class.
    Args:
        image: Uploaded PIL Image.
        model_name: Selected image classification model.
        models: Dictionary containing loaded models.
    Returns:
        Dictionary containing model name and prediction.
    """
    # Select the requested model
    key = str(model_name).strip().lower()
    if key not in MODEL_OPTIONS:
        raise ValueError(
            f"Unknown model: {model_name}. "
            "Choose 'Color KNN' or 'Color Logistic Regression'."
        )
    model_key, display_name = MODEL_OPTIONS[key]
    model = models[model_key]
    # The KNN was trained on the raw histograms with the canberra distance,
    # the Logistic Regression on the scaled histograms.
    if model_key == "color_knn":
        features = preprocess_raw(image)
    else:
        features = preprocess(image, models["scaler"])
    predicted = model.predict(features)[0]
    class_names = models["class_names"]
    if isinstance(predicted, (int, np.integer)):
        flower_name = str(class_names[int(predicted)])
    else:
        flower_name = str(predicted)
    return {
        "model": display_name,
        "prediction": flower_name.capitalize()
    }
