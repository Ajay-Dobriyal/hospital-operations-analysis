from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main():
    rng = np.random.default_rng(83)
    n = 1500
    department = rng.choice(["Emergency", "Surgery", "Medicine", "Pediatrics", "Cardiology"], n, p=[.34, .16, .24, .12, .14])
    hour = rng.integers(0, 24, n)
    acuity = rng.choice(["Routine", "Urgent", "High"], n, p=[.55, .33, .12])
    base_wait = pd.Series(department).map({"Emergency": 48, "Surgery": 24, "Medicine": 32, "Pediatrics": 27, "Cardiology": 30}).to_numpy()
    peak = np.where((hour >= 10) & (hour <= 18), 18, 0)
    acuity_adj = pd.Series(acuity).map({"Routine": 8, "Urgent": -4, "High": -14}).to_numpy()
    wait = np.maximum(0, rng.normal(base_wait + peak + acuity_adj, 18, n))
    los = np.maximum(.5, rng.gamma(2.4, 3.2, n) + (department == "Surgery") * 8 + (acuity == "High") * 4)
    df = pd.DataFrame({"department": department, "arrival_hour": hour, "acuity": acuity, "wait_minutes": wait.round(1), "length_of_stay_hours": los.round(1)})
    dept = df.groupby("department", as_index=False).agg(encounters=("wait_minutes", "size"), avg_wait_minutes=("wait_minutes", "mean"), median_wait_minutes=("wait_minutes", "median"), avg_los_hours=("length_of_stay_hours", "mean"))
    hourly = df.groupby("arrival_hour", as_index=False).agg(encounters=("wait_minutes", "size"), avg_wait_minutes=("wait_minutes", "mean"))
    OUT.mkdir(exist_ok=True)
    dept.to_csv(OUT / "department_flow_summary.csv", index=False)
    hourly.to_csv(OUT / "arrival_hour_summary.csv", index=False)
    ax = dept.sort_values("avg_wait_minutes").plot.barh(x="department", y="avg_wait_minutes", legend=False, title="Average wait by department (synthetic)", color="#e15759")
    ax.set_xlabel("Minutes")
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "wait_by_department.png", dpi=150)
    plt.close(ax.figure)
    print(dept.to_string(index=False))


if __name__ == "__main__":
    main()
