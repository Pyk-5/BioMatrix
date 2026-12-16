"""Microbial growth kinetics for BioMatrix."""
"Written by Parmida YK"


def monod(S, mu_max, Ks):
    """Calculate the specific microbial growth rate using the Monod equation.

    Parameters
    ----------
    S : float
        Substrate concentration (g/L).
    mu_max : float
        Maximum specific growth rate (1/h).
    Ks : float
        Half-saturation constant (g/L).

    Returns
    -------
    float
        Specific growth rate (1/h).
    """

    if S < 0 or mu_max < 0 or Ks <= 0:
        raise ValueError("Invalid kinetic parameters.")

    return mu_max * S / (Ks + S)


if __name__ == "__main__":
    S = 25.0
    mu_max = 0.45646
    Ks = 45.7344

    mu = monod(S, mu_max, Ks)

    print(f"Substrate concentration: {S} g/L")
    print(f"Specific growth rate: {mu:.6f} 1/h")
