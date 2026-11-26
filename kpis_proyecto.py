import numpy as np
import pandas as pd


def kpi_proyecto(df: pd.DataFrame) -> float:
    """Camino 1: tasa de aceptación de préstamo personal (sumar primero, dividir después, en %)."""
    if len(df) == 0:
        return 0.0
    aceptados = float(df["Personal Loan"].sum())
    total = float(len(df))
    return (aceptados / total) * 100.0


def kpi_camino_2(df: pd.DataFrame) -> float:
    """Camino 2 independiente: promedio directo de la variable binaria multiplicado por 100."""
    if len(df.index) == 0:
        return 0.0
    return float(df["Personal Loan"].mean() * 100.0)


def diferencia_pct(valor: float, base: float) -> float:
    if base == 0 or np.isnan(base):
        return 0.0
    return (valor / base - 1.0) * 100.0
