from url_analyzer import analyze_url
from risk_engine import calculate_risk


test_cases = [

    {
        "name": "Normal HTTPS URL",
        "url": "https://www.google.com",
        "expected": "LOW"
    },

    {
        "name": "HTTP URL",
        "url": "http://example.com",
        "expected": "LOW"
    },

    {
        "name": "IP Address + Login",
        "url": "http://192.0.2.10/login",
        "expected": "MEDIUM"
    },

    {
        "name": "URL Shortener",
        "url": "https://bit.ly/example",
        "expected": "LOW"
    },

    {
        "name": "Multiple Suspicious Features",
        "url": (
            "http://login.verify.account."
            "security.example.com:8080/"
            "account//verify"
        ),
        "expected": "HIGH"
    },

    {
        "name": "Punycode Domain",
        "url": "http://xn--example-test.com/login",
        "expected": "MEDIUM"
    },

    {
        "name": "Long Suspicious URL",
        "url": (
            "http://example.com/"
            "account/verify/login/update/"
            + "a" * 120
        ),
        "expected": "MEDIUM"
    }

]


passed = 0
failed = 0


print("\nQR SECURITY ANALYZER")
print("SECURITY ENGINE TESTS")
print("=" * 70)


for number, test in enumerate(
    test_cases,
    start=1
):

    analysis = analyze_url(
        test["url"]
    )

    # No live reputation data here.
    risk = calculate_risk(
        analysis,
        reputation=None
    )

    actual = risk["risk_level"]

    if actual == test["expected"]:
        status = "PASS"
        passed += 1

    else:
        status = "FAIL"
        failed += 1


    print(
        f"\nTEST {number}: "
        f"{test['name']}"
    )

    print(
        "URL:",
        test["url"]
    )

    print(
        "Expected:",
        test["expected"]
    )

    print(
        "Actual:",
        actual
    )

    print(
        "Score:",
        str(risk["score"]) + "/100"
    )

    print(
        "Status:",
        status
    )

    print("Reasons:")

    if risk["reasons"]:

        for reason in risk["reasons"]:
            print(
                " -",
                reason
            )

    else:

        print(
            " - No suspicious indicators"
        )


print("\n" + "=" * 70)

print(
    "TOTAL:",
    len(test_cases)
)

print(
    "PASSED:",
    passed
)

print(
    "FAILED:",
    failed
)

print(
    "PASS RATE:",
    f"{passed / len(test_cases) * 100:.1f}%"
)