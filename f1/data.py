import time
from pathlib import Path
import fastf1
import pandas as pd
from fastf1.exceptions import RateLimitExceededError

CACHE_DIR = Path(__file__).resolve().parent.parent / "data"
CACHE_DIR.mkdir(exist_ok=True)
fastf1.Cache.configure(cache_dir=str(CACHE_DIR))
fastf1.Cache.offline_mode(True)  # cache complet : aucun appel réseau

colonnes = ["Driver", "Team", "LapNumber", "LapTime", "Stint", "Compound",
            "TyreLife", "FreshTyre", "Position", "PitInTime", "PitOutTime",
            "Sector1Time", "Sector2Time", "Sector3Time", "TrackStatus"]

def avec_pause(fonction):
    """Réessaie après une heure si la limite de 500 requêtes/h est atteinte."""
    while True:
        try:
            return fonction()
        except RateLimitExceededError:
            print("Limite atteinte, pause d'une heure...")
            time.sleep(3600)

def charger(annee, manche):
    session = fastf1.get_session(annee, manche, "R")
    session.load(laps=True, telemetry=False, weather=True, messages=False)
    return session.laps[colonnes].copy(), session.event["EventName"]

morceaux = []
for annee in range(2018, 2026):
    calendrier = avec_pause(lambda: fastf1.get_event_schedule(annee, include_testing=False))
    for manche in calendrier["RoundNumber"]:
        try:
            tours, nom = avec_pause(lambda: charger(annee, manche))
        except Exception as e:
            print(f"Ignoré : {annee} manche {manche} ({e})")
            continue
        tours["Annee"] = annee
        tours["Course"] = nom
        tours["Arret"] = tours["PitInTime"].notna()
        morceaux.append(tours)

df = pd.concat(morceaux, ignore_index=True)
df.to_parquet(CACHE_DIR / "laps.parquet")
print(df.shape)