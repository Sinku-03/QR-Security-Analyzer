from urllib.parse import urlparse
import ipaddress


def is_url(text):
    try:
        parsed = urlparse(text)

        return (
            parsed.scheme in ["http", "https"]
            and bool(parsed.netloc)
        )

    except ValueError:
        return False


def analyze_url(url):

    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    results = {
        "url": url,
        "https": False,
        "ip_address": False,
        "long_url": False,
        "suspicious_keywords": [],
        "url_shortener": False,
        "at_symbol": False,
        "excessive_subdomains": False,
        "punycode": False,
        "suspicious_port": False,
        "double_slash": False
    }

    # 1. HTTPS check
    if parsed.scheme == "https":
        results["https"] = True

    # 2. IP address check
    try:
        ipaddress.ip_address(hostname)
        results["ip_address"] = True
    except ValueError:
        pass

    # 3. URL length
    if len(url) > 100:
        results["long_url"] = True

    # 4. Suspicious keywords
    suspicious_words = [
        "login",
        "verify",
        "verification",
        "account",
        "secure",
        "update",
        "banking",
        "password",
        "signin",
        "confirm",
        "wallet",
        "payment"
    ]

    url_lower = url.lower()

    for word in suspicious_words:
        if word in url_lower:
            results["suspicious_keywords"].append(word)

    # 5. URL shortener check
    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "goo.gl",
        "is.gd",
        "ow.ly"
    ]

    if hostname.lower() in shorteners:
        results["url_shortener"] = True

    # 6. @ symbol check
    if "@" in parsed.netloc:
        results["at_symbol"] = True

    # 7. Excessive subdomain check
    domain_parts = hostname.split(".")

    if len(domain_parts) > 4:
        results["excessive_subdomains"] = True

    # 8. Punycode check
    if "xn--" in hostname.lower():
        results["punycode"] = True

    # 9. Non-standard port check
    try:
        if parsed.port:
            if parsed.scheme == "http" and parsed.port != 80:
                results["suspicious_port"] = True

            elif parsed.scheme == "https" and parsed.port != 443:
                results["suspicious_port"] = True

    except ValueError:
        results["suspicious_port"] = True

    # 10. Double slash inside URL path
    if "//" in parsed.path:
        results["double_slash"] = True

    return results