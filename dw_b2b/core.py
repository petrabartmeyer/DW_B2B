"""
Core functions for DW_B2B
"""
import pandas as pd

def compute_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute basic B2B KPIs from a sales DataFrame.
    """
    return df.groupby("client").sum()
