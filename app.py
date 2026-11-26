import numpy as np
import solara
from datos_proyecto import cargar_proyecto
from kpis_proyecto import diferencia_pct, kpi_camino_2, kpi_proyecto
from prediccion import evaluar_pronostico, veredicto
from vista_proyecto import Tarjeta, grafico_aceptacion_familia, grafico_ingreso_educacion

todos = cargar_proyecto("UniversalBank.csv")
COLUMNA_FILTRO = "Nivel_Educacion"

# Verificación en arranque de ambos caminos del KPI
KPI_GLOBAL = kpi_proyecto(todos)
assert np.isclose(KPI_GLOBAL, kpi_camino_2(todos), atol=1e-12)
INGRESO_GLOBAL = float(todos["Income"].mean())

# Escalas fijas calculadas con todos los datos (nunca cambian al filtrar)
TOPE_TASA = float(todos.groupby([COLUMNA_FILTRO, "Family"])["Personal Loan"].mean().max() * 100.0) * 1.15
TOPE_INGRESO = float(todos.groupby(COLUMNA_FILTRO)["Income"].mean().max()) * 1.25

# Pronóstico evaluado fuera de muestra (test)
RESULTADO_ML = evaluar_pronostico(todos)
TEXTO_VEREDICTO = veredicto(RESULTADO_ML)

opcion = solara.reactive("Todas")


@solara.component
def Page():
    solara.Title("Universal Bank — Tablero de Préstamos Personales")
    datos = todos if opcion.value == "Todas" else todos[todos[COLUMNA_FILTRO] == opcion.value]

    kpi_actual = kpi_proyecto(datos)
    diff_rel = diferencia_pct(kpi_actual, KPI_GLOBAL)
    diff_pp = kpi_actual - KPI_GLOBAL
    opciones_filtro = ["Todas"] + sorted(todos[COLUMNA_FILTRO].dropna().unique().tolist())

    with solara.Column(style={"padding": "20px", "gap": "16px", "max_width": "1200px", "margin": "0 auto"}):
        solara.Markdown("# 🏦 Universal Bank: Propensión a Préstamos Personales")
        solara.Markdown(
            "**Pregunta de decisión:** ¿Qué perfiles de clientes debe priorizar el Gerente de Marketing "
            "para maximizar la **tasa de aceptación (%)** de préstamos personales frente a la línea base global del banco?"
        )

        # Filtro interactivo
        solara.Select(
            label="Filtrar segmento por Nivel Educativo",
            value=opcion.value,
            values=opciones_filtro,
            on_value=opcion.set,
        )

        # Tarjetas KPI
        with solara.Row(style={"gap": "16px", "flex_wrap": "wrap"}):
            Tarjeta("Tasa de Aceptación (KPI)", f"{kpi_actual:.2f} %", f"{int(datos['Personal Loan'].sum())} de {len(datos)} clientes")
            Tarjeta("Línea Base Global", f"{KPI_GLOBAL:.2f} %", f"Total banco ({len(todos)} clientes)")
            Tarjeta("Diferencia vs. Línea Base", f"{diff_pp:+.2f} pp", f"{diff_rel:+.1f}% relativo")

        # Frase de lectura dinámica
        solara.Markdown(
            f"**Lectura:** En el segmento **{opcion.value}**, la tasa de aceptación de préstamo personal es de "
            f"**{kpi_actual:.2f}%** (**{diff_pp:+.2f} puntos porcentuales** respecto a la línea base de **{KPI_GLOBAL:.2f}%**)."
        )

        # Dos gráficos honestos con escala fija
        with solara.Row(style={"gap": "16px", "flex_wrap": "wrap"}):
            grafico_aceptacion_familia(datos, KPI_GLOBAL, TOPE_TASA)
            grafico_ingreso_educacion(datos, INGRESO_GLOBAL, TOPE_INGRESO)

        # Pronóstico con scikit-learn vs. línea base (sin Alert para evitar TraitError)
        solara.Markdown("## 🤖 Pronóstico (`scikit-learn`) vs. Línea Base")
        with solara.Card("Resultado del modelo en test (datos no vistos)"):
            solara.Markdown(f"**Veredicto:** {TEXTO_VEREDICTO}")

        # Recomendación accionable con números
        with solara.Card("Recomendación accionable"):
            solara.Markdown(
                "Priorizar las campañas de préstamo personal en clientes con "
                "**nivel educativo de Posgrado o Avanzado** (tasa de aceptación superior al **13 %**, frente a **4,4 %** en Pregrado) "
                "y hogares de **3 a 4 integrantes**, utilizando el modelo predictivo para filtrar prospectos con ingresos altos."
            )
