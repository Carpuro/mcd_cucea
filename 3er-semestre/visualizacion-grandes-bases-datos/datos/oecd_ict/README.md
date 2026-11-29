# Indicadores TIC de la OCDE (proyecto final)

Datos que compartió el profesor en Classroom para el proyecto final de Visualización de Grandes Bases
de Datos. Fuente: OCDE, *ICT Access and Usage by Businesses* e *ICT Access and Usage by Individuals*
(versión descargada el 24 de noviembre de 2026).

| Archivo | Contenido |
|---|---|
| `oecd_ict_business.zip` | `oecd_ict_business.csv` (88 MB) y `indicators_bus.pdf`: uso de TIC en empresas, 60 indicadores, por país, año, sector y tamaño de empresa |
| `oecd_ict_individuals.zip` | `oecd_ict_individuals.csv` (541 MB) e `indicators_hh_ind.pdf`: uso de TIC por individuos, 108 indicadores, por país, año, edad, sexo, educación, ingreso y situación laboral |
| `indicators_bus.pdf`, `indicators_hh_ind.pdf` | Lista y definición de los indicadores de cada conjunto |

Los CSV descomprimidos (630 MB) y los `.parquet` que se generan a partir de ellos no se suben al
repositorio (están en `.gitignore`). Para usarlos:

1. Descomprimir los dos zip en esta carpeta.
2. Correr `proyectos/ProyectoFinal/preparar_datos.py`, que genera `business.parquet` e
   `individuals_total.parquet` (totales nacionales de personas de 16 a 74 años).

Formato: archivos SDMX de la OCDE en formato largo, una fila por observación. Las columnas clave son
`REF_AREA` (país), `MEASURE` (indicador), `UNIT_MEASURE`, `TIME_PERIOD` y `OBS_VALUE`. En empresas,
`ACTIVITY = _T` es el total de sectores y `SIZE_CLASS = S_GE10` las empresas de 10 o más empleados;
en individuos, `BREAKDOWN_V7_HH = IND_TOTAL` es el total de la población.
