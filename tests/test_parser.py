from log_analyzer.parser import parse_file, parse_line, top_ips


def test_parse_line_valide():
    line = '192.168.1.10 - - [29/Nov/2026:10:15:32 +0100] "GET /index.html HTTP/1.1" 200 1024'
    result = parse_line(line)
    assert result["ip"] == "192.168.1.10"
    assert result["status"] == "200"
    assert result["path"] == "/index.html"


def test_parse_line_invalide():
    assert parse_line("ceci n'est pas un log") is None


def test_parse_file_et_top_ips():
    df = parse_file("data/sample.log")
    assert len(df) == 7
    assert top_ips(df).index[0] == "203.0.113.5"
