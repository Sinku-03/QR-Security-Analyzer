from url_analyzer import is_url, analyze_url
from domain_analyzer import analyze_domain
from reputation_analyzer import check_url_reputation
from risk_engine import calculate_risk


def analyze_qr_content(content):
    """
    Perform the complete security analysis
    for content extracted from a QR code.
    """

    content = str(content).strip()

    # Empty QR content
    if not content:
        return {
            "content": "",
            "is_url": False,
            "error": "QR code contained no data."
        }

    # QR contains text, Wi-Fi details, etc.
    if not is_url(content):
        return {
            "content": content,
            "is_url": False
        }

    # ---------------------------------
    # URL ANALYSIS
    # ---------------------------------

    url_analysis = analyze_url(content)

    # ---------------------------------
    # DOMAIN ANALYSIS
    # ---------------------------------

    domain_analysis = analyze_domain(content)

    # ---------------------------------
    # THREAT REPUTATION
    # ---------------------------------

    reputation = check_url_reputation(content)

    # ---------------------------------
    # RISK CALCULATION
    # ---------------------------------

    risk = calculate_risk(
        url_analysis,
        reputation
    )

    # ---------------------------------
    # FINAL RESULT
    # ---------------------------------

    return {
        "content": content,
        "is_url": True,
        "analysis": url_analysis,
        "domain_analysis": domain_analysis,
        "reputation": reputation,
        "risk": risk
    }