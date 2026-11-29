# Proyecto final · ¿Qué empresas usan inteligencia artificial?

**Materia:** Visualización de Grandes Bases de Datos (NRC 176458) · **Profesor:** Mtro. Carlos Fernando Ruiz Chávez
**Alumno:** Carlos Pulido Rosas · **Entrega:** 3 de diciembre de 2026

📄 **Presentación:** [ProyectoFinal_VisualizacionGBD_CarlosPulidoRosas.pdf](ProyectoFinal_VisualizacionGBD_CarlosPulidoRosas.pdf) (portada + 5 láminas)

Indicador: empresas que usan IA (G14_B, % de empresas con 10 o más empleados) del conjunto *ICT Access
and Usage by Businesses* de la OCDE, relacionado con indicadores de otras familias (habilidades TIC,
software de gestión, comercio electrónico, presencia web, redes sociales, infraestructura y seguridad).

| Archivo | Qué es |
|---|---|
| `analisis_pf.py` | Análisis y figuras: Tukey, series, correlaciones, regresión, SVD, K-medias con codo y árbol de decisión con entropía |
| `build_presentacion.py` | Arma la presentación (python-pptx) y la exporta a PDF con LibreOffice |
| `resultados.json` | Todos los números que aparecen en las láminas |
| `figuras/` | Gráficas de las láminas |
| `.pptx` | Presentación editable |

Los CSV de la OCDE (600 MB) van en `datos/oecd_ict/` y no se suben al repositorio.
