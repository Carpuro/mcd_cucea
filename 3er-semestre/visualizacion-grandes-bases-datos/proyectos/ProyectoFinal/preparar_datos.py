# -*- coding: utf-8 -*-
"""
Proyecto final Visualización de GBD - converts the two OECD CSVs into the parquet files used by
analisis_pf.py. Run once after unzipping the Classroom files into ../../datos/oecd_ict/.

  business.parquet           whole business CSV (88 MB), only the columns the analysis needs
  individuals_total.parquet  national totals of the individuals CSV (540 MB, read in chunks):
                             BREAKDOWN_V7_HH = IND_TOTAL (people 16 to 74), % of population, 2019 on
"""
import os

import pandas as pd

DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "datos", "oecd_ict")

b = pd.read_csv(os.path.join(DATOS, "oecd_ict_business.csv"),
                usecols=["REF_AREA", "MEASURE", "Measure", "UNIT_MEASURE", "ACTIVITY", "Economic activity",
                         "SIZE_CLASS", "TIME_PERIOD", "OBS_VALUE"], low_memory=False)
b.to_parquet(os.path.join(DATOS, "business.parquet"))
print("business", b.shape)

partes = []
for ch in pd.read_csv(os.path.join(DATOS, "oecd_ict_individuals.csv"), chunksize=500_000, low_memory=False,
                      usecols=["REF_AREA", "MEASURE", "Measure", "UNIT_MEASURE", "BREAKDOWN_V7_HH",
                               "TIME_PERIOD", "OBS_VALUE"]):
    partes.append(ch[(ch.BREAKDOWN_V7_HH == "IND_TOTAL") & (ch.UNIT_MEASURE == "PT_POP") & (ch.TIME_PERIOD >= 2019)])
ind = pd.concat(partes)
ind.to_parquet(os.path.join(DATOS, "individuals_total.parquet"))
print("individuals_total", ind.shape)
