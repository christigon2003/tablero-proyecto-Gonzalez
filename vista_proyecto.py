import pandas as pd
import solara
from matplotlib.figure import Figure


@solara.component
def Tarjeta(titulo: str, valor: str, subtitulo: str = ""):
    with solara.Card(titulo):
        solara.Markdown(f"## {valor}")
        if subtitulo:
            solara.Markdown(f"*{subtitulo}*")


@solara.component
def grafico_aceptacion_familia(df_filtrado: pd.DataFrame, tasa_base: float, tope_y: float):
    """Gráfico honesto 1: tasa de aceptación (%) por tamaño de familia con escala fija desde 0."""
    fig = Figure(figsize=(6.2, 3.6))
    ax = fig.subplots()

    familias = [1, 2, 3, 4]
    if len(df_filtrado) > 0:
        tasas = (
            df_filtrado.groupby("Family")["Personal Loan"]
            .mean()
            .mul(100.0)
            .reindex(familias)
            .fillna(0.0)
        )
        ax.bar([f"{f} pers." for f in familias], tasas.values, color="#2b6cb0", width=0.52, label="Selección actual")

    ax.axhline(tasa_base, color="#c53030", linestyle="--", linewidth=1.3, label=f"Línea base global ({tasa_base:.1f}%)")
    ax.set_ylim(0, tope_y)
    ax.set_title("Hogares de 3–4 integrantes superan la tasa base de aceptación", fontsize=10, fontweight="bold")
    ax.set_xlabel("Tamaño del grupo familiar (integrantes)", fontsize=9)
    ax.set_ylabel("Tasa de aceptación (%)", fontsize=9)
    ax.grid(True, axis="y", linestyle=":", alpha=0.6)
    ax.legend(loc="upper left", fontsize=8)
    fig.tight_layout()

    solara.FigureMatplotlib(fig)


@solara.component
def grafico_ingreso_educacion(df_filtrado: pd.DataFrame, ingreso_base: float, tope_ingreso: float):
    """Gráfico honesto 2: ingreso promedio (miles USD) por nivel educativo con escala fija desde 0."""
    fig = Figure(figsize=(6.2, 3.6))
    ax = fig.subplots()

    orden = ["Pregrado", "Posgrado", "Avanzado"]
    if len(df_filtrado) > 0:
        ingresos = (
            df_filtrado.groupby("Nivel_Educacion")["Income"]
            .mean()
            .reindex(orden)
            .fillna(0.0)
        )
        ax.bar(orden, ingresos.values, color="#2f855a", width=0.52, label="Selección actual")

    ax.axhline(ingreso_base, color="#c53030", linestyle="--", linewidth=1.3, label=f"Promedio global (${ingreso_base:.1f}k)")
    ax.set_ylim(0, tope_ingreso)
    ax.set_title("El ingreso anual promedio se mantiene sobre $65k USD en todos los niveles", fontsize=10, fontweight="bold")
    ax.set_xlabel("Nivel educativo", fontsize=9)
    ax.set_ylabel("Ingreso anual promedio (Miles USD)", fontsize=9)
    ax.grid(True, axis="y", linestyle=":", alpha=0.6)
    ax.legend(loc="upper left", fontsize=8)
    fig.tight_layout()

    solara.FigureMatplotlib(fig)
