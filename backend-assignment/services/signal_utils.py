import math
from urllib.parse import urlparse

MOCK_REPUTATION = {
    "malicious.com": "bad",
    "phish.net": "bad",
    "gmail.com": "good",
    "yahoo.com": "good"
}

def get_domain_reputation(domain: str) -> str:
    return MOCK_REPUTATION.get(domain, "unknown")

def calculate_entropy(urls: list[str]) -> float:
    if not urls:
        return 0.0
    combined = ''.join(urls)
    prob = [float(combined.count(c)) / len(combined) for c in dict.fromkeys(list(combined))]
    entropy = - sum([p * math.log2(p) for p in prob])
    return round(entropy, 2)


def is_spoofed(sender: str, links: list[str]) -> bool:
    sender_domain = sender.split("@")[-1]
    for link in links:
        domain = urlparse(link).netloc
        if domain and sender_domain not in domain:
            return True
    return False
