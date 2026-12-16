"""
BioMatrix - Process Optimization
Written by Parmida YK ;P

Objective:
Maximize predicted bacterial cellulose
volumetric productivity.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from bioreactor import bioreactor

ROOT = Path(__file__).resolve().parents[1]

data = pd.read_csv(ROOT / "data/parameters.csv")
params = dict(zip(data["parameter"], data["value"]))


def substrate_depletion(t, y):
    return y[1]


substrate_depletion.terminal = True
substrate_depletion.direction = -1


# Decision variables

biomass_values = np.linspace(0.1, 1.0, 21)
fructose_values = np.linspace(20, 30, 21)

results = []

# Grid search

for X0 in biomass_values:

    for S0 in fructose_values:

        solution = solve_ivp(
            lambda t, y: bioreactor(t, y, params),
            (0, 100),
            [X0, S0, 0.0],
            method="RK45",
            events=substrate_depletion,
            rtol=1e-8,
            atol=1e-10
        )

        if not solution.success:
            raise RuntimeError(solution.message)

        if solution.status != 1:
            raise RuntimeError(
                "Substrate depletion not reached."
            )

        Xf, Sf, Pf = solution.y[:, -1]
        tf = solution.t[-1]

        productivity = Pf / tf
        cellulose_yield = Pf / (S0 - Sf)

        results.append({
            "Initial_biomass_g_L": X0,
            "Initial_fructose_g_L": S0,
            "Final_biomass_g_L": Xf,
            "Final_cellulose_g_L": Pf,
            "Time_h": tf,
            "Cellulose_yield_g_g": cellulose_yield,
            "Productivity_g_L_h": productivity
        })


# Store results

df = pd.DataFrame(results)

output = ROOT / "results"
output.mkdir(exist_ok=True)

df.to_csv(
    output / "optimization_results.csv",
    index=False
)


# Find the best tested operating conditions

best = df.loc[
    df["Productivity_g_L_h"].idxmax()
]

best.to_frame("Value").to_csv(
    output / "optimal_conditions.csv"
)

print("\nBIO MATRIX OPTIMIZATION")
print("Total simulations:", len(df))

print("\nBEST TESTED CONDITIONS")
print(best.to_string())


# Generate productivity heatmap

grid = df.pivot(
    index="Initial_biomass_g_L",
    columns="Initial_fructose_g_L",
    values="Productivity_g_L_h"
)

plt.figure(figsize=(10, 7))

plt.contourf(
    grid.columns,
    grid.index,
    grid.values,
    levels=25,
    cmap="viridis"
)

plt.colorbar(label="Productivity (g/(L·h))")

plt.scatter(
    best["Initial_fructose_g_L"],
    best["Initial_biomass_g_L"],
    color="red",
    marker="*",
    s=200,
    label="Best tested conditions"
)

plt.xlabel("Initial Fructose (g/L)")
plt.ylabel("Initial Biomass (g/L)")
plt.title("Bacterial Cellulose Productivity Optimization")
plt.legend()
plt.tight_layout()

plt.savefig(
    output / "optimization_heatmap.png",
    dpi=300
)

plt.close()

print("\nOptimization complete.")