from url_analyzer import analyze_url
from risk_engine import calculate_risk


url = "https://example.com"

analysis = analyze_url(url)


reputation_tests = [

    {
        "name": "No reputation detections",

        "reputation": {
            "available": True,
            "malicious": 0,
            "suspicious": 0
        }
    },

    {
        "name": "One malicious detection",

        "reputation": {
            "available": True,
            "malicious": 1,
            "suspicious": 0
        }
    },

    {
        "name": "Multiple malicious detections",

        "reputation": {
            "available": True,
            "malicious": 8,
            "suspicious": 2
        }
    },

    {
        "name": "Multiple suspicious detections",

        "reputation": {
            "available": True,
            "malicious": 0,
            "suspicious": 4
        }
    }

]


for test in reputation_tests:

    risk = calculate_risk(
        analysis,
        test["reputation"]
    )

    print("\n" + "=" * 60)

    print(
        "TEST:",
        test["name"]
    )

    print(
        "Malicious:",
        test["reputation"]["malicious"]
    )

    print(
        "Suspicious:",
        test["reputation"]["suspicious"]
    )

    print(
        "Risk Score:",
        str(risk["score"]) + "/100"
    )

    print(
        "Risk Level:",
        risk["risk_level"]
    )

    print("Reasons:")

    for reason in risk["reasons"]:
        print(
            "-",
            reason
        )