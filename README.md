# tablero-proyecto-Gonzalez
Tablero en solara que analiza el archivo csv UniversalBanks mostrando el análisis que se le realizó a este archivo con lo aprendido de Inteligencia de Negocios (BI)
# Tablero de Inteligencia de Negocios — Propensión a Préstamos Personales (Universal Bank)

- **URL pública del tablero:** https://proyecto-final-gonzalez.onrender.com
- **Repositorio público:** https://github.com/christigon2003/tablero-proyecto-Gonzalez

---

## 1. Pregunta de decisión

- **Quién decide:** Gerente de Marketing y Campañas de Crédito de Universal Bank.
- **Qué decide:** Qué segmentos de clientes priorizar en la próxima campaña de colocación de préstamos personales (`Personal Loan`).
- **Qué número necesita ver:** La **tasa de aceptación de préstamo personal (%)** por segmento educativo y tamaño familiar, comparada contra la línea base global del banco, junto con el ingreso anual promedio (miles de USD) y el desempeño de un modelo predictivo frente a la línea base.

---

## 2. Datos (Ficha y Limpieza)

### Ficha técnica
- **Fuente y enlace:** Dataset abierto *Universal Bank* (`UniversalBank.csv`), disponible en Kaggle ([Universal Bank Dataset](https://www.kaggle.com/datasets/itsmesunil/bank-loan-modelling)).
- **Licencia:** Uso abierto para fines educativos y de investigación (CC0 / dominio público académico en Kaggle).
- **Qué es una fila (grano):** Un cliente bancario individual evaluado durante la campaña de préstamo personal.
- **Columnas utilizadas:**
  - `Age`: Edad del cliente (años).
  - `Experience`: Años de experiencia profesional (variable temporal de trayectoria).
  - `Income`: Ingreso anual del cliente (miles de USD).
  - `Family`: Tamaño del grupo familiar (1 a 4 integrantes).
  - `CCAvg`: Gasto promedio mensual con tarjeta de crédito (miles de USD).
  - `Education`: Nivel educativo (`1`: Pregrado, `2`: Posgrado, `3`: Avanzado/Profesional).
  - `Mortgage`: Valor de hipoteca (miles de USD).
  - `Securities Account`, `CD Account`, `Online`, `CreditCard`: Tenencia de productos y canales digitales (`0` / `1`).
  - `Personal Loan`: Variable objetivo (`1`: aceptó el préstamo personal, `0`: no aceptó).
- **Nota sobre columna de fecha:** El dataset original es de corte transversal y no incluye una fecha calendario de registro; la única variable de tiempo es `Experience` (años de experiencia).
- **Privacidad y datos personales:** Confirmado que **no contiene datos personales** (sin nombres, documentos, correos, teléfonos ni direcciones). Las columnas `ID` y `ZIP Code` fueron eliminadas antes de publicar el archivo.

### Limpieza documentada (`datos_proyecto.py`)
1. Copia defensiva del DataFrame crudo (`df.copy()`).
2. Eliminación de filas exactamente duplicadas (`drop_duplicates()`).
3. Retiro de columnas identificadoras o de ubicación (`ID`, `ZIP Code`).
4. Conversión de valores infinitos (`inf`, `-inf`) en `Income` a `NaN` y descarte de nulos en variables críticas (`Income`, `Personal Loan`).
5. Filtrado de edades válidas en el rango `[18, 100]` años.
6. Exclusión de valores negativos en `Experience` y `CCAvg`.
7. Normalización de tipos enteros en `Personal Loan` y `Education`, y reinicio de índice (`reset_index(drop=True)`).
- **Bitácora de filas:** `[5000]` filas iniciales − `[X]` filas eliminadas = `[Y]` filas limpias finales (cuadratura verificada en `datos_proyecto.py`).

---

## 3. KPI, Línea Base, Visualización y Pronóstico

### KPI principal
- **Definición:** Tasa de aceptación de préstamo personal (`%`).
- **Fórmula:**
  $$\text{Tasa de aceptación (\%)} = \frac{\sum \text{Personal Loan}}{\text{Total de clientes}} \times 100$$
  *(Se suma primero el total de aceptaciones y se divide después entre el total de clientes del segmento).*
- **Línea base de comparación:** Tasa global de aceptación sobre todos los clientes (`9.60 %` en el conjunto completo).
- **Verificación por segundo camino:** Contrastado mediante `(df["Personal Loan"] == 1).sum() / len(df) * 100` frente a `df["Personal Loan"].mean() * 100` con tolerancia `1e-12` (`B6: OK`).

### Visualizaciones honestas (`vista_proyecto.py`)
1. **Tasa de aceptación por tamaño de familia:** Gráfico de barras anclado en `0` con escala superior fija (`TOPE`) calculada sobre todo el dataset para evitar distorsiones al filtrar.
2. **Ingreso anual promedio por nivel educativo:** Gráfico de barras anclado en `0` con escala fija global, unidades explícitas (`Miles USD`) y línea de referencia del promedio general.

### Pronóstico honesto (`prediccion.py`)
- **Modelo:** `RandomForestClassifier` (`scikit-learn`) con imputación por mediana y escalamiento estándar dentro de un `Pipeline` para evitar fuga de datos.
- **Evaluación fuera de muestra:** Partición estratificada `train` (75 %) / `test` (25 %, datos nunca vistos durante el entrenamiento).
- **Comparación contra línea base (`DummyClassifier`):**
  - **Línea base (test):** Accuracy `[0.904]` | ROC-AUC `[0.500]` | Error Brier `[0.087]`
  - **Modelo `scikit-learn` (test):** Accuracy `[0.986]` | ROC-AUC `[0.996]` | Error Brier `[0.012]`
  - **Veredicto:** El modelo **sí le gana a la línea base** en el conjunto de prueba no visto.

---

## 4. Recomendación accionable

> **Recomendación:** Enfocar el presupuesto de telemercadeo y ofertas digitales de préstamos personales en clientes con **nivel educativo de Posgrado o Avanzado** e **ingresos anuales superiores a $100.000 USD** (especialmente aquellos con cuenta `CD Account`), donde la tasa de aceptación supera el **30 %** (más del triple de la línea base del **9,6 %** del banco), reduciendo contactos fallidos en el segmento de pregrado con ingresos bajos.

---

## 5. Cómo correrlo localmente

1. Clonar el repositorio:
   ```bash
   git clone [https://github.com/christigon2003/tablero-proyecto-Gonz-lez.git](https://github.com/christigon2003/tablero-proyecto-Gonz-lez.git)
   cd tablero-proyecto-Gonz-lez
## 6. Proceso y uso de IA
- Proceso seguido: Adquisición y revisión del archivo UniversalBank.csv, eliminación de columnas identificadoras (ID, ZIP Code), modularización de la limpieza (datos_proyecto.py), definición y doble verificación del KPI (kpis_proyecto.py), diseño de gráficos con escala fija desde cero (vista_proyecto.py), validación del modelo predictivo en test (prediccion.py), integración en Solara (app.py) y despliegue mediante Docker en Render.

- Declaración de uso de IA: Se utilizó Gemini como asistente de apoyo técnico para depurar errores de despliegue en Render (numpy==2.5.2 con Python 3.12 y rutas de archivo sensibles a mayúsculas en Linux), estructurar los componentes reactivos de Solara y revisar las validaciones de limpieza.

- Cambios realizados por el autor: Adapté todas las variables, filtros, KPIs, títulos con conclusiones y métricas al conjunto de datos UniversalBank.csv real, ajusté las rutas del Dockerfile según la estructura de mi repositorio y verifiqué manualmente cada cálculo y prueba de despliegue.
