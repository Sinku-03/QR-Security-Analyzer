def calculate_risk(results, reputation=None):

    score = 0
    reasons = []

    # =========================================
    # URL HEURISTIC ANALYSIS
    # =========================================

    # No HTTPS
    if not results["https"]:
        score += 15
        reasons.append(
            "Website does not use HTTPS"
        )

    # Direct IP address
    if results["ip_address"]:
        score += 20
        reasons.append(
            "URL uses an IP address instead of a domain name"
        )

    # Long URL
    if results["long_url"]:
        score += 10
        reasons.append(
            "URL is unusually long"
        )

    # Suspicious keywords
    if results["suspicious_keywords"]:
        score += 10

        reasons.append(
            "Suspicious keywords detected: "
            + ", ".join(
                results["suspicious_keywords"]
            )
        )

    # URL shortener
    if results["url_shortener"]:
        score += 15

        reasons.append(
            "URL shortening service detected"
        )

    # @ symbol
    if results["at_symbol"]:
        score += 20

        reasons.append(
            "@ symbol detected in URL"
        )

    # Excessive subdomains
    if results["excessive_subdomains"]:
        score += 10

        reasons.append(
            "Excessive number of subdomains detected"
        )

    # Punycode
    if results["punycode"]:
        score += 20

        reasons.append(
            "Punycode domain detected"
        )

    # Suspicious port
    if results["suspicious_port"]:
        score += 15

        reasons.append(
            "Non-standard network port detected"
        )

    # Double slash
    if results["double_slash"]:
        score += 10

        reasons.append(
            "Unusual double slash detected in URL path"
        )


    # =========================================
    # VIRUSTOTAL REPUTATION
    # =========================================

    if reputation and reputation["available"]:

        malicious = reputation["malicious"]
        suspicious = reputation["suspicious"]

        # Strong signal
        if malicious >= 5:

            score += 60

            reasons.append(
                f"VirusTotal: {malicious} security engines "
                "flagged this URL as malicious"
            )

        elif malicious >= 1:

            score += 40

            reasons.append(
                f"VirusTotal: {malicious} security engine(s) "
                "flagged this URL as malicious"
            )

        # Suspicious engines
        if suspicious >= 3:

            score += 25

            reasons.append(
                f"VirusTotal: {suspicious} security engines "
                "marked this URL as suspicious"
            )

        elif suspicious >= 1:

            score += 15

            reasons.append(
                f"VirusTotal: {suspicious} security engine(s) "
                "marked this URL as suspicious"
            )


    # =========================================
    # LIMIT SCORE
    # =========================================

    score = min(score, 100)


    # =========================================
    # CLASSIFICATION
    # =========================================

    if score <= 20:

        risk_level = "LOW"

    elif score <= 50:

        risk_level = "MEDIUM"

    else:

        risk_level = "HIGH"


    return {
        "score": score,
        "risk_level": risk_level,
        "reasons": reasons
    }