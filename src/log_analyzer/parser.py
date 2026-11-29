import re
from pathlib import Path

import pandas as pd

LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] '
    r'"(?P<method>\S+) (?P<path>\S+) [^"]*" '
    r'(?P<status>\d{3}) (?P<size>\S+)'
)

COLUMNS = ["ip", "time", "method", "path", "status", "size"]


def parse_line(line: str) -> dict | None:
    """Transforme une ligne de log en dictionnaire, ou None si elle est invalide."""
    match = LOG_PATTERN.match(line)
    return match.groupdict() if match else None


def parse_file(path: str | Path) -> pd.DataFrame:
    """Lit un fichier de logs et renvoie un DataFrame."""
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            row = parse_line(line)
            if row:
                rows.append(row)

    if not rows:
        return pd.DataFrame(columns=COLUMNS)

    df = pd.DataFrame(rows)
    df["status"] = df["status"].astype(int)
    df["time"] = pd.to_datetime(df["time"], format="%d/%b/%Y:%H:%M:%S %z")
    return df


def top_ips(df: pd.DataFrame, n: int = 10) -> pd.Series:
    """Les n IP les plus actives."""
    return df["ip"].value_counts().head(n)
