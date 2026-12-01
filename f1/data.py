from pathlib import Path
import pandas as pd
import fastf1

CACHE_DIR = Path(__file__).resolve().parent.parent / "data"
CACHE_DIR.mkdir(exist_ok=True)
fastf1.Cache.configure(cache_dir=str(CACHE_DIR))

#CHARGEMENT DES SESSIONS
sessions =[]
for annee in range(2018, 2026):
    calendrier = fastf1.get_event_schedule(annee, include_testing=False)
    for round in calendrier["RoundNumber"]:
        sessions.append(fastf1.get_session(annee, round, 'R'))
        sessions[-1].load(laps=True, telemetry=False, weather=True, messages=False)

#fastest = session.laps.pick_drivers("LEC").pick_fastest()
#telemetry = fastest.get_car_data().add_distance()
#print(telemetry[["Speed"]].mean(), telemetry[["Speed"]].max(), telemetry[["Speed"]].min(), telemetry[["Speed"]].std())