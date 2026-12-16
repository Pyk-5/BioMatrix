"""BioMatrix - Numerical Bioreactor Simulation"""
"""Written by Parmida YK ;P"""


from pathlib import Path
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from bioreactor import bioreactor


# Project directory
ROOT = Path(__file__).resolve().parents[1]

# Load kinetic parameters
data = pd.read_csv(ROOT / "data/parameters.csv")

params = dict(zip(data["parameter"], data["value"]))


# Initial conditions
X0 = 0.5   # g/L, assumed for testing
S0 = 25.0  # g/L, published
P0 = 0.0   # g/L, assumed for testing

y0 = [X0, S0, P0]


# Simulation time (hours)
t_span = (0, 100)


# Stop when fructose is depleted
def substrate_depletion(t, y):
    return y[1]


substrate_depletion.terminal = True
substrate_depletion.direction = -1


# Solve the differential equations
solution = solve_ivp(
    fun=lambda t, y: bioreactor(t, y, params),
    t_span=t_span,
    y0=y0,
    method="RK45",
    events=substrate_depletion,
    dense_output=True,
    rtol=1e-8,
    atol=1e-10
)

if not solution.success:
    raise RuntimeError(solution.message)


# Extract numerical results
t = np.linspace(0, solution.t[-1], 501)
X, S, P = solution.sol(t)


# Store results
results = pd.DataFrame({
    "Time_h": t,
    "Biomass_g_L": X,
    "Fructose_g_L": S,
    "Cellulose_g_L": P
})

output = ROOT / "results"
output.mkdir(exist_ok=True)

results.to_csv(
    output / "simulation_results.csv",
    index=False
)


# Display final results
print("BioMatrix Simulation Complete")
print(f"Final time: {t[-1]:.2f} h")
print(f"Final biomass: {X[-1]:.4f} g/L")
print(f"Remaining fructose: {S[-1]:.4f} g/L")
print(f"Final cellulose: {P[-1]:.4f} g/L")
print("Results saved successfully.")
