import pandas as pd

from src.ingest import Source, _is_valid_url, load_and_clean
from src.features import extract_features, extract_host_features, extract_url_features


# ===== Ingest tests =====
def test_is_valid_url_accepts_normal_urls() -> None:
    assert _is_valid_url("http://example.com")
    assert _is_valid_url("example.com/path")


def test_is_valid_url_rejects_empty_and_malformed() -> None:
    assert not _is_valid_url("")
    assert not _is_valid_url(float("nan"))
    # malformed bracket sequences used to crash urlparse with ValueError
    assert not _is_valid_url("http://ex[ample.com]")


def test_load_and_clean_normalizes_labels_and_drops_invalid(tmp_path) -> None:
    raw = tmp_path / "raw.csv"
    raw.write_text("url,label\nexample.com,good\nbad-site.com,bad\n,bad\nexample.com,unknown\n")

    source = Source(
        name="test_source",
        url="unused",
        url_col="url",
        label_col="label",
        label_map={"good": "benign", "bad": "malicious"},
    )
    df = load_and_clean(source, raw)

    assert set(df["label"]) == {"benign", "malicious"}
    assert len(df) == 2
    assert (df["source"] == "test_source").all()


# ===== Feature extraction tests =====
def test_entropy_calculation() -> None:
    repetitive = extract_url_features("https://aaaa.com")
    varied = extract_url_features("https://abcd.com")
    assert repetitive is not None
    assert varied is not None
    # Preserve the feature formula used by the trained backend model.
    assert repetitive.domain_entropy < varied.domain_entropy < 0


def test_ip_address_detection() -> None:
    for host in ("192.168.1.1", "10.0.0.1", "[2001:db8::1]"):
        features = extract_url_features(f"http://{host}")
        assert features is not None and features.has_ip_address

    for host in ("example.com", "sub.example.com"):
        features = extract_url_features(f"http://{host}")
        assert features is not None and not features.has_ip_address


def test_tld_extraction() -> None:
    for url, expected in (
        ("https://example.com", "com"),
        ("https://sub.example.co.uk", "co.uk"),
        ("http://localhost", ""),
        ("https://192.168.1.1", ""),
    ):
        features = extract_url_features(url)
        assert features is not None and features.tld == expected


def test_extract_features_benign_url() -> None:
    url = "https://www.google.com/search?q=test"
    features = extract_url_features(url)
    assert features is not None
    assert features.has_https
    assert not features.has_http
    assert features.num_query_params == 1
    assert features.url_length == len(url)
    assert features.num_dots >= 1
    assert features.num_subdomains == 1


def test_extract_url_features_counts_query_params() -> None:
    features = extract_url_features("http://example.com:8080/path?q=value&lang=en")
    assert features is not None
    assert features.has_http
    assert features.num_query_params == 2
    assert features.query_length == len("q=value&lang=en")


def test_extract_host_features_preserves_short_domain() -> None:
    features = extract_host_features("https://bit.ly/abc123")
    assert features is not None
    assert features.second_level_domain == "bit"
    assert features.top_level_domain == "ly"
    assert features.subdomain_count == 0


def test_extract_features_handles_invalid_url() -> None:
    assert extract_url_features("") is None
    assert extract_host_features("") is None


def test_extract_features_normalization() -> None:
    uppercase = extract_url_features("HTTP://EXAMPLE.COM")
    lowercase = extract_url_features("http://example.com")
    assert uppercase is not None and lowercase is not None
    assert uppercase.has_http and lowercase.has_http
    assert uppercase.url_length == lowercase.url_length
    assert uppercase.num_dots == lowercase.num_dots
    assert uppercase.tld == lowercase.tld == "com"


def test_extract_features_preserves_index_and_invalid_rows() -> None:
    data = pd.DataFrame({"url": ["", "https://example.com", "https://bit.ly"]}, index=[7, 3, 7])
    result = extract_features(data)
    assert result.index.equals(data.index)
    assert result["url"].equals(data["url"])
    assert pd.isna(result.iloc[0]["url_length"])
    assert result["tld"].iloc[1:].tolist() == ["com", "ly"]
    assert result["second_level_domain"].iloc[1:].tolist() == ["example", "bit"]


def test_extract_features_keeps_columns_for_an_empty_batch() -> None:
    result = extract_features(pd.DataFrame({"url": []}))
    assert result.empty
    assert {"url", "has_ip_address", "second_level_domain"} <= set(result.columns)
