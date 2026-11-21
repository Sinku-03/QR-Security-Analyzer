from urllib.parse import urlparse

import dns.resolver
import tldextract


def analyze_domain(url):
    """
    Analyze basic characteristics of the domain contained in a URL.
    """

    parsed = urlparse(url)

    hostname = parsed.hostname or ""

    results = {
        "hostname": hostname,
        "domain": "",
        "subdomain": "",
        "suffix": "",
        "dns_resolves": False,
        "ip_addresses": [],
        "many_hyphens": False,
        "many_digits": False
    }

    if not hostname:
        return results

    # ---------------------------------
    # 1. EXTRACT DOMAIN COMPONENTS
    # ---------------------------------

    extracted = tldextract.extract(hostname)

    results["domain"] = extracted.domain
    results["subdomain"] = extracted.subdomain
    results["suffix"] = extracted.suffix

    # ---------------------------------
    # 2. DNS RESOLUTION
    # ---------------------------------

    try:

        answers = dns.resolver.resolve(
            hostname,
            "A",
            lifetime=3
        )

        results["dns_resolves"] = True

        results["ip_addresses"] = [
            answer.to_text()
            for answer in answers
        ]

    except Exception:
        results["dns_resolves"] = False

    # ---------------------------------
    # 3. HYPHEN CHECK
    # ---------------------------------

    if hostname.count("-") >= 3:
        results["many_hyphens"] = True

    # ---------------------------------
    # 4. DIGIT CHECK
    # ---------------------------------

    digit_count = sum(
        character.isdigit()
        for character in hostname
    )

    if digit_count >= 5:
        results["many_digits"] = True

    return results