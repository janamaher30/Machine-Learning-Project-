
import pandas as pd


def preprocess(input_data, scaler, feature_columns):
    """
    Prepare user input using the previously fitted scaler.
    No fitting or training is performed here.
    """

    if not isinstance(input_data, dict):
        raise TypeError("Input data must be a dictionary.")

    missing_columns = [
        column for column in feature_columns
        if column not in input_data
    ]

    if missing_columns:
        raise ValueError(f"Missing features: {missing_columns}")
    input_df = pd.DataFrame(
        [[input_data[column] for column in feature_columns]],
        columns=feature_columns
    )
    input_df = input_df.apply(pd.to_numeric, errors="raise")
    if input_df.isnull().values.any():
        raise ValueError("Input values cannot be empty.")

    if not all(
        pd.Series(input_df[column]).map(
            lambda value: float("-inf") < value < float("inf")
        ).all()
        for column in feature_columns
    ):
        raise ValueError("Input values must be finite numbers.")
    scaled_data = scaler.transform(input_df)

    return pd.DataFrame(
        scaled_data,
        columns=feature_columns
    )