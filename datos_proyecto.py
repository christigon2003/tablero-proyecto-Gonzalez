import numpy as np
import pandas as pd


def limpiar_proyecto(df_crudo: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    df = df_crudo.copy()  # Regla 1: trabajar sobre una copia para preservar el DataFrame original
    filas_0 = len(df)
    df = df.drop_duplicates()  # Regla 2: eliminar filas exactamente duplicadas
    filas_1 = len(df)
    df = df.drop(columns=[c for c in ["ID", "ZIP Code"] if c in df.columns])  # Regla 3: retirar columnas identificadoras (ID y ZIP Code)
    df["Income"] = df["Income"].replace([np.inf, -np.inf], np.nan)  # Regla 4: reemplazar valores infinitos en Income por NaN
    df = df.dropna(subset=["Income", "Personal Loan", "Education", "Family"])  # Regla 5: descartar registros con valores nulos en variables críticas
    filas_2 = len(df)
    df = df[(df["Age"] >= 18) & (df["Age"] <= 100)]  # Regla 6: conservar clientes con edad válida entre 18 y 100 años
    df = df[(df["Experience"] >= 0) & (df["CCAvg"] >= 0)]  # Regla 7: eliminar registros con experiencia laboral o gasto en tarjeta negativos
    filas_3 = len(df)
    df["Personal Loan"] = df["Personal Loan"].astype(int)  # Regla 8: normalizar Personal Loan como entero binario (0 o 1)
    df["Education"] = df["Education"].astype(int)  # Regla 9: normalizar Education como entero categórico
    mapa_edu = {1: "Pregrado", 2: "Posgrado", 3: "Avanzado"}
    df["Nivel_Educacion"] = df["Education"].map(mapa_edu).fillna(df["Education"].astype(str))  # Regla 10: asignar etiqueta legible al nivel educativo
    df = df.reset_index(drop=True)  # Regla 11: reiniciar el índice posicional tras los filtros
    filas_4 = len(df)

    bitacora = pd.DataFrame([
        {"Paso": "1. Duplicados exactos", "Filas_Antes": filas_0, "Eliminadas": filas_0 - filas_1, "Filas_Despues": filas_1},
        {"Paso": "2. Nulos/inf en variables críticas", "Filas_Antes": filas_1, "Eliminadas": filas_1 - filas_2, "Filas_Despues": filas_2},
        {"Paso": "3. Rangos inválidos (Age, Experience < 0, CCAvg < 0)", "Filas_Antes": filas_2, "Eliminadas": filas_2 - filas_3, "Filas_Despues": filas_3},
        {"Paso": "4. Normalización y etiquetado", "Filas_Antes": filas_3, "Eliminadas": filas_3 - filas_4, "Filas_Despues": filas_4},
    ])

    total_eliminadas = int(bitacora["Eliminadas"].sum())
    assert (filas_0 - total_eliminadas) == filas_4, "Error: la bitácora de limpieza no cuadra"
    return df, bitacora


def cargar_proyecto(ruta: str = "UniversalBank.csv") -> pd.DataFrame:
    df_crudo = pd.read_csv(ruta)
    df_limpio, _ = limpiar_proyecto(df_crudo)
    return df_limpio
