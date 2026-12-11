
import json
import joblib
import pandas as pd
from pathlib import Path

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)
from urllib.parse import urlparse
from utils.features import extract_features


BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "phishing_urls.csv"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)

print("Loading dataset...")

df = pd.read_csv(
    DATA_PATH,
    usecols=["URL", "label"]
)

df = df.dropna(subset=["URL", "label"])
df = df[df["label"].isin([0, 1])]
df = df.drop_duplicates(subset=["URL"])

print("Total URLs:", len(df))

print("Extracting URL features...")

X = pd.DataFrame([
    extract_features(url)
    for url in df["URL"]
])

y = df["label"].astype(int)

# Group URLs by hostname to reduce data leakage
groups = df["URL"].apply(
    lambda url: urlparse(
        url if "://" in url else "https://" + url
    ).hostname or url
)

print("Splitting dataset...")

splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups)
)

X_train = X.iloc[train_idx]
X_test = X.iloc[test_idx]

y_train = y.iloc[train_idx]
y_test = y.iloc[test_idx]

print("Training Random Forest model...")

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=20,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced"
)

model.fit(X_train, y_train)

print("Evaluating model...")

predictions = model.predict(X_test)

metrics = {
    "accuracy": float(
        accuracy_score(y_test, predictions)
    ),
    "precision": float(
        precision_score(
            y_test, predictions,
            pos_label=0, zero_division=0
        )
    ),
    "recall": float(
        recall_score(
            y_test, predictions,
            pos_label=0, zero_division=0
        )
    ),
    "f1_score": float(
        f1_score(
            y_test, predictions,
            pos_label=0, zero_division=0
        )
    ),
    "total_urls": len(df),
    "training_samples": len(X_train),
    "testing_samples": len(X_test),
    "confusion_matrix": confusion_matrix(
        y_test, predictions, labels=[0, 1]
    ).tolist()
}

print("\nMODEL PERFORMANCE")
print("-" * 40)

print(f"Accuracy: {metrics['accuracy']:.2%}")
print(f"Precision: {metrics['precision']:.2%}")
print(f"Recall: {metrics['recall']:.2%}")
print(f"F1 Score: {metrics['f1_score']:.2%}")

print("\nClassification Report:")

print(classification_report(
    y_test,
    predictions,
    labels=[0, 1],
    target_names=["Phishing", "Legitimate"],
    zero_division=0
))

joblib.dump(
    model,
    MODEL_DIR / "phishing_model.pkl"
)

with open(
    MODEL_DIR / "metrics.json", "w"
) as file:
    json.dump(metrics, file, indent=4)

with open(
    MODEL_DIR / "feature_names.json", "w"
) as file:
    json.dump(list(X.columns), file, indent=4)

print("\nModel saved successfully!")
print("PhishGuard AI training completed!")
