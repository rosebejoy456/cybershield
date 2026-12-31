
from urllib.parse import urlparse
import ipaddress
import re

def validate_url(url):

    if not isinstance(url, str) or not url.strip():
        return False, "URL is required."

    url = url.strip()

    if len(url) > 2048:
        return False, "URL is too long."

    try:
        parsed = urlparse(url)

        if parsed.scheme not in ["http", "https"]:
            return False, "Only HTTP and HTTPS URLs are allowed."

        if not parsed.hostname:
            return False, "Invalid URL: hostname is missing."

        if any(char.isspace() for char in url):
            return False, "URL must not contain spaces."

        if re.search(r"[\r\n]", url):
            return False, "Invalid URL characters."

        try:
            port = parsed.port
            if port is not None and not (1 <= port <= 65535):
                return False, "Invalid port number."
        except ValueError:
            return False, "Invalid port number."

        hostname = parsed.hostname

        try:
            ipaddress.ip_address(hostname)
        except ValueError:
            if "." not in hostname:
                return False, "Invalid hostname."

            if not re.fullmatch(
                r"[a-zA-Z0-9.-]+",
                hostname
            ):
                return False, "Invalid hostname."

        return True, "Valid URL."

    except Exception:
        return False, "Malformed URL."
