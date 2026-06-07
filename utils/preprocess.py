import pandas as pd

# =========================
# LOAD & PREPROCESS DATA
# =========================

def load_and_preprocess_data():

    # LOAD DATASET
    data = pd.read_csv(
        "dataset.csv"
    )

    # HANDLE MISSING VALUES
    data = data.fillna(
        data.mean(
            numeric_only=True
        )
    )

    # REMOVE CUSTOMER ID
    processed_data = data.drop(
        "CONS_NO",
        axis=1
    )

    return data, processed_data


# =========================
# FEATURES & TARGET
# =========================

def get_features_and_target(data):

    X = data.drop(
        "FLAG",
        axis=1
    )

    y = data["FLAG"]

    return X, y