import pandas as pd

df = pd.read_csv("/data/raw/insee_communes_marseille.csv", sep=";")

print("Colonnes initiales :", df.columns.tolist())
print("Nombre de lignes avant filtre :", len(df))

df_mrs = df[df["COM"] == "13055"]

print("Lignes après filtre Marseille :", len(df_mrs))