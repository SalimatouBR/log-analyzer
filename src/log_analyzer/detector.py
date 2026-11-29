import pandas as pd

SUSPICIOUS_PATHS = ("/wp-admin", "/.env", "/phpmyadmin", "/.git")


def detect_bruteforce(df: pd.DataFrame, threshold: int = 5) -> pd.Series:
    """IP avec au moins `threshold` échecs de connexion (401 sur /login)."""
    failed = df[(df["path"] == "/login") & (df["status"] == 401)]
    counts = failed["ip"].value_counts()
    return counts[counts >= threshold]


def detect_suspicious_paths(df: pd.DataFrame) -> pd.Series:
    """IP qui demandent des pages sensibles, avec le nombre de requêtes."""
    mask = df["path"].str.startswith(SUSPICIOUS_PATHS)
    return df[mask]["ip"].value_counts()
