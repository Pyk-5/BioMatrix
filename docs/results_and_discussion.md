# Results and Discussion

Written by Parmida YK

## 1. Baseline Simulation

The baseline simulation was performed using
the following initial conditions:

- Initial biomass: 0.5 g/L
- Initial fructose: 25 g/L
- Initial cellulose: 0 g/L

| Parameter | Result |
|---|---:|
| Final biomass (g/L) | 4.312258 |
| Final cellulose (g/L) | 0.189779 |
| Fermentation time (h) | 19.837515 |
| Fructose conversion (%) | 100 |
| Cellulose yield (g/g) | 0.007591 |
| Productivity (g/(L·h)) | 0.009567 |

![Concentration Profiles](../results/concentration_profiles.png)

## 2. Fructose Sensitivity Analysis

Initial fructose concentrations between
20 and 30 g/L were investigated.

Increasing initial fructose concentration
resulted in a nonlinear increase in predicted
cellulose production and productivity.

This behavior is partly attributed to the
substrate-dependent sigmoid correction factor
in the modified product formation equation.

![Fructose Sensitivity](../results/fructose_sensitivity.png)

## 3. Biomass Sensitivity Analysis

Initial biomass concentrations between
0.1 and 1.0 g/L were investigated.

Increasing initial biomass reduced the time
required for substrate depletion but did not
change final cellulose production.

Dividing the product balance by the substrate
balance gives:

$$
\frac{dP}{dS}=
-\frac{\alpha f_s\mu+\beta}
{k_{11}\mu+k_{12}}
$$

The biomass concentration cancels from the
equation, explaining why final cellulose
production is independent of initial biomass
at fixed initial substrate and product
concentrations and complete substrate depletion.

![Biomass Sensitivity](../results/biomass_sensitivity.png)

## 4. Process Optimization

A two-dimensional grid search consisting
of 441 simulations was performed.

The objective was to maximize predicted
volumetric cellulose productivity.

| Parameter | Baseline | Best tested case |
|---|---:|---:|
| Initial biomass (g/L) | 0.50 | 1.00 |
| Initial fructose (g/L) | 25.00 | 30.00 |
| Final biomass (g/L) | 4.3123 | 5.9622 |
| Final cellulose (g/L) | 0.1898 | 1.3249 |
| Fermentation time (h) | 19.84 | 15.04 |
| Cellulose yield (g/g) | 0.007591 | 0.044162 |
| Productivity (g/(L·h)) | 0.009567 | 0.088087 |

The best tested conditions resulted in:

- 598% higher predicted cellulose production.
- 821% higher predicted volumetric productivity.
- 482% higher predicted cellulose yield.
- 24.2% shorter simulated fermentation time.

![Optimization Heatmap](../results/optimization_heatmap.png)

## 5. Limitations

The best tested conditions occurred at the
upper boundaries of the selected search ranges.

Therefore, a global optimum has not been
established.

The model does not explicitly consider:

- Oxygen transfer limitations
- Substrate inhibition of microbial growth
- Biomass inhibition
- Changes in pH
- Temperature variations
- Economic operating costs
- Cellulose production after substrate depletion

The selected operating ranges are exploratory.
Experimental validation remains necessary.

## 6. Conclusion

BioMatrix V1 demonstrates the integration of
chemical engineering material balances,
microbial kinetics, differential equations,
numerical simulation, sensitivity analysis,
and computational process optimization.

The results illustrate how mathematical
modeling can be used to investigate microbial
biomaterial production and identify potential
operating conditions for further investigation.

## 7. Future Development

- Comparison with experimental data
- Parameter estimation and uncertainty analysis
- Oxygen transfer and inhibition models
- Economic optimization
- Machine learning-assisted optimization
- Extension to other microbial biomaterials

## Reference

Rincon, Hoyos, and Candelo-Becerra (2024).

Dynamic Modeling of Bacterial Cellulose
Production Using Combined Substrate-
and Biomass-Dependent Kinetics.

https://doi.org/10.3390/computation12120239
