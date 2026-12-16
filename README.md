# BioMatrix

Computational modeling and optimization of
microbial biomaterial production.

**Developer:** Parmida Yousefzadeh Konsestani  
**Version:** V1.0  
**Status:** Preliminary computational model

## Overview

BioMatrix is an independent computational
biotechnology project exploring the intersection
of chemical engineering, microbiology,
biomaterials, and scientific computing.

The first version focuses on modeling bacterial
cellulose production by Komagataeibacter xylinus
in a batch bioreactor.

## Motivation

BioMatrix started during my sophomore-year finals
with a simple question:

Why not combine everything I have learned in
chemical engineering and computational research
with my interests in microbiology and biomaterials?

## Methodology

The project integrates:

- Chemical engineering material balances
- Monod microbial growth kinetics
- Modified Luedeking-Piret kinetics
- Coupled nonlinear differential equations
- RK45 numerical integration
- Sensitivity analysis
- Computational process optimization

## Computational Workflow

```mermaid
flowchart TD
    A[Literature and Kinetic Parameters]
    --> B[Mathematical Model]
    B --> C[Numerical Simulation]
    C --> D[Performance Analysis]
    D --> E[Sensitivity Analysis]
    E --> F[Process Optimization]
    F --> G[Results and Discussion]
```

## Simulation Results

![Concentration Profiles](results/concentration_profiles.png)

## Sensitivity Analysis

### Initial Fructose Concentration

![Fructose Sensitivity](results/fructose_sensitivity.png)

### Initial Biomass Concentration

![Biomass Sensitivity](results/biomass_sensitivity.png)

## Process Optimization

A two-dimensional grid search was performed
across 441 simulated operating conditions.

![Optimization Heatmap](results/optimization_heatmap.png)

### Baseline vs. Best Tested Conditions

| Parameter | Baseline | Best tested |
|---|---:|---:|
| Initial biomass (g/L) | 0.50 | 1.00 |
| Initial fructose (g/L) | 25.00 | 30.00 |
| Final cellulose (g/L) | 0.1898 | 1.3249 |
| Fermentation time (h) | 19.84 | 15.04 |
| Cellulose yield (g/g) | 0.007591 | 0.044162 |
| Productivity (g/(L·h)) | 0.009567 | 0.088087 |

The best tested conditions resulted in approximately
9.2 times the predicted baseline productivity.

These are computational predictions, not
experimentally demonstrated improvements.

## Technologies

- Python
- NumPy
- SciPy
- Pandas
- Matplotlib
- Git and GitHub

## Repository Structure

```text
BioMatrix/
├── data/
├── docs/
├── notebooks/
├── references/
├── results/
├── src/
├── tests/
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/Pyk-5/BioMatrix.git
cd BioMatrix
pip install -r requirements.txt
```

## Running the Model

```bash
python src/simulation.py
python src/visualization.py
python src/performance.py
python src/sensitivity.py
python src/optimization.py
```

## Model Verification

```bash
python tests/test_model.py
```

## Documentation

- [Process Description](docs/process_description.md)
- [Mathematical Formulation](docs/model_formulation.md)
- [Results and Discussion](docs/results_and_discussion.md)

## Limitations

BioMatrix V1 is a preliminary computational
implementation based on published microbial
kinetics.

The model uses assumed initial conditions,
fixed kinetic parameters, and exploratory
optimization ranges.

Oxygen transfer, inhibition effects, economic
constraints, and post-substrate-depletion
cellulose production are not explicitly modeled.

The best tested conditions occur at the search
boundaries and do not establish a global optimum.

Experimental validation remains pending.

## Future Development

- Experimental data comparison
- Parameter estimation
- Uncertainty analysis
- Advanced microbial kinetics
- Oxygen transfer modeling
- Economic optimization
- Machine learning-assisted bioprocess design
- Extension to other microbial biomaterials

## Reference

Rincón, A., Hoyos, F. E., and
Candelo-Becerra, J. E. (2024).

Dynamic Modeling of Bacterial Cellulose
Production Using Combined Substrate-
and Biomass-Dependent Kinetics.

Computation, 12(12), 239.

https://doi.org/10.3390/computation12120239

## Author

Parmida Yousefzadeh Konsestani

Chemical Engineering Undergraduate  
Williams Honors College  
The University of Akron

Research interests: Computational biotechnology,
biomaterials, microbiology, and process optimization.
