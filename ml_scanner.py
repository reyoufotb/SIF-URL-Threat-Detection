
import joblib
from pathlib import Path
from functools import lru_cache


MODEL_PATH = (
    Path(__file__).parent / "phishing_model.joblib"
)


@lru_cache(maxsize=1)
def load_model():

    return joblib.load(MODEL_PATH)


def predict_phishing(url):

    model = load_model()

    probabilities = model.predict_proba([url])[0]

    phishing_index = list(model.classes_).index(1)

    probability = float(
        probabilities[phishing_index]
    )

    prediction = int(model.predict([url])[0])

    return {
        "prediction": (
            "Phishing" if prediction == 1
            else "Legitimate"
        ),
        "ml_score": round(probability * 100, 2)
    }
