
from utils.features import extract_features, calculate_entropy


def test_feature_count():
    features = extract_features("https://example.com")
    assert len(features) == 20


def test_https_detection():
    features = extract_features("https://example.com")
    assert features["uses_https"] == 1


def test_http_detection():
    features = extract_features("http://example.com")
    assert features["uses_https"] == 0


def test_ip_address_detection():
    features = extract_features("http://192.0.2.10")
    assert features["has_ip_address"] == 1


def test_normal_domain():
    features = extract_features("https://example.com")
    assert features["has_ip_address"] == 0


def test_suspicious_keywords():
    features = extract_features(
        "https://example.com/login/verify/account"
    )
    assert features["suspicious_word_count"] >= 3


def test_punycode_detection():
    features = extract_features(
        "https://xn--example.com"
    )
    assert features["has_punycode"] == 1


def test_missing_protocol():
    features = extract_features("example.com")
    assert features["uses_https"] == 1


def test_empty_entropy():
    assert calculate_entropy("") == 0.0


def test_url_length():
    url = "https://example.com"
    features = extract_features(url)
    assert features["url_length"] == len(url)


def test_query_detection():
    features = extract_features(
        "https://example.com?id=123"
    )
    assert features["query_length"] > 0


def test_entropy():
    assert calculate_entropy("abcdef") > 0
