
from pathlib import Path

import joblib
import numpy as np
from PIL import Image


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

SCALER_PATH = PROJECT_ROOT / "Models" / "Image" / "color_scaler.pkl"


def load_color_scaler():
    """Load the scaler fitted during notebook training."""

    if not SCALER_PATH.exists():
        raise FileNotFoundError(
            f"Color scaler not found: {SCALER_PATH}\n"
            "Please check the saved scaler location."
        )

    return joblib.load(SCALER_PATH)


def extract_color_histogram(image):
    """
    Extract RGB color histogram.
    32 bins for each channel = 96 features.
    """

    image_array = np.asarray(image, dtype=np.float32) / 255.0

    hist_features = []

    # R, G, B channel order
    for channel in range(3):
        hist, _ = np.histogram(
            image_array[:, :, channel],
            bins=32,
            range=(0, 1)
        )

        hist = hist / hist.sum()
        hist_features.extend(hist)

    return np.array(hist_features, dtype=np.float64)


def preprocess(image_input):
    """
    Prepare an uploaded image for the trained color models.

    Returns:
        Processed features with shape (1, 96), after scaling.
    """

    if image_input is None:
        raise ValueError("Please upload an image.")

    # Accept an image path or an already opened PIL image
    if isinstance(image_input, Image.Image):
        image = image_input.copy()
    else:
        image = Image.open(image_input)

    # Convert to RGB
    image = image.convert("RGB")

    # Resize to 64 x 64
    image = image.resize((64, 64))

    # Extract 96 histogram features
    features = extract_color_histogram(image)

    # Reshape for the scaler
    features = features.reshape(1, 96)

    # Load the saved scaler
    scaler = load_color_scaler()

    # Apply the previously fitted scaler only
    processed_features = scaler.transform(features)

    return processed_features
