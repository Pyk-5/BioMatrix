"""
BioMatrix - Sensitivity Analysis
Written by Parmida YK ;P

Description:
Investigate the effects of initial fructose
and biomass concentrations on bacterial
cellulose production.
"""

from pathlib import Path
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


def run_simulation(X0, S0):

    P0 = 0.0

    solution = solve_ivp(
        lambda t, y: bioreactor(t, y, params),
        (0, 100),
        [X0, S0, P0],
        method="RK45",
        events=substrate_depletion,
        rtol=1e-8,
        atol=1e-10
    )

    if not solution.success:
        raise RuntimeError(solution.message)

    Xf, Sf, Pf = solution.y[:, -1]
    tf = solution.t[-1]

    consumed = S0 - Sf

    return {
        "Initial_biomass_g_L": X0,
        "Initial_fructose_g_L": S0,
        "Final_biomass_g_L": Xf,
        "Final_cellulose_g_L": Pf,
        "Time_h": tf,
        "Conversion_percent": consumed / S0 * 100,
        "Cellulose_yield_g_g": Pf / consumed,
        "Productivity_g_L_h": Pf / tf,
        "Substrate_depleted": solution.status == 1
    }


# Study 1: Initial fructose concentration

fructose_values = [20, 22.5, 25, 27.5, 30]

fructose_results = pd.DataFrame([
    run_simulation(0.5, S0)
    for S0 in fructose_values
])


# Study 2: Initial biomass concentration

biomass_values = [0.1, 0.25, 0.5, 0.75, 1.0]

biomass_results = pd.DataFrame([
    run_simulation(X0, 25.0)
    for X0 in biomass_values
])


# Save numerical results

output = ROOT / "results"
output.mkdir(exist_ok=True)

fructose_results.to_csv(
    output / "fructose_sensitivity.csv",
    index=False
)

biomass_results.to_csv(
    output / "biomass_sensitivity.csv",
    index=False
)


# Generate sensitivity plots

studies = [
    (
        fructose_results,
        "Initial_fructose_g_L",
        "Initial Fructose (g/L)",
        "fructose"
    ),
    (
        biomass_results,
        "Initial_biomass_g_L",
        "Initial Biomass (g/L)",
        "biomass"
    )
]

metrics = [
    ("Final_cellulose_g_L", "Cellulose (g/L)"),
    ("Cellulose_yield_g_g", "Cellulose Yield (g/g)"),
    ("Productivity_g_L_h", "Productivity (g/(L·h))"),
    ("Time_h", "Simulation Time (h)")
]

for df, variable, xlabel, name in studies:

    fig, axes = plt.subplots(2, 2, figsize=(11, 8))

    for ax, (metric, ylabel) in zip(axes.flat, metrics):

        ax.plot(
            df[variable],
            df[metric],
            marker="o",
            linewidth=2
        )

        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        ax.grid(alpha=0.3)

    fig.suptitle(f"{name.capitalize()} Sensitivity Analysis")
    fig.tight_layout()

    fig.savefig(
        output / f"{name}_sensitivity.png",
        dpi=300
    )

    plt.close(fig)


print("\nFRUCTOSE SENSITIVITY")
print(fructose_results.to_string(index=False))

print("\nBIOMASS SENSITIVITY")
print(biomass_results.to_string(index=False))

print("\nSensitivity analysis complete.")
