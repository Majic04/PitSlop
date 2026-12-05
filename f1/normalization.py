import pandas as pd
df = pd.read_parquet("data/laps.parquet")

ORDRE = {"HYPERSOFT": 0, "ULTRASOFT": 1, "SUPERSOFT": 2, "SOFT": 3,
         "MEDIUM": 4, "HARD": 5, "SUPERHARD": 6}
NOMS = ["SOFT", "MEDIUM", "HARD"]

#normalization of tyre compounds: for each race, the 3 most used dry compounds are renamed to SOFT, MEDIUM and HARD
def relatif(g):
    seches = sorted(g["Compound"].dropna().unique(), key=lambda c: ORDRE.get(c, 99))
    seches = [c for c in seches if c in ORDRE]
    mapping = {c: NOMS[i] for i, c in enumerate(seches[:3])}
    return g["Compound"].map(mapping).fillna(g["Compound"])

for course, g in df[df["Annee"] == 2018].groupby("Course"):
    df.loc[g.index, "Compound"] = relatif(g)

df["Neutralise"] = df["TrackStatus"].astype(str).str.contains("[4567]")
print(df.info(), df.head())