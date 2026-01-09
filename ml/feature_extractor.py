from ml.utils import *

def extract_features(url):
    return [
        url_length(url),
        count_dots(url),
        count_special_chars(url),
        has_https(url),
        has_ip(url),
        suspicious_words(url),
        subdomain_count(url)
    ]
