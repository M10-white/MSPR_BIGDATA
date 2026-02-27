import os
import pandas as pd

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(__file__)
        )
    )
)

EXTRACTION_DIR = os.path.join(BASE_DIR, "etl", "extraction")
FILTERED_DIR = os.path.join(BASE_DIR, "data", "filtered")

CANDIDATE_CODE_COLS = [
    "COM",
    "CODCOM",
    "CODGEO",
    "codgeo",
    "code_commune",
    "depcom",
    "DEPCOM",
    "GEO"
]

MARSEILLE_PREFIX = "132"

IGNORE_FILES = [
    "elections_legislatives_2024_tour1_marseille.csv",
    "elections_legislatives_2024_tour2_marseille.csv"
]

def detect_code_column(df: pd.DataFrame) -> str | None:
    """Trouve automatiquement la colonne contenant le code géographique."""
    for col in df.columns:
        if col in CANDIDATE_CODE_COLS:
            return col
    return None


def filter_file_for_marseille(csv_path: str):
    filename = os.path.basename(csv_path)
    print(f"\n[filter] Traitement : {filename}")

    if filename in IGNORE_FILES:
        print("  ℹ️  Fichier élections détecté → COPIE sans filtre (normal).")
        df = pd.read_csv(csv_path, sep=";")
        out_path = os.path.join(FILTERED_DIR, filename)
        df.to_csv(out_path, index=False)
        print(f"  ✅ Copié dans : {out_path}")
        return

    try:
        df = pd.read_csv(csv_path, sep=";", low_memory=False)
    except Exception:
        df = pd.read_csv(csv_path, low_memory=False)

    print(f"  - lignes avant filtre : {len(df)}")

    code_col = detect_code_column(df)

    if not code_col:
        print("  ⚠️  Aucune colonne géographique détectée → COPIE sans filtre.")
        out_path = os.path.join(FILTERED_DIR, filename)
        df.to_csv(out_path, index=False)
        return

    print(f"  ✔️ Colonne géographique détectée : {code_col}")

    df[code_col] = df[code_col].astype(str)

    df_mrs = df[df[code_col].str.startswith(MARSEILLE_PREFIX)].copy()

    print(f"  - lignes après filtre Marseille : {len(df_mrs)}")

    out_path = os.path.join(FILTERED_DIR, filename)
    df_mrs.to_csv(out_path, index=False)

    print(f"  ✅ fichier filtré créé : {out_path}")


def run_filter_marseille():
    print("\n===== FILTRAGE GENERIQUE MARSEILLE (ROBUSTE) =====\n")

    os.makedirs(FILTERED_DIR, exist_ok=True)

    csv_files = [
        f for f in os.listdir(EXTRACTION_DIR)
        if f.lower().endswith(".csv")
    ]

    for csv_file in csv_files:
        full_path = os.path.join(EXTRACTION_DIR, csv_file)
        filter_file_for_marseille(full_path)

    print("\n===== FILTRAGE TERMINÉ =====")
    print(f"Tous les fichiers filtrés sont dans : {FILTERED_DIR}\n")


if __name__ == "__main__":
    run_filter_marseille()
