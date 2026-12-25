"""Penugasan bus ke blok jam dengan MILP (PuLP) untuk meminimalkan jumlah bus operasi."""
import math
from pathlib import Path
import pulp
from headway_optimizer import load_inputs, compute_headways

ROOT = Path(__file__).resolve().parents[1]


def solve_timetable(specs=None, hw=None):
    if specs is None:
        _, specs = load_inputs()
    if hw is None:
        hw = compute_headways()
    hours = hw["hour"].tolist()
    F = int(specs["fleet_size"])
    needed = dict(zip(hw["hour"], hw["trips_needed"]))
    prob = pulp.LpProblem("jadwal_bus", pulp.LpMinimize)
    x = {(h, b): pulp.LpVariable(f"x_{h}_{b}", cat="Binary") for h in hours for b in range(F)}
    y = {b: pulp.LpVariable(f"y_{b}", cat="Binary") for b in range(F)}
    prob += pulp.lpSum(y[b] for b in range(F))
    for h in hours:
        prob += pulp.lpSum(x[h, b] for b in range(F)) >= needed[h]
    for b in range(F):
        for h in hours:
            prob += x[h, b] <= y[b]
        prob += pulp.lpSum(x[h, b] for h in hours) <= specs["max_hours_per_bus"]
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    assign = {b: sorted(h for h in hours if pulp.value(x[h, b]) > 0.5) for b in range(F)}
    assign = {b: hs for b, hs in assign.items() if hs}
    return {"status": pulp.LpStatus[prob.status], "buses_used": len(assign), "assignment": assign,
            "total_buses": F}


if __name__ == "__main__":
    res = solve_timetable()
    print("status:", res["status"], "| bus dipakai:", res["buses_used"], "dari", res["total_buses"])
    for b, hs in res["assignment"].items():
        print(f"  bus {b+1}: jam aktif {hs}")
