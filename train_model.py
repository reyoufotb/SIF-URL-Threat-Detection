
import pandas as pd
import json
import joblib
import tldextract

from pathlib import Path
from urllib.parse import urlsplit
from sklearn.model_selection import GroupShuffleSplit
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report


BASE_DIR = Path(__file__).parent

# Load dataset

print("Loading dataset...", flush=True)

df = pd.read_csv(
    BASE_DIR / "PhiUSIIL_Phishing_URL_Dataset.csv",
    usecols=["URL", "label"]
)

# Data preprocessing

df = df.dropna()
df = df.drop_duplicates(subset=["URL"])

df = df.sample(
    n=min(20000, len(df)),
    random_state=42
).reset_index(drop=True)

print(f"Dataset size: {len(df)} URLs")

X = df["URL"].astype(str)

# 1 = Phishing
# 0 = Legitimate

y = 1 - df["label"].astype(int)


# Domain-based grouping

extractor = tldextract.TLDExtract(
    suffix_list_urls=()
)


def domain_group(url):

    try:

        host = urlsplit(url).hostname or ""
        parts = extractor(host)

        return parts.domain + "." + parts.suffix

    except ValueError:

        return "invalid"


groups = X.map(domain_group)


# Training and testing split

splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.2,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups)
)

print(f"Training samples: {len(train_idx)}")
print(f"Testing samples: {len(test_idx)}")


# Machine Learning pipeline

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            analyzer="char",
            ngram_range=(3, 5),
            max_features=25000,
            min_df=2
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=300,
            class_weight="balanced",
            solver="liblinear"
        )
    )
])


# Model training

print("Training model...", flush=True)

model.fit(
    X.iloc[train_idx],
    y.iloc[train_idx]
)


# Model evaluation

predictions = model.predict(
    X.iloc[test_idx]
)

print("\nModel Evaluation Results:\n")

print(
    classification_report(
        y.iloc[test_idx],
        predictions,
        labels=[0, 1],
        target_names=["Legitimate", "Phishing"],
        zero_division=0
    )
)


# Save evaluation results

report = classification_report(
    y.iloc[test_idx],
    predictions,
    labels=[0, 1],
    target_names=["Legitimate", "Phishing"],
    output_dict=True,
    zero_division=0
)

with open(BASE_DIR / "ml_metrics.json", "w") as file:

    json.dump(report, file, indent=2)


# Save trained model

joblib.dump(
    model,
    BASE_DIR / "phishing_model.joblib"
)

print("Model saved successfully.")
