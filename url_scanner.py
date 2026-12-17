
import json
import sys
import ipaddress
from urllib.parse import urlsplit, parse_qs
from saudi_domains import check_impersonation


def analyze_url(url):

    url = url.strip()

    if not url or len(url) > 2000:
        raise ValueError("Invalid URL length.")

    if any(c.isspace() or ord(c) < 32 for c in url) or "\\" in url:
        raise ValueError("Invalid URL characters.")

    parsed = urlsplit(url)
    host = parsed.hostname

    if parsed.scheme not in ["http", "https"] or not host:
        raise ValueError("Enter a valid HTTP or HTTPS URL.")

    host = host.lower().rstrip(".")

    score = 0
    indicators = []

    def add_indicator(points, reason):
        nonlocal score
        score += points
        indicators.append(reason)

    # Protocol analysis

    if parsed.scheme == "http":
        add_indicator(
            15,
            "Unencrypted HTTP connection"
        )

    # Misleading URL structure

    if parsed.username is not None:
        add_indicator(
            35,
            "Misleading user information in URL"
        )

    # IP address detection

    try:
        ipaddress.ip_address(host)

        add_indicator(
            30,
            "IP address used instead of a domain"
        )

    except ValueError:
        pass

    # Internationalized domains

    if "xn--" in host or any(ord(c) > 127 for c in host):

        add_indicator(
            20,
            "Internationalized domain requires review"
        )

    # Saudi organization impersonation

    for points, reason in check_impersonation(host):

        add_indicator(points, reason)

    # Suspicious keywords

    keywords = [
        "login", "verify", "password",
        "urgent", "secure", "update",
        "payment", "refund"
    ]

    content = (
        parsed.path + "?" + parsed.query
    ).lower()

    if any(word in content for word in keywords):

        add_indicator(
            15,
            "Account-related keywords detected"
        )

    # Redirect parameters

    redirect_keys = [
        "redirect", "redirect_url",
        "next", "return", "return_url", "url"
    ]

    parameters = parse_qs(parsed.query)

    if any(
        key.lower() in redirect_keys
        for key in parameters
    ):

        add_indicator(
            20,
            "Possible redirect parameter"
        )

    # URL length

    if len(url) > 150:

        add_indicator(
            10,
            "Unusually long URL"
        )

    # Risk classification

    score = min(score, 100)

    if score >= 60:

        risk = "High"

        recommendation = (
            "Avoid opening the link until verified."
        )

    elif score >= 20:

        risk = "Medium"

        recommendation = (
            "Review the destination carefully."
        )

    else:

        risk = "Low"

        recommendation = (
            "No strong indicators found. "
            "Safety is not verified."
        )

    return {
        "domain": host,
        "score": score,
        "risk": risk,
        "indicators": indicators,
        "recommendation": recommendation
    }


# Command-line interface

if __name__ == "__main__":

    if len(sys.argv) != 2:

        print("Usage: python url_scanner.py <URL>")
        sys.exit(1)

    try:

        result = analyze_url(sys.argv[1])

        print(json.dumps(result, indent=2))

    except ValueError as error:

        print(str(error))
