# Visualización de Grandes Bases de Datos
**Semestre:** 3ro | **Departamento:** DSI | **Créditos:** 7
**Profesor:** Mtro. Carlos Fernando Ruiz Chávez | **NRC:** 176458 | **Día:** jueves (en línea)

Análisis exploratorio y visualización de la base horaria de calidad del aire 2024 del SIMAJ (Jalisco):
distribuciones, valores atípicos, series de tiempo, correlación, regresión, imputación, K-medias,
reducción de ruido y redundancia, y árboles de decisión. El proyecto final usa los indicadores TIC de
la OCDE.

## Datos

- `datos/BD_2024_calidad_aire.xlsx`: hoja `Data` con lecturas horarias por estación y hoja `Param`
  con los metadatos y coordenadas de las estaciones.
- La columna `DATE` ya incluye la hora.
- **Country (COU):** la más cercana a casa; solo mide CO en septiembre y no mide NO₂ (tareas 1.0 a 1.2).
- **Centro (CEN):** cobertura anual de O₃, CO y partículas; NO₂, NO y NOx solo de septiembre a
  diciembre de 2024 (tareas 1.3 en adelante). Ninguna estación de la red mide NO₂ antes de agosto.
- `datos/datos_1.csv`: coordenadas del Fenómeno X de la sesión 10 (tarea 1.8).
- `datos/oecd_ict/`: indicadores TIC de la OCDE para empresas e individuos (proyecto final). Los CSV no
  se suben por su tamaño; ahí están los PDF con la lista de indicadores.

## Tareas (`tareas/`)

Cada tarea tiene su carpeta con el DOCX y el PDF entregado, y un script `build_tarea*.py` en
`tareas/` que genera las figuras, llena la plantilla del informe y exporta el PDF con LibreOffice.

| # | Tarea | Contenido | Estación |
|---|-------|-----------|----------|
| 1.0 | Diagrama de caja | Boxplot del CO y valores atípicos con RIC | Country |
| 1.1 | Cuartiles | Cuartiles de Tukey contra interpolación lineal | Country |
| 1.2 | Histograma | Histograma del CO contra la norma IMECA | Country |
| 1.3 | Series de tiempo | Serie horaria, medias móviles, boxplots por hora y por mes | Centro |
| 1.4 | Correlación con NO₂ | Covarianza, Pearson, dispersión, linealidad, regresión logística | Centro |
| 1.5 | Ajustes a la correlación | Corpus homogéneo, atípicos de Tukey, recta por el origen, mapas de calor | Centro |
| 1.6 | NO₂ con PM10 y PM2.5 | Imputación del NO₂ con CO, regresión múltiple, colinealidad, fracción fina y gruesa | Centro |
| 1.7 | Modelo refinado | Regresión múltiple por el origen contra la 1.6, residuales, K-medias | Centro |
| 1.8 | Ruido y redundancia | Fenómeno X: cuantización, agregación con pesos, K-medias ponderado contra estándar | `datos_1.csv` |
| 1.9 | Árbol de decisión | Normas IMECA de O₃ y CO, entropía binaria, árbol CART para el cumplimiento del ozono | Centro |

Los scripts `build_tarea16.py` y `build_tarea17.py` comparten la preparación de datos: el segundo
importa al primero.

## Proyecto final (`proyectos/ProyectoFinal/`)

[¿Qué empresas usan inteligencia artificial?](proyectos/ProyectoFinal/) ([PDF](proyectos/ProyectoFinal/ProyectoFinal_VisualizacionGBD_CarlosPulidoRosas.pdf)):
presentación de 6 páginas sobre el uso de IA en empresas de países de la OCDE y su relación con
indicadores TIC de otras familias y de las personas. Usa Tukey, series de tiempo, correlación con
significancia, mapa de calor, regresión múltiple, SVD, K-medias y árbol de decisión contra regresión
logística.

## Notas (`notas/`)

Diapositivas de clase `VGBD_Sesion_01.pdf` a `VGBD_Sesion_13.pdf` (faltan las sesiones 5 y 11).

## Herramientas

Python · pandas · NumPy · SciPy · Matplotlib · statsmodels · scikit-learn · python-docx · python-pptx · LibreOffice
