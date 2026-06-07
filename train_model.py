import joblib

from sklearn.model_selection import train_test_split

from sklearn.ensemble import (
    RandomForestClassifier,
    IsolationForest
)

from sklearn.metrics import (

    accuracy_score,
    classification_report,
    confusion_matrix

)

from utils.preprocess import (

    load_and_preprocess_data,
    get_features_and_target

)

# =========================
# LOAD DATA
# =========================

original_data, data = load_and_preprocess_data()

# =========================
# FEATURES & TARGET
# =========================

X, y = get_features_and_target(
    data
)

# =========================
# SPLIT DATA
# =========================

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,
    test_size=0.2,
    random_state=42

)

# =========================
# RANDOM FOREST MODEL
# =========================

model = RandomForestClassifier(

    n_estimators=100,
    random_state=42

)

model.fit(

    X_train,
    y_train

)

# =========================
# SAVE MAIN MODEL
# =========================

joblib.dump(

    model,
    "models/model.pkl"

)

# =========================
# ANOMALY DETECTION MODEL
# =========================

anomaly_model = IsolationForest(

    contamination=0.1,
    random_state=42

)

anomaly_model.fit(
    X_train
)

# =========================
# SAVE ANOMALY MODEL
# =========================

joblib.dump(

    anomaly_model,
    "models/anomaly_model.pkl"

)

# =========================
# PREDICTIONS
# =========================

y_pred = model.predict(
    X_test
)

# =========================
# ACCURACY
# =========================

accuracy = accuracy_score(

    y_test,
    y_pred

)

# =========================
# RESULTS
# =========================

print("\n========================")
print("MODEL ACCURACY")
print("========================")

print(
    f"Accuracy: {accuracy * 100:.2f}%"
)

print("\n========================")
print("CLASSIFICATION REPORT")
print("========================")

print(
    classification_report(
        y_test,
        y_pred
    )
)

print("\n========================")
print("CONFUSION MATRIX")
print("========================")

print(
    confusion_matrix(
        y_test,
        y_pred
    )
)

print("\n========================")
print("ANOMALY DETECTION")
print("========================")

print(
    "✅ Isolation Forest Model Trained"
)

print("\n✅ Main Model Saved Successfully")
print("✅ Anomaly Model Saved Successfully")