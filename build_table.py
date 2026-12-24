"""Download OpenF1 Monza data and build the merged lap-level dataset.

Usage: python build_table.py
Historical session 9157 (2023 Italian Grand Prix).
"""
from pathlib import Path
import requests
import pandas as pd
import numpy as np

SESSION_KEY = 9157
RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

def download(endpoint: str) -> pd.DataFrame:
    url = f"https://api.openf1.org/v1/{endpoint}"
    response = requests.get(url, params={"session_key": SESSION_KEY}, timeout=60)
    response.raise_for_status()
    payload = response.json()
    frame = pd.DataFrame(payload)
    frame.to_csv(RAW_DIR / f"monza_2023_{endpoint}.csv", index=False)
    return frame

L = download("laps")
S = download("stints")
W = download("weather")

L = L[L.lap_duration.notna()].copy()
rows = []
for _, r in L.iterrows():
    st = S[(S.driver_number == r.driver_number) & (S.lap_start <= r.lap_number) & (S.lap_end >= r.lap_number)]
    st = st.iloc[0] if len(st) else None
    rows.append((st.compound if st is not None else None,
                 st.lap_start if st is not None else np.nan,
                 st.tyre_age_at_start + r.lap_number - st.lap_start if st is not None else np.nan))
L["compound"], L["stint_start"], L["tyre_age"] = zip(*rows)
L = L.sort_values(["driver_number", "lap_number"]).reset_index(drop=True)

# The lap immediately before a driver's pit-out lap is marked as pit-in.
nxt = L.groupby("driver_number").is_pit_out_lap.shift(-1)
nxt_lap = L.groupby("driver_number").lap_number.shift(-1)
L["is_pit_in_lap"] = (nxt == True) & (nxt_lap == L.lap_number + 1)

# Match each lap to the nearest weather observation in time.
L["t"] = pd.to_datetime(L.date_start, utc=True, format="ISO8601")
W["t"] = pd.to_datetime(W.date, utc=True, format="ISO8601")
L = pd.merge_asof(
    L.sort_values("t"),
    W.sort_values("t")[["t", "track_temperature", "air_temperature", "humidity"]],
    on="t", direction="nearest"
)
L = L.sort_values(["driver_number", "lap_number"]).reset_index(drop=True)

columns = [
    "driver_number", "lap_number", "lap_duration", "is_pit_out_lap",
    "is_pit_in_lap", "compound", "stint_start", "tyre_age",
    "track_temperature", "air_temperature", "humidity"
]
out = Path("data/monza_laps.csv.gz")
out.parent.mkdir(parents=True, exist_ok=True)
L[columns].to_csv(out, index=False, compression="gzip")
print(L[columns].shape, "missing compound", L.compound.isna().sum(),
      "pit-out", L.is_pit_out_lap.sum(), "pit-in", L.is_pit_in_lap.sum())
