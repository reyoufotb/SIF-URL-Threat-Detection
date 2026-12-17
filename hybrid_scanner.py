
import json
import sys

from url_scanner import analyze_url
from ml_scanner import predict_phishing
from ti_scanner import check_threat_intelligence


def hybrid_scan(url):

    rules = analyze_url(url)

    try:

        ml = predict_phishing(url)

    except Exception:

        ml = {
            "prediction": "Unavailable",
            "ml_score": None
        }

    try:

        ti = check_threat_intelligence(url)

    except Exception:

        ti = {
            "source": "OpenPhish",
            "status": "Unavailable"
        }

    final_risk = rules["risk"]

    # Confirmed threat-list match

    if ti["status"] == "Listed":

        final_risk = "High"

    # Machine learning screening

    elif ml["ml_score"] is not None:

        if ml["ml_score"] >= 80:

            if final_risk == "Medium":

                final_risk = "High"

            elif final_risk == "Low":

                final_risk = "Medium"

    return {
        "domain": rules["domain"],
        "final_risk": final_risk,
        "heuristic_score": rules["score"],
        "heuristic_risk": rules["risk"],
        "indicators": rules["indicators"],
        "ml_prediction": ml["prediction"],
        "ml_score": ml["ml_score"],
        "ti_source": ti["source"],
        "ti_status": ti["status"],
        "ti_last_download": ti.get("last_download")
    }


if __name__ == "__main__":

    if len(sys.argv) != 2:

        print("Usage: python hybrid_scanner.py <URL>")

    else:

        result = hybrid_scan(sys.argv[1])

        print(json.dumps(result, indent=2))
