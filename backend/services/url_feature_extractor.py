
import re
import ipaddress
from urllib.parse import urlparse


def extract_url_features(url):

    parsed_url = urlparse(url)

    hostname = parsed_url.netloc.lower()
    path = parsed_url.path

    # Remove www from hostname for analysis
    domain = hostname.split("@")[-1].split(":")[0]

    # Check whether URL uses an IP address
    try:
        ipaddress.ip_address(domain)
        has_ip = 1
    except ValueError:
        has_ip = 0

    features = {
        "url_length": len(url),
        "domain_length": len(domain),
        "path_length": len(path),
        "dot_count": url.count("."),
        "hyphen_count": url.count("-"),
        "at_count": url.count("@"),
        "question_count": url.count("?"),
        "equal_count": url.count("="),
        "https_used": 1 if parsed_url.scheme == "https" else 0,
        "has_ip": has_ip,
        "suspicious_words": len(re.findall(
            r"login|verify|update|secure|account|bank|password",
            url.lower()
        )),
        "subdomain_count": max(0, len(domain.split(".")) - 2)
    }

    return features
