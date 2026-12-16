# Mathematical Model Formulation

## 1. General Material Balance

$$
\text{Accumulation} =
\text{In} - \text{Out} +
\text{Generation} - \text{Consumption}
$$

For a constant-volume batch liquid phase:

$$
\frac{dC_i}{dt}=r_i
$$

## 2. Biomass Balance

$$
\frac{dX}{dt}=\mu X
$$

## 3. Product Balance

The Luedeking-Piret equation describes
bacterial cellulose production.

$$
\frac{dP}{dt}=\alpha\frac{dX}{dt}+\beta X
$$

Substituting the biomass balance:

$$
\frac{dP}{dt}=\alpha\mu X+\beta X
$$

## 4. Substrate Balance

$$
\frac{dS}{dt}=-\left(
\frac{1}{Y_{X/S}}\frac{dX}{dt}
+\frac{1}{Y_{P/S}}\frac{dP}{dt}
+m_sX
\right)
$$

Simplifying:

$$
\frac{dS}{dt}=-(k_{11}\mu+k_{12})X
$$

where:

$$
k_{11}=\frac{1}{Y_{X/S}}+
\frac{\alpha}{Y_{P/S}}
$$

$$
k_{12}=\frac{\beta}{Y_{P/S}}+m_s
$$

## 5. Model Nomenclature

| Symbol | Description | Unit |
|---|---|---|
| X | Biomass concentration | g/L |
| S | Fructose concentration | g/L |
| P | Cellulose concentration | g/L |
| t | Fermentation time | h |
| mu | Specific growth rate | 1/h |
| alpha | Growth-associated product coefficient | gP/gX |
| beta | Biomass-associated product coefficient | gP/(gX h) |
| Y_X/S | Biomass yield | gX/gS |
| Y_P/S | Product yield | gP/gS |
| m_s | Maintenance coefficient | gS/(gX h) |
| k11 | Combined growth-related coefficient | gS/gX |
| k12 | Combined biomass-related coefficient | gS/(gX h) |

## Reference

Rincón, Hoyos, and Candelo-Becerra (2024).
Dynamic Modeling of Bacterial Cellulose
Production Using Combined Substrate-
and Biomass-Dependent Kinetics.

Section 2.3, Equations 1-3.
https://doi.org/10.3390/computation12120239
## 6. Microbial Growth Kinetics

The initial BioMatrix model uses the Monod
equation to describe substrate-dependent
microbial growth.

$$
\mu=\mu_{\max}\frac{S}{K_s+S}
$$

| Parameter | Description | Unit |
|---|---|---|
| mu_max | Maximum specific growth rate | 1/h |
| Ks | Half-saturation constant | g/L |

## 7. Coupled System of Differential Equations

### Biomass

$$
\frac{dX}{dt}=\mu_{\max}\frac{S}{K_s+S}X
$$

### Substrate

$$
\frac{dS}{dt}=-\left(k_{11}\mu_{\max}
\frac{S}{K_s+S}+k_{12}\right)X
$$

### Product

$$
\frac{dP}{dt}=\left(\alpha\mu_{\max}
\frac{S}{K_s+S}+\beta\right)X
$$

## 8. Initial Conditions

$$
X(0)=X_0
$$

$$
S(0)=S_0
$$

$$
P(0)=P_0
$$

The initial fructose concentration is
25 g/L. The remaining initial conditions
and kinetic parameters will be obtained
from published literature.

## 9. Model Limitations

The Monod model is selected as an initial
baseline. Biomass inhibition, substrate
inhibition, and oxygen transfer are not
explicitly considered.

The simulation must terminate at substrate
depletion to avoid nonphysical negative
substrate concentrations.

Reference: Rincón et al. (2024),
Sections 2.3 and 2.4.
## 10. Degrees of Freedom Analysis

### Unknown Variables

- X(t): Biomass concentration
- S(t): Substrate concentration
- P(t): Product concentration
- mu(t): Specific growth rate

Total unknown functions: 4

### Independent Equations

- Biomass material balance
- Substrate material balance
- Product material balance
- Monod kinetic equation

Total equations: 4

$$
DOF=4-4=0
$$

The model is structurally specified when
all kinetic parameters are known.

Because the system contains three
first-order ordinary differential equations,
three initial conditions are also required:
X(0), S(0), and P(0).
