import argparse

from log_analyzer.detector import detect_bruteforce, detect_suspicious_paths
from log_analyzer.parser import parse_file, top_ips


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyse un fichier de logs de serveur web."
    )
    parser.add_argument("logfile", help="chemin du fichier de logs")
    parser.add_argument(
        "--threshold",
        type=int,
        default=5,
        help="nombre d'échecs de connexion avant alerte (défaut : 5)",
    )
    args = parser.parse_args()

    df = parse_file(args.logfile)
    print(f"{len(df)} requêtes analysées\n")

    print("Top des IP les plus actives :")
    print(top_ips(df).to_string(), "\n")

    print(f"Alertes brute force (au moins {args.threshold} échecs) :")
    bruteforce = detect_bruteforce(df, args.threshold)
    print(bruteforce.to_string() if not bruteforce.empty else "aucune", "\n")

    print("Alertes pages sensibles :")
    paths = detect_suspicious_paths(df)
    print(paths.to_string() if not paths.empty else "aucune")


if __name__ == "__main__":
    main()
