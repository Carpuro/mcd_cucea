# -*- coding: utf-8 -*-
"""
Proyecto final Visualización de GBD - builds the 16:9 presentation (cover + 5 slides) with python-pptx
and exports it to PDF with LibreOffice. Every number comes from resultados.json (analisis_pf.py).
"""
import json
import os
import shutil
import subprocess

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "figuras")
LOGO = os.path.join(HERE, "..", "..", "..", "..", "_recursos", "logos", "logo_udeg.png")
SOFFICE = r"C:\Program Files\LibreOffice\program\soffice.exe"
NOMBRE = "ProyectoFinal_VisualizacionGBD_CarlosPulidoRosas"
R = json.load(open(os.path.join(HERE, "resultados.json"), encoding="utf-8"))
NAVY, AMBER, GRIS, NEGRO = RGBColor(0x1F, 0x49, 0x7D), RGBColor(0xD4, 0x8C, 0x00), RGBColor(0x59, 0x59, 0x59), RGBColor(0x26, 0x26, 0x26)
FUENTE = ("Fuente: elaboración propia con datos de OCDE, ICT Access and Usage by Businesses. Porcentaje de "
          "empresas con 10 o más empleados, total de actividades.")


def f1(x): return f"{x:.1f}"


prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
VACIA = prs.slide_layouts[6]


def texto(sl, x, y, w, h, lineas, size=14, color=NEGRO, bold=False, align=PP_ALIGN.LEFT, espacio=6):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True
    for i, l in enumerate(lineas if isinstance(lineas, list) else [lineas]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.space_after = Pt(espacio)
        partes = l if isinstance(l, list) else [(l, bold)]
        for t, b in partes:
            r = p.add_run(); r.text = t; r.font.size = Pt(size); r.font.bold = b; r.font.color.rgb = color; r.font.name = "Calibri"
    return tb


def lamina(titulo, n):
    sl = prs.slides.add_slide(VACIA)
    texto(sl, 0.45, 0.25, 12.4, 0.8, titulo, size=24, color=NAVY, bold=True)
    ln = sl.shapes.add_shape(1, Inches(0.5), Inches(1.0), Inches(12.33), Inches(0.04))
    ln.fill.solid(); ln.fill.fore_color.rgb = AMBER; ln.line.fill.background()
    texto(sl, 0.5, 7.05, 11.0, 0.35, FUENTE, size=9, color=GRIS)
    texto(sl, 12.2, 7.05, 0.7, 0.35, str(n), size=10, color=GRIS, align=PP_ALIGN.RIGHT)
    return sl


def hallazgos(sl, x, y, w, items, size=13):
    caja = sl.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(5.75))
    caja.fill.solid(); caja.fill.fore_color.rgb = RGBColor(0xF2, 0xF5, 0xFA); caja.line.fill.background()
    texto(sl, x + 0.15, y + 0.1, w - 0.3, 0.4, "Hallazgos", size=15, color=NAVY, bold=True)
    texto(sl, x + 0.15, y + 0.55, w - 0.3, 5.1, items, size=size, espacio=9)


# ---------------------------------------------------------------- portada
sl = prs.slides.add_slide(VACIA)
fondo = sl.shapes.add_shape(1, 0, 0, prs.slide_width, Inches(0.35)); fondo.fill.solid(); fondo.fill.fore_color.rgb = NAVY; fondo.line.fill.background()
if os.path.exists(LOGO): sl.shapes.add_picture(LOGO, Inches(0.7), Inches(0.8), height=Inches(1.5))
texto(sl, 2.5, 0.85, 10.3, 1.4, ["Universidad de Guadalajara", "Centro Universitario de Ciencias Económico Administrativas",
                                 "Maestría en Ciencia de los Datos | Visualización de Grandes Bases de Datos"], size=15, color=NAVY, espacio=3)
texto(sl, 0.7, 2.8, 12, 1.2, "¿Qué empresas usan inteligencia artificial?", size=40, color=NAVY, bold=True)
texto(sl, 0.7, 3.75, 12, 1.0, "El uso de IA en empresas de países de la OCDE y su relación con indicadores TIC de otras familias",
      size=20, color=GRIS)
bar = sl.shapes.add_shape(1, Inches(0.72), Inches(4.75), Inches(2.5), Inches(0.06)); bar.fill.solid(); bar.fill.fore_color.rgb = AMBER; bar.line.fill.background()
texto(sl, 0.7, 5.0, 12, 1.8, ["Carlos Pulido Rosas", "Proyecto final · Mtro. Carlos Fernando Ruiz Chávez",
                              "3 de diciembre de 2026"], size=16, color=NEGRO, espacio=4)

