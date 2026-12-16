"""BioMatrix - Scientific Visualization"""
"""Written by Parmida YK ;P"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]

# Import simulation results
data = pd.read_csv(
    ROOT / "results/simulation_results.csv"
)

t = data["Time_h"]
X = data["Biomass_g_L"]
S = data["Fructose_g_L"]
P = data["Cellulose_g_L"]

# Create concentration profiles
profiles = [
    (X, "Biomass", "green", "biomass"),
    (S, "Fructose", "blue", "fructose"),
    (P, "Cellulose", "red", "cellulose")
]

for concentration, name, color, filename in profiles:

    plt.figure(figsize=(8, 5))

    plt.plot(t, concentration,
             color=color, linewidth=2)

    plt.xlabel("Time (h)")
    plt.ylabel("Concentration (g/L)")
    plt.title(f"{name} Concentration vs. Time")
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        ROOT / f"results/{filename}.png",
        dpi=300
    )

    plt.close()

# Combined concentration profile
plt.figure(figsize=(9, 6))

plt.plot(t, X, label="Biomass", color="green")
plt.plot(t, S, label="Fructose", color="blue")
plt.plot(t, P, label="Cellulose", color="red")

plt.xlabel("Time (h)")
plt.ylabel("Concentration (g/L)")
plt.title("Batch Bioreactor Concentration Profiles")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    ROOT / "results/concentration_profiles.png",
    dpi=300
)

plt.close()

print("All figures saved successfully.")
