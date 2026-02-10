import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
FILTERED_DIR = os.path.join(BASE_DIR, "data", "filtered")

CANDIDATE_CODE_COLS = [
    "COM",
    "CODCOM",
    "CODGEO",
    "codgeo",
    "code_commune",
    "depcom"
]

MARSEILLE_PREFIX = "132"


def detect_code_column(df: pd.DataFrame) -> str | None:
    for col in df.columns:
        if col in CANDIDATE_CODE_COLS:
            return col
    return None


def filter_file_for_marseille(csv_path: str):
    filename = os.path.basename(csv_path)
    print(f"\n[filter] Traitement : {filename}")

    try:
        df = pd.read_csv(csv_path)
    except Exception:
        df = pd.read_csv(csv_path, sep=";")

    print(f"  - lignes avant filtre : {len(df)}")

    code_col = detect_code_column(df)

    if not code_col:
        print(f"  ⚠️  Aucune colonne de code territoire détectée → fichier COPIÉ sans filtre.")
        out_path = os.path.join(FILTERED_DIR, filename)
        df.to_csv(out_path, index=False)
        return

    df[code_col] = df[code_col].astype(str)
    df_mrs = df[df[code_col].str.startswith(MARSEILLE_PREFIX)].copy()

    print(f"  - lignes après filtre Marseille : {len(df_mrs)}")

    out_path = os.path.join(FILTERED_DIR, filename)
    df_mrs.to_csv(out_path, index=False)

    print(f"  ✅ fichier filtré créé : {out_path}")


def run_filter_marseille():
    print("\n===== FILTRAGE GENERIQUE MARSEILLE =====\n")

    os.makedirs(FILTERED_DIR, exist_ok=True)

    csv_files = [
        f for f in os.listdir(RAW_DIR)
        if f.lower().endswith(".csv")
    ]

    if not csv_files:
        print("❌ Aucun CSV trouvé dans data/raw/")
        return

    for csv_file in csv_files:
        full_path = os.path.join(RAW_DIR, csv_file)
        filter_file_for_marseille(full_path)

    print("\n===== FILTRAGE TERMINÉ =====")
    print(f"Tous les fichiers filtrés sont dans : {FILTERED_DIR}\n")


if __name__ == "__main__":
    run_filter_marseille()