# ---------------------------------------------------------------- 2. level and evolution
o = R["oecd_ai"]; ev = R["evolucion"]; a23 = R["ai2023"]; a25 = R["ai2025"]
PA = {"DNK": "Dinamarca", "ROU": "Rumania", "KOR": "Corea"}
sl = lamina("En dos años el uso de IA se duplicó y los países se separaron", 2)
sl.shapes.add_picture(os.path.join(FIG, "f1_nivel.png"), Inches(0.4), Inches(1.25), width=Inches(8.6))
hallazgos(sl, 9.2, 1.2, 3.75, [
    [("Indicador: ", True), ("empresas que usan al menos una tecnología de IA (G14_B), en % de las empresas con 10 o más empleados.", False)],
    [("Promedio OCDE: ", True), (f"{f1(o['2023'])} % en 2023 y {f1(o['2025'])} % en 2025.", False)],
    [("Más dispersión: ", True), (f"la mediana entre países pasó de {f1(ev['2023']['mediana'])} % a {f1(ev['2025']['mediana'])} % "
                                  f"y el rango intercuartil de {f1(ev['2023']['iqr'])} a {f1(ev['2025']['iqr'])} puntos.", False)],
    [("Extremos 2025: ", True), (f"{PA[a25['max'][0]]} {f1(a25['max'][1])} % y {PA[a25['min'][0]]} {f1(a25['min'][1])} %.", False)],
    [("Atípico: ", True), (f"la caja va del primer al tercer cuartil y la cerca de Tukey está en Q3 + 1.5 RIC. En 2023 Corea "
                           f"({f1(a23['atipicos']['KOR'])} %) supera ese límite ({f1(a23['q_hi'])} %), así que la marco aparte en las correlaciones.", False)]], size=11.5)

# ---------------------------------------------------------------- 3. size and sector
t = R["tamano"]; sc = R["sector"]
sl = lamina("La brecha es de tamaño y de sector, pero las pequeñas avanzan más rápido", 3)
sl.shapes.add_picture(os.path.join(FIG, "f2_tamano_sector.png"), Inches(0.4), Inches(1.35), width=Inches(8.6))
hallazgos(sl, 9.2, 1.2, 3.75, [
    [("Tamaño: ", True), (f"en 2025 usa IA el {f1(t['fin']['S_GE250'])} % de las empresas grandes contra el "
                          f"{f1(t['fin']['S10T49'])} % de las pequeñas (10 a 49 empleados).", False)],
    [("Se cierra la brecha: ", True), (f"las grandes usaban IA {t['razon_inicio']:.1f} veces más en {t['años'][0]} y "
                                       f"{t['razon_fin']:.1f} veces más en {t['años'][1]}. Las pequeñas se multiplicaron por "
                                       f"{t['crec_peq']:.1f} y las grandes por {t['crec_gde']:.1f}.", False)],
    [("Sector: ", True), (f"información y comunicaciones lidera con {f1(sc['Información y comunicaciones'][1])} %; "
                          f"construcción ({f1(sc['Construcción'][1])} %) y hoteles y restaurantes "
                          f"({f1(sc['Hoteles y restaurantes'][1])} %) van al final.", False)],
    [("Lectura: ", True), ("la IA entra primero donde el producto ya es digital; en los sectores físicos todavía es poco común.", False)]], size=12)

# ---------------------------------------------------------------- 4. other families
C = {c["cod"]: c for c in R["correlaciones"]}; rg = R["regresiones"]; mc = R["mapa_calor"]
sl = lamina("La IA se relaciona más con personas y ventas digitales que con infraestructura", 4)
sl.shapes.add_picture(os.path.join(FIG, "f3_correlaciones.png"), Inches(0.35), Inches(1.3), width=Inches(8.75))
hallazgos(sl, 9.2, 1.2, 3.75, [
    [("Más fuertes: ", True), (f"usar redes sociales (r = {C['K1_B']['r']:.2f}), capacitar al personal en TIC "
                               f"({C['H3_B']['r']:.2f}) y el % de ventas por comercio electrónico ({C['D2_B']['r']:.2f}).", False)],
    [("No basta con tener: ", True), (f"emplear especialistas TIC ({C['H1_B']['r']:.2f}), banda ancha rápida "
                                      f"({C['A3E_B']['r']:.2f}) o hacer big data ({C['G7_B']['r']:.2f}) se asocian menos que capacitar o buscar perfiles TIC "
                                      f"({C['H4_B']['r']:.2f}).", False)],
    [("Pearson y Spearman: ", True), ("Pearson (barra) mide relación lineal; Spearman (marca negra) usa rangos y capta "
                                      "relaciones monótonas no lineales. Casi siempre coinciden. Seguridad da "
                                      f"r = {C['E3_B']['r']:.2f}, pero sin Corea {C['E3_B']['r_sin_atip']:.2f}: no hay relación.", False)],
    [("Mapa de calor: ", True), (f"los indicadores también se correlacionan entre sí (promedio {mc['media_entre']:.2f}, hasta "
                                 f"{mc['max_entre']:.2f}). Por eso no se pueden leer por separado (lámina 5).", False)],
    [("Dispersión + distribuciones: ", True), (f"redes sociales explica el {rg['K1_B']['r2'] * 100:.0f} % de la variación sin el atípico. "
                                               "Es asociación entre países, no causa.", False)]], size=11)

