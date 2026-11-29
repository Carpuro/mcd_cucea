# Proyecto final · Detección de objetos con SSD300

**Materia:** Tópicos Selectos de Grandes Bases de Datos II (NRC 176456)
**Profesor:** Mtro. Iván Alejandro Toledano Juárez
**Trabajo en equipo** (5 integrantes)

📄 **Reporte final:** [V3_ProyectoFinal_SSD300_TopicosGBDII.pdf](versiones_equipo/V3_ProyectoFinal_SSD300_TopicosGBDII.pdf)

Continuamos el entrenamiento del detector SSD300 del tutorial
[sgrvinod/a-PyTorch-Tutorial-to-Object-Detection](https://github.com/sgrvinod/a-PyTorch-Tutorial-to-Object-Detection)
a partir del checkpoint de la época 83 que nos dio el profesor, lo evaluamos en PASCAL VOC2007 test y
construimos dos interfaces para probarlo: una en marimo (molab) y otra local en Streamlit con cámara.

## Resultados principales

| Checkpoint | Dónde se entrenó | mAP en VOC2007 test |
|---|---|---|
| Época 83 (profesor) | Base del profesor | 66.91 % (evaluado en local) |
| Época 100 | Modal, Tesla T4 | 69.94 % |
| Época 130 | Modal, L4 | 71.72 % |
| **Época 160** | **Modal, RTX PRO 6000** | **75.19 %** (75.19 % también en local) |
| Época 190 | Modal, B300 | 74.84 % |

- El mejor modelo es el de la época 160. El tutorial y el artículo llegan a 77.2 % con 232 épocas y
  reduciendo la tasa de aprendizaje; nosotros nunca la redujimos (el `train.py` la baja en el paso
  80,000 y el entrenamiento llegó a 77,426).
- mAP por tamaño de objeto: 82.2 % en grandes, 55.1 % en medianos y 29.0 % en pequeños.
- Con confianza de al menos 0.4, el 79.6 % de las detecciones son correctas; el error más común es la
  caja mal ubicada (9.7 %), más que la confusión de clase (5.1 %).
- Experimento de NMS (1,000 imágenes): 0.30 → 74.63 %, 0.45 → 75.55 %, 0.60 → 74.04 %.
- 26.3 millones de parámetros; unas 96 imágenes por segundo en una RTX 4060 contra 3.6 en CPU.

![Antes y después del entrenamiento](resultados/figuras/fig7_comparacion.png)

## Interfaces

- **molab (marimo):** https://molab.marimo.io/notebooks/nb_9o5HDcMtHPxcr5FNwajrGh/app. Descarga los
  checkpoints desde Google Drive, permite comparar varios modelos sobre la misma imagen y mover los
  umbrales de confianza y NMS.
- **Local con cámara (Streamlit):** `codigo/app_camara.py`. Cámara, imagen subida o imagen de VOC2007 test.

![App local](resultados/figuras/fig10_app_local.png)

## Archivos

| Ruta | Qué es |
|---|---|
| `versiones_equipo/V3_...pdf` / `.docx` | Reporte final editado por el equipo (la versión más reciente) |
| `versiones_equipo/V2_...` | Versión intermedia del equipo |
| `ProyectoFinal_SSD300_TopicosGBDII.pdf` / `.docx` | Versión base generada con `codigo/build_reporte.py` |
| `codigo/evaluar_ssd.py` | Evaluación en VOC2007 test (mAP), experimento de NMS, velocidad y ejemplos |
| `codigo/analisis_ssd.py` | Comparación época 83 contra 160, curvas de precisión contra recall y AP por tamaño |
| `codigo/mas_analisis.py` | Pérdida de los 5 checkpoints, ficha del modelo, tipos de error, umbrales y ejemplo de ajuste de cajas |
| `codigo/figuras_*.py`, `build_reporte.py` | Figuras y armado del reporte base |
| `codigo/app_camara.py` | Aplicación local en Streamlit |
| `codigo/model.py`, `utils.py`, `datasets.py` | Archivos del repositorio del tutorial (versión del equipo) |
| `resultados/*.json` | Métricas de Modal y de la evaluación local |
| `resultados/figuras/` | Figuras del reporte |

## Cómo reproducirlo

Los checkpoints (unos 200 MB cada uno) y las imágenes de VOC2007 test (450 MB) no se suben al
repositorio. Los checkpoints van en `modelos/` y el conjunto de prueba se descarga de
http://host.robots.ox.ac.uk/pascal/VOC/voc2007/ y se descomprime en `3er-semestre/topicos-selectos-ii/datos/voc/`.

```bash
# entorno con PyTorch + CUDA
python codigo/evaluar_ssd.py              # cada paso guarda su resultado y se puede reanudar
python codigo/analisis_ssd.py pasada && python codigo/analisis_ssd.py analisis && python codigo/analisis_ssd.py comparar
python codigo/mas_analisis.py perdidas    # también: ficha, errores, cajas
streamlit run codigo/app_camara.py
```

Una evaluación completa del conjunto de prueba tarda entre 11 y 23 minutos en una laptop con RTX 4060,
porque la NMS del tutorial recorre las cajas en Python.
