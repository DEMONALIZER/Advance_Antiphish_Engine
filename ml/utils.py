import re
from urllib.parse import urlparse

def url_length(url):
    return len(url)

def count_dots(url):
    return url.count('.')

def count_special_chars(url):
    return sum(1 for c in url if c in ['@', '-', '_', '?', '=', '%'])

def has_https(url):
    return 1 if url.startswith("https") else 0

def has_ip(url):
    return 1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0

def suspicious_words(url):
    keywords = ['login', 'verify', 'secure', 'bank', 'update', 'free']
    return sum(1 for k in keywords if k in url.lower())

def subdomain_count(url):
    try:
        return urlparse(url).netloc.count('.')
    except:
        return 0