# ---------------------------------------------------------------- 5. SVD + K-means
s = R["svd"]; g = s["grupos"]; mu = R["multiple"]
sl = lamina("Una sola dimensión de madurez digital resume a los países", 5)
sl.shapes.add_picture(os.path.join(FIG, "f4_svd_kmeans.png"), Inches(0.35), Inches(1.35), width=Inches(8.75))
hallazgos(sl, 9.2, 1.2, 3.75, [
    [("Regresión múltiple: ", True), (f"IA = {mu['b0']:.1f} + {mu['b_h3']:.2f}·capacitación + {mu['b_k1']:.2f}·redes sociales, "
                                      f"R² = {mu['r2']:.2f} (contra {rg['K1_B']['r2']:.2f} con una sola). Las dos variables "
                                      f"se correlacionan {mu['r_h3_k1']:.2f} (VIF = {mu['vif']:.1f}).", False)],
    [("SVD: ", True), (f"M = UΣVᵀ descompone la matriz de {s['n']} países por 9 indicadores estandarizados; Σ ordena las "
                       f"componentes por varianza y V da el peso de cada indicador. La primera concentra el "
                       f"{s['var_exp'][0] * 100:.0f} % y todos pesan en la misma dirección.", False)],
    [("Relación con la IA: ", True), (f"esa componente no usa datos de IA y se correlaciona {s['r_pc1_ai']:.2f} con ella "
                                      f"(R² = {s['r_pc1_ai'] ** 2:.2f}).", False)],
    [("K-medias: ", True), (f"distancia euclidiana sobre las dos componentes; el codo de J da k = {s['k']}. IA promedio por grupo: "
                            f"{f1(g['1']['ai'])} %, {f1(g['2']['ai'])} % y {f1(g['3']['ai'])} % (nórdicos y Benelux arriba).", False)]], size=11)

# ---------------------------------------------------------------- 6. tree + conclusions
a = R["arbol"]; nd = a["nodos"]; lg = R["logistica"]
sl = lamina("Capacitar en TIC es la puerta de entrada a la IA", 6)
sl.shapes.add_picture(os.path.join(FIG, "f5_arbol.png"), Inches(0.3), Inches(1.2), width=Inches(6.9))
texto(sl, 0.5, 5.15, 6.6, 1.85, [
    [("Árbol de decisión (entropía): ", True), (f"clasifica {a['n']} países en IA alta o baja (mediana {f1(a['mediana'])} %). "
                                                f"Entropía inicial {a['entropia']:.3f}. Con capacitación TIC de {nd[0]['umbral']:.1f} % o menos, "
                                                f"los {nd[1]['n']} países tienen IA baja; con más capacitación y redes sociales arriba de "
                                                f"{nd[2]['umbral']:.1f} %, los {nd[4]['n']} tienen IA alta.", False)],
    [("CART contra regresión logística: ", True), (f"dejando un país fuera cada vez, el árbol acierta el {a['loo'] * 100:.0f} % y la "
                                                   f"logística el {lg['loo_9vars'] * 100:.0f} % con las mismas 9 variables. La logística "
                                                   "predice un poco mejor, pero el árbol se lee como reglas.", False)]], size=10.5, espacio=4)
caja = sl.shapes.add_shape(1, Inches(7.45), Inches(1.2), Inches(5.5), Inches(5.75))
caja.fill.solid(); caja.fill.fore_color.rgb = RGBColor(0xF2, 0xF5, 0xFA); caja.line.fill.background()
texto(sl, 7.6, 1.3, 5.2, 0.4, "Conclusiones", size=15, color=NAVY, bold=True)
texto(sl, 7.6, 1.75, 5.2, 5.1, [
    [("1. ", True), (f"La IA en empresas pasó de {f1(o['2023'])} % a {f1(o['2025'])} % en la OCDE en dos años y la distancia entre países creció.", False)],
    [("2. ", True), ("El tamaño y el sector importan, pero las pequeñas son las que más rápido la están adoptando.", False)],
    [("3. ", True), ("Lo que más acompaña a la IA no es la infraestructura ni tener especialistas, sino capacitar al personal y vender y comunicarse por canales digitales.", False)],
    [("4. ", True), ("La IA es parte de una madurez digital general: un solo factor de otras familias explica dos terceras partes de su variación entre países.", False)],
    [("Limitaciones: ", True), ("son correlaciones entre países (no causales), con un corte en 2023 por la rotación de módulos de Eurostat; "
                               "especialistas TIC se tomó de 2024. No usé medias móviles (son datos anuales, 4 o 5 puntos por "
                               "país) ni K-medias ponderado (cada país es un solo registro, no hay redundancia).", False)]], size=11.5, espacio=9)

out = os.path.join(HERE, NOMBRE + ".pptx")
prs.save(out); print("PPTX:", out)
subprocess.run([SOFFICE, "--headless", "--convert-to", "pdf", "--outdir", HERE, out], check=True, capture_output=True)
for ext in (".pptx", ".pdf"):
    shutil.copy(out.replace(".pptx", ext), os.path.join(os.path.expanduser("~"), "Downloads", "ProyectoFinal Visualizacion", NOMBRE + ext))
print("PDF:", out.replace(".pptx", ".pdf"))
