"""BioMatrix - Process Performance Analysis"""
"""Written by Parmida YK ;P"""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

data = pd.read_csv(
    ROOT / "results/simulation_results.csv"
)

# Initial conditions
X0 = data["Biomass_g_L"].iloc[0]
S0 = data["Fructose_g_L"].iloc[0]
P0 = data["Cellulose_g_L"].iloc[0]
t0 = data["Time_h"].iloc[0]

# Final conditions
Xf = data["Biomass_g_L"].iloc[-1]
Sf = data["Fructose_g_L"].iloc[-1]
Pf = data["Cellulose_g_L"].iloc[-1]
tf = data["Time_h"].iloc[-1]

# Performance calculations
conversion = (S0 - Sf) / S0 * 100
cellulose_yield = (Pf - P0) / (S0 - Sf)
biomass_yield = (Xf - X0) / (S0 - Sf)
productivity = (Pf - P0) / (tf - t0)
growth_ratio = Xf / X0

# Store performance metrics
metrics = pd.DataFrame({
    "Metric": [
        "Substrate conversion",
        "Cellulose yield",
        "Biomass yield",
        "Volumetric productivity",
        "Biomass growth ratio"
    ],
    "Value": [
        conversion,
        cellulose_yield,
        biomass_yield,
        productivity,
        growth_ratio
    ],
    "Unit": [
        "%",
        "g/g",
        "g/g",
        "g/(L·h)",
        "dimensionless"
    ]
})

metrics.to_csv(
    ROOT / "results/performance_metrics.csv",
    index=False
)

print(metrics.to_string(index=False))
