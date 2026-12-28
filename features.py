"""Turn a URL string into numeric features."""
import math
import re
from collections import Counter

WORDS = ("login", "verify", "secure", "account", "update", "bank", "confirm",
         "signin", "paypal", "password", "free", "webscr")


def clean(url):
    """Drop scheme and www so training and prediction inputs look alike."""
    return re.sub(r"^(https?://)?(www\.)?", "", url.strip().lower())


def extract(url):
    u = clean(url)
    host, _, path = u.partition("/")
    n = max(len(u), 1)
    return {
        "url_length": len(u),
        "host_length": len(host),
        "path_length": len(path),
        "dots": u.count("."),
        "hyphens": u.count("-"),
        "slashes": u.count("/"),
        "at_signs": u.count("@"),
        "query_marks": u.count("?"),
        "equals": u.count("="),
        "percent": u.count("%"),
        "digit_ratio": sum(c.isdigit() for c in u) / n,
        "host_is_ip": int(bool(re.fullmatch(r"[\d.]+(:\d+)?", host))),
        "host_parts": host.count(".") + 1,
        "sensitive_words": sum(w in u for w in WORDS),
        "entropy": -sum(c / n * math.log2(c / n) for c in Counter(u).values()),
    }
