from log_analyzer.detector import detect_bruteforce, detect_suspicious_paths
from log_analyzer.parser import parse_file


def test_detect_bruteforce():
    df = parse_file("data/sample.log")
    result = detect_bruteforce(df, threshold=2)
    assert list(result.index) == ["203.0.113.5"]
    assert result["203.0.113.5"] == 2


def test_detect_suspicious_paths():
    df = parse_file("data/sample.log")
    result = detect_suspicious_paths(df)
    assert list(result.index) == ["203.0.113.5"]
    assert result["203.0.113.5"] == 2
