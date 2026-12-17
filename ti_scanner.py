
import requests
from pathlib import Path
from datetime import datetime, timezone


FEED_URL = (
    "https://raw.githubusercontent.com/"
    "openphish/public_feed/refs/heads/main/feed.txt"
)

FEED_PATH = Path(__file__).parent / "openphish_feed.txt"


def update_feed():

    response = requests.get(
        FEED_URL,
        timeout=30
    )

    response.raise_for_status()

    urls = {
        line.strip()
        for line in response.text.splitlines()
        if line.startswith(("http://", "https://"))
    }

    if not urls:
        raise ValueError("Empty threat feed.")

    FEED_PATH.write_text(
        "\n".join(sorted(urls)),
        encoding="utf-8"
    )

    print(f"Loaded {len(urls)} threat records.")


def check_threat_intelligence(url):

    if not FEED_PATH.exists():

        return {
            "source": "OpenPhish",
            "status": "Unavailable"
        }

    known_threats = set(
        FEED_PATH.read_text(
            encoding="utf-8"
        ).splitlines()
    )

    last_download = datetime.fromtimestamp(
        FEED_PATH.stat().st_mtime,
        tz=timezone.utc
    ).isoformat()

    return {
        "source": "OpenPhish",
        "status": (
            "Listed" if url.strip() in known_threats
            else "Not Listed"
        ),
        "last_download": last_download
    }


if __name__ == "__main__":
    update_feed()
