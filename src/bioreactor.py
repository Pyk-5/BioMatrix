"""
BioMatrix - Batch Bioreactor Model
Written by Parmida YK ;P

Reference:
Rincon et al. (2024)
DOI: 10.3390/computation12120239
Model M0b, Equations 18 and 19
"""

from kinetics import monod
from scipy.special import expit


def bioreactor(t, y, params):
    """Calculate the concentration derivatives."""

    # State variables
    X, S, P = y

    # Kinetic parameters
    mu_max = params["mu_max"]
    Ks = params["Ks"]
    k11 = params["k11"]
    k12 = params["k12"]
    alpha = params["alpha"]
    beta = params["beta"]
    c1 = params["c1"]
    c2 = params["c2"]
    c3 = params["c3"]

    # Growth rate
    mu = monod(max(S, 0.0), mu_max, Ks)

    # Substrate-dependent correction factor
    fs = c3 * expit(c1 * (max(S, 0.0) - c2))

    # Material balance equations
    dXdt = mu * X
    dSdt = -(k11 * mu + k12) * X
    dPdt = (alpha * fs * mu + beta) * X

    return [dXdt, dSdt, dPdt]