"""
Data Loading and Preprocessing Module
======================================
For the Donni & Matteazzi (2018) PSID dataset on household labor supply.

This module provides functions to load, clean, and prepare the CSV data
for OLS regression analysis of married couples' labor supply decisions.

Data Source:
    Donni, O., Matteazzi, E. (2018): Collective decisions, household production,
    and labor force participation. Journal of Applied Econometrics, 33(7), 1064-1080.
    https://doi.org/10.15456/jae.2022327.0707637372
"""

import pandas as pd
import numpy as np
from pathlib import Path


VARIABLE_DESCRIPTIONS = {
    "HHID": "Household identifier",
    "AGE_M": "Man's age in years (divided by 10)",
    "AGE_F": "Woman's age in years (divided by 10)",
    "NOT_WHITE_M": "Man's nonwhite dummy",
    "NOT_WHITE_F": "Woman's nonwhite dummy",
    "HISP_M": "Man's hispanic dummy",
    "HISP_F": "Woman's hispanic dummy",
    "YEARS_EDUC_M": "Man's education in years",
    "YEARS_EDUC_F": "Woman's education in years",
    "REGION2": "Region: North Central",
    "REGION3": "Region: South",
    "REGION4": "Region: West",
    "TD_M": "Man's yearly domestic working hours (divided by 1000)",
    "TD_F": "Woman's yearly domestic working hours (divided by 1000)",
    "NCHILD0_6": "Number of children aged 0-6",
    "SEX_RATIO": "Men/(Men+Women) by state and age category (×1000)",
    "nchild7_18": "Number of children aged 7-18",
    "LM_m": "Man's yearly market working hours (divided by 1000)",
    "LM_f": "Woman's yearly market working hours (divided by 1000)",
    "lnwm_1hat": "Fitted value of log man's wage",
    "std_lnwm_1res": "Std error of log man's wage residuals",
    "std_lnwf_1res": "Std error of log woman's wage residuals",
    "corrwmwf": "Correlation of log wage errors",
    "netexp2_hat": "Net expenditure (total expenditure − labor earnings)",
    "TL_m": "LM_m + TD_M (total hours for man)",
    "TL_f": "LM_f + TD_F (total hours for woman)",
}

MEN_MODEL_VARS = [
    "AGE_M", "YEARS_EDUC_M", "TD_F", "NCHILD0_6",
    "nchild7_18", "SEX_RATIO", "lnwm_1hat"
]

WOMEN_MODEL_VARS = [
    "AGE_F", "YEARS_EDUC_F", "TD_M", "NCHILD0_6",
    "nchild7_18", "SEX_RATIO", "lnwm_1hat"
]

DEP_VAR_MEN = "LM_m"
DEP_VAR_WOMEN = "LM_f"


def load_data(data_path="data/psid3_jae.csv"):
    """
    Load the PSID household survey dataset.

    Returns
    -------
    pd.DataFrame with 2099 observations and 26 variables.
    """
    df = pd.read_csv(data_path)
    return df


def get_summary_stats(df):
    """
    Generate descriptive statistics for the analysis variables.

    Parameters
    ----------
    df : pd.DataFrame
        Raw PSID dataset.

    Returns
    -------
    pd.DataFrame
        Descriptive statistics table.
    """
    key_vars = list(set(MEN_MODEL_VARS + WOMEN_MODEL_VARS + [DEP_VAR_MEN, DEP_VAR_WOMEN]))
    # Add demographic variables too
    demo_vars = ["AGE_M", "AGE_F", "YEARS_EDUC_M", "YEARS_EDUC_F",
                 "TD_M", "TD_F", "LM_m", "LM_f", "NCHILD0_6", "nchild7_18",
                 "SEX_RATIO", "lnwm_1hat"]

    stats = df[demo_vars].describe().T
    stats["median"] = df[demo_vars].median()
    stats = stats[["count", "mean", "std", "min", "25%", "median", "75%", "max"]]
    return stats.round(4)
