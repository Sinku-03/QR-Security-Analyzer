import os
import base64
import requests

from dotenv import load_dotenv


load_dotenv()


VT_API_KEY = os.getenv("VT_API_KEY")

VT_BASE_URL = "https://www.virustotal.com/api/v3"


def get_url_id(url):
    """
    Convert URL to the unpadded Base64 URL identifier
    accepted by VirusTotal API v3.
    """

    encoded = base64.urlsafe_b64encode(
        url.encode()
    ).decode()

    return encoded.rstrip("=")


def check_url_reputation(url):

    results = {
        "available": False,
        "malicious": 0,
        "suspicious": 0,
        "harmless": 0,
        "undetected": 0,
        "timeout": 0,
        "error": None
    }


    if not VT_API_KEY:

        results["error"] = (
            "VirusTotal API key is not configured."
        )

        return results


    url_id = get_url_id(url)


    endpoint = (
        f"{VT_BASE_URL}/urls/{url_id}"
    )


    headers = {
        "x-apikey": VT_API_KEY
    }


    try:

        response = requests.get(
            endpoint,
            headers=headers,
            timeout=10
        )


        if response.status_code == 404:

            results["error"] = (
                "No existing VirusTotal report found."
            )

            return results


        if response.status_code == 401:

            results["error"] = (
                "VirusTotal API key is invalid."
            )

            return results


        if response.status_code == 429:

            results["error"] = (
                "VirusTotal API rate limit reached."
            )

            return results


        response.raise_for_status()


        data = response.json()


        stats = (
            data
            .get("data", {})
            .get("attributes", {})
            .get(
                "last_analysis_stats",
                {}
            )
        )


        results["available"] = True

        results["malicious"] = (
            stats.get("malicious", 0)
        )

        results["suspicious"] = (
            stats.get("suspicious", 0)
        )

        results["harmless"] = (
            stats.get("harmless", 0)
        )

        results["undetected"] = (
            stats.get("undetected", 0)
        )

        results["timeout"] = (
            stats.get("timeout", 0)
        )


    except requests.RequestException as error:

        results["error"] = (
            "Could not contact VirusTotal."
        )

        print(
            "VirusTotal request error:",
            error
        )


    return results