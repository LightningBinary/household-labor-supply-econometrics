# Household Labor Supply: Collective Decisions, Domestic Production, and Market Work

[![Jupyter Notebook](https://img.shields.io/badge/Notebook-📓-orange)](notebooks/household_labor_supply.ipynb)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![PSID Data](https://img.shields.io/badge/Data-PSID%202009-success)]()

> **Examining how married couples allocate time between market labor and domestic production using PSID household survey data.**

---

## Overview

This project investigates the determinants of **market labor supply** for married men and women using the **2009 wave of the Panel Study of Income Dynamics (PSID)**. We estimate separate OLS regression models for 2,099 couples that reveal markedly different drivers for each gender.

### Key Findings

| Finding | Men | Women |
|---------|:---:|:-----:|
| **Young children reduce labor supply** | ❌ No effect | ✅ −0.330*** (large effect) |
| **Spousal domestic work increases own market work** | ✅ +0.045* (modest) | ✅ +0.258*** (strong) |
| **Higher spousal wage** | ✅ +0.184* (increase) | ✅ −0.179* (decrease) |
| **Education increases labor supply** | ❌ Not significant | ✅ +0.071*** |
| **Model R²** | 1.8% | 12.1% |

> **Core insight:** Men and women respond to the same household factors in fundamentally different ways. Children create a large labor supply penalty for women but not men. Spousal domestic labor substitution and income effects are also highly gender-asymmetric.

---

## Project Structure

```
household-labor-supply/
├── data/                          # PSID survey dataset
│   ├── psid3_jae.csv              #   2,099 households, 26 variables
│   ├── readme.dm.txt              #   Variable definitions
│   └── citation.txt               #   Data source
├── notebooks/
│   └── household_labor_supply.ipynb  #  Complete analysis notebook
├── src/
│   └── load_data.py               #  Data loading module
├── figures/                       # Generated visualizations
│   ├── lm_distribution.png
│   ├── td_distribution.png
│   ├── children_impact.png
│   ├── correlation_matrix.png
│   ├── coefficient_comparison.png
│   ├── spousal_hours_scatter.png
│   └── residual_diagnostics.png
├── requirements.txt
├── .gitignore
└── README.md
```

## Methodology

### Model Specification

Separate OLS models for men and women:

$$LM_i = \beta_0 + \beta_1 AGE_i + \beta_2 YEARSEDUC_i + \beta_3 NCHILD0_6 + \beta_4 nchild_{7-18} + \beta_5 TD_{spouse} + \beta_6 \ln w_{spouse} + \beta_7 SEXRATIO + \varepsilon_i$$

- **Dependent variable:** $LM$ — yearly market working hours (thousands)
- **Key regressors:** Age, education, children (0-6 and 7-18), spousal domestic hours, spousal log wage, sex ratio
- **Estimation:** OLS with HC3 robust standard errors

### Hypotheses

1. **Children burden falls on women:** Young children ($NCHILD0\_6$) negatively affect women's labor supply more than men's
2. **Income effect of spousal wage:** Higher spousal wage reduces an individual's market labor supply
3. **Domestic labor substitution:** Greater spousal domestic hours enable the other spouse to work more in the market

---

## Results

### Coefficient Comparison

![Coefficient Comparison](figures/coefficient_comparison.png)

### Key Relationships

| Men's Market Work vs Wife's Domestic Hours | Women's Market Work vs Husband's Domestic Hours |
|:---:|:---:|
| ![Men](figures/spousal_hours_scatter.png) |

### Children's Impact on Labor Supply

![Children Impact](figures/children_impact.png)

---

## Getting Started

```bash
pip install -r requirements.txt
cd notebooks
jupyter notebook household_labor_supply.ipynb
```

### Dependencies
- `pandas`, `numpy` — data manipulation
- `statsmodels` — OLS regression with robust SEs
- `matplotlib`, `seaborn` — visualization
- `scipy` — statistical tests

---

## References

**Main Reference:** Donni, O., & Matteazzi, E. (2018). Collective Decisions, Household Production, and Labor Force Participation. *Journal of Applied Econometrics*, 33(7), 1064-1080.

**Data Source:** [DOI: 10.15456/jae.2022327.0707637372](https://doi.org/10.15456/jae.2022327.0707637372)

**Additional:** Blau & Kahn (2005), Petrongolo (2014)

---

*Completed for STAT 5200 — Econometrics, University of Pennsylvania.*
