# Log Analyzer

![CI](https://github.com/SalimatouBR/log-analyzer/actions/workflows/ci.yml/badge.svg)

Outil en Python qui analyse des logs de serveur web (format nginx/Apache) :
statistiques de trafic et détection d'activités suspectes.

## Fonctionnalités

- Lecture et nettoyage des logs avec pandas
- Classement des IP les plus actives
- Détection de brute force (échecs de connexion répétés sur `/login`)
- Détection de scans de pages sensibles (`/wp-admin`, `/.env`, ...)
- Tests automatisés avec pytest

## Installation

Python 3.10 ou plus est nécessaire.

    git clone https://github.com/SalimatouBR/log-analyzer.git
    cd log-analyzer
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Utilisation

    PYTHONPATH=src python3 -m log_analyzer data/sample.log --threshold 2

L'option `--threshold` fixe le nombre d'échecs de connexion avant alerte
(5 par défaut).

## Tests

    pytest

## Structure du projet

    src/log_analyzer/
        parser.py      lecture et découpage des logs
        detector.py    règles de détection
        __main__.py    commande en ligne
    tests/             tests unitaires
    data/sample.log    fichier de logs d'exemple (données fictives)

## Pistes d'évolution

- Stockage des alertes dans une base de données
- Dashboard Streamlit
- Pipeline d'intégration continue et conteneurisation Docker
- Détection d'anomalies par machine learning

## Architecture

```mermaid
flowchart LR
    A[Fichier de logs] --> B[Parser]
    B --> C[DataFrame pandas]
    C --> D[Détecteur]
    D --> E[Rapport d'alertes]
```

## Aperçu

![Aperçu](docs/apercu.png)
