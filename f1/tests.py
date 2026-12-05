import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_parquet("data/laps.parquet")

plt.figure()

ham = df[(df["Driver"] == "HAM") & (df["Annee"] == 2019) & (df["Course"] == "Australian Grand Prix")]
couleurs = {"SOFT": "red", "MEDIUM": "gold", "HARD": "grey", "INTERMEDIATE": "green", "WET": "blue"}

for stint, g in ham.groupby("Stint"):
    gomme = g["Compound"].iloc[0]
    plt.plot(g["LapNumber"], g["LapTime"].dt.total_seconds(),
             color=couleurs.get(gomme, "black"), label=f"Relais {int(stint)} : {gomme}")

plt.xlabel("Tour"); plt.ylabel("Temps au tour (s)"); plt.legend(); plt.show()