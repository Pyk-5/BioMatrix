# Process Description

## 1. Research Objective

BioMatrix aims to develop a computational model
of bacterial cellulose production in a batch
stirred-tank bioreactor.

The model will predict:

- Bacterial biomass concentration (X)
- Fructose concentration (S)
- Bacterial cellulose concentration (P)

The initial model will integrate material
balances, microbial growth kinetics, and
ordinary differential equations.

## 2. Project Scope

The initial project focuses on computational
modeling rather than physical experimentation.

The model will be implemented in Python and
compared with published experimental data.

## 3. Scientific Reference

Rincón et al. (2024).
Dynamic Modeling of Bacterial Cellulose
Production Using Combined Substrate- and
Biomass-Dependent Kinetics.

DOI: 10.3390/computation12120239
## 4. System Definition and Basis

### System
Batch stirred-tank bioreactor (R-101).

### Basis
One fermentation batch, using a 1 L
concentration calculation basis.

### Process Components
- Microorganism: Komagataeibacter xylinus
- Substrate: Fructose
- Product: Bacterial cellulose
- Oxygen source: Air
- Operation: Unsteady-state batch process

## 5. Experimental Operating Conditions

| Parameter | Value |
|---|---|
| Reactor capacity | 3 L |
| Temperature | 30°C |
| Initial pH | 4.5 |
| Initial fructose | 25 g/L |
| Corn steep solid | 35 g/L |
| Ammonium sulfate | 3.3 g/L |
| Agitation rate | 500 and 700 rpm |
| Aeration rate | 1 vvm |

Source: Rincón et al. (2024), Section 2.1.

Note: Reactor capacity and liquid working
volume are not necessarily equal.
The 1 L calculation basis is a modeling choice.
## 6. Process Flow Diagram

```mermaid
flowchart LR
    S1["1: Culture medium"] --> R101
    S2["2: Bacterial inoculum"] --> R101
    S3["3: Air"] --> R101
    R101["R-101: Batch Bioreactor"]
    R101 --> S4["4: Off-gas"]
    R101 --> S5["5: Final harvest"]
```

### Process Description

The culture medium and bacterial inoculum
are introduced at the beginning of the batch.

Air is supplied during fermentation to
support aerobic microbial activity.

Bacteria consume fructose, grow, and
produce bacterial cellulose.

The fermentation broth is harvested at
the end of the batch.

### Modeling Boundary

The initial mathematical model considers
biomass, fructose, and bacterial cellulose
concentrations within the bioreactor.

Gas-phase balances and oxygen transfer
are excluded from the initial model.
