"""Optimasi headway per jam berdasarkan permintaan penumpang koridor."""
import json
import math
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load_inputs():
    demand = pd.read_csv(ROOT / "data/corridor_demand.csv")
    specs = json.loads((ROOT / "data/fleet_specs.json").read_text())
    return demand, specs


def compute_headways(demand=None, specs=None):
    if demand is None or specs is None:
        demand, specs = load_inputs()
    rows = []
    for _, r in demand.iterrows():
        buses_needed = max(1, math.ceil(float(r["passengers"]) / (specs["capacity"] * specs["load_factor"])))
        headway = float(np.clip(60.0 / buses_needed, specs["min_headway_min"], specs["max_headway_min"]))
        departures = max(1, int(round(60.0 / headway)))
        rows.append({"hour": int(r["hour"]), "passengers": int(r["passengers"]),
                     "trips_needed": buses_needed, "departures_per_hour": departures,
                     "headway_min": round(60.0 / departures, 1)})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = compute_headways()
    print(df.to_string(index=False))
    print("total perjalanan per hari:", int(df["departures_per_hour"].sum()))
