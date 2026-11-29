# Proyecto final · ¿Qué empresas usan inteligencia artificial?

**Materia:** Visualización de Grandes Bases de Datos (NRC 176458)
**Profesor:** Mtro. Carlos Fernando Ruiz Chávez
**Alumno:** Carlos Pulido Rosas · **Entrega:** 3 de diciembre de 2026

📄 **Presentación:** [ProyectoFinal_VisualizacionGBD_CarlosPulidoRosas.pdf](ProyectoFinal_VisualizacionGBD_CarlosPulidoRosas.pdf)
(portada + 5 láminas, el máximo que pidió el profesor) · [versión editable en PowerPoint](ProyectoFinal_VisualizacionGBD_CarlosPulidoRosas.pptx)

## Indicador y datos

- **Indicador:** empresas que usan al menos una tecnología de inteligencia artificial (G14_B), en % de
  las empresas con 10 o más empleados, del conjunto *ICT Access and Usage by Businesses* de la OCDE.
- **Otras familias de empresas:** habilidades TIC, software de gestión (ERP/CRM), comercio electrónico,
  presencia web, redes sociales, infraestructura y seguridad.
- **Otro tipo de indicador:** del conjunto *ICT Access and Usage by Individuals*, el uso de IA
  generativa y otras habilidades digitales de la población de 16 a 74 años.
- **Corte transversal:** 2023, el año en que Eurostat cubre más familias (sus módulos rotan por año).
  Especialistas TIC (H1_B) solo existe en años pares y se tomó de 2024. Evolución: 2020 a 2025.

## Hallazgos

| Lámina | Hallazgo | Técnica |
|---|---|---|
| 2 | El uso de IA pasó de 8.7 % a 20.3 % en la OCDE entre 2023 y 2025, y la brecha entre países se abrió: lo que creció cada país se correlaciona 0.67 con su nivel de 2023. Las grandes usan IA 3.0 veces más que las pequeñas (3.5 en 2020). | Gráfica por país, diagramas de caja con cercas de Tukey (Corea atípico en 2023), serie de tiempo por tamaño |
| 3 | El nivel de IA va con usar redes sociales (r = 0.80), capacitar en TIC (0.74) y vender por comercio electrónico (0.74); tener especialistas TIC (0.40) o banda ancha rápida (0.51) pesa menos. Seguridad, big data y recibir pedidos por redes no son significativas. | Correlación de Pearson y Spearman con significancia, mapa de calor, dispersión con histogramas marginales |
| 4 | Lo que explica el nivel no es lo que anticipa el crecimiento: controlando el nivel de 2023, crecen más los países con CRM (β = 0.62), pedidos en línea (0.45) y ERP (0.44); la capacitación en TIC no lo anticipa (p = 0.58). El uso de IA generativa de las personas se correlaciona 0.72 con la IA en empresas. | Regresión del crecimiento con control del nivel inicial; cruce con el conjunto de individuos |
| 5 | Un solo factor de 9 indicadores de otras familias concentra el 61 % de la varianza y se correlaciona 0.83 con la IA. La regresión múltiple capacitación + redes sociales llega a R² = 0.72 (VIF = 1.8). K-medias separa tres grupos de países. | Regresión múltiple con VIF, SVD, K-medias con codo |
| 6 | Con capacitación TIC de 19.4 % o menos, los 10 países tienen IA baja; con más capacitación y redes sociales arriba de 55.5 %, los 13 tienen IA alta. La regresión logística predice mejor (85 % contra 78 %), pero el árbol se lee como reglas. | Árbol de decisión con entropía (CART) contra regresión logística |

Técnicas de la materia que no se usaron, y por qué: medias móviles (son datos anuales, 4 o 5 puntos por
país) y K-medias ponderado (cada país es un solo registro, no hay redundancia). México no reporta el
indicador.

![Qué anticipa el crecimiento y relación con las personas](figuras/f6_dinamica_personas.png)

## Archivos

| Archivo | Qué es |
|---|---|
| `ProyectoFinal_VisualizacionGBD_CarlosPulidoRosas.pdf` | Presentación entregada |
| `ProyectoFinal_VisualizacionGBD_CarlosPulidoRosas.pptx` | La misma presentación, editable |
| `preparar_datos.py` | Convierte los CSV de la OCDE a los `.parquet` que usa el análisis |
| `analisis_pf.py` | Todo el análisis y las figuras; escribe `resultados.json` |
| `build_presentacion.py` | Arma la presentación con python-pptx (16:9) y la exporta a PDF con LibreOffice |
| `resultados.json` | Todos los números que aparecen en las láminas |
| `figuras/` | Gráficas de las láminas (`f2_tamano_sector.png` es complementaria: tamaño y sector por separado) |

## Cómo reproducirlo

Los datos de Classroom están en [`../../datos/oecd_ict/`](../../datos/oecd_ict/) como zip (20 MB), con su README.
Los CSV descomprimidos (unos 630 MB) no se suben: hay que descomprimir los zip en
`../../datos/oecd_ict/`; ahí mismo están los PDF con la lista de indicadores. La primera vez hay que
generar los dos archivos `.parquet` que usa el análisis:

- `business.parquet`: el CSV de empresas completo.
- `individuals_total.parquet`: solo los totales nacionales (`BREAKDOWN_V7_HH = IND_TOTAL`, desde 2019)
  del CSV de individuos, leído por partes.

Los dos se generan con `preparar_datos.py`.

```bash
conda activate MCD          # pandas, scikit-learn, statsmodels, scipy, matplotlib, python-pptx
python preparar_datos.py    # solo la primera vez
python analisis_pf.py
python build_presentacion.py
```
