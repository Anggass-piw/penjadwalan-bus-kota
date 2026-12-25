"""Ekspor jadwal bus ke CSV dan ringkasan operasi."""
from pathlib import Path
import pandas as pd
from headway_optimizer import load_inputs, compute_headways
from timetable_milp import solve_timetable

ROOT = Path(__file__).resolve().parents[1]


def build_schedule(hw=None, res=None):
    if hw is None:
        hw = compute_headways()
    if res is None:
        res = solve_timetable(hw=hw)
    per_hour = dict(zip(hw["hour"], hw["departures_per_hour"]))
    rows = []
    for bus_no, hours in res["assignment"].items():
        for h in hours:
            n = per_hour[h]
            for k in range(n):
                minutes = h * 60 + int(k * 60 / n)
                rows.append({"bus": f"BUS-{bus_no+1:02d}", "hour": h,
                             "departure": f"{minutes // 60:02d}:{minutes % 60:02d}"})
    return pd.DataFrame(rows).sort_values(["departure", "bus"]).reset_index(drop=True), res


def main():
    hw = compute_headways()
    df, res = build_schedule(hw)
    out = ROOT / "outputs/jadwal_bus.csv"
    out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)
    print("status MILP:", res["status"], "| bus dipakai:", res["buses_used"])
    print("total keberangkatan:", len(df), "| headway rata-rata (menit):", round(hw["headway_min"].mean(), 1))
    print("file:", out)
    return out


if __name__ == "__main__":
    main()
