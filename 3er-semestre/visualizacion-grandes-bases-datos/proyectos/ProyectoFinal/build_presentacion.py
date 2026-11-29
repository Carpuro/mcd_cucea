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


def lamina(titulo, n, fuente=None):
    sl = prs.slides.add_slide(VACIA)
    texto(sl, 0.45, 0.25, 12.4, 0.8, titulo, size=24, color=NAVY, bold=True)
    ln = sl.shapes.add_shape(1, Inches(0.5), Inches(1.0), Inches(12.33), Inches(0.04))
    ln.fill.solid(); ln.fill.fore_color.rgb = AMBER; ln.line.fill.background()
    texto(sl, 0.5, 7.05, 11.5, 0.35, fuente or FUENTE, size=9, color=GRIS)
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

# ---------------------------------------------------------------- 2. level, evolution, size
o = R["oecd_ai"]; ev = R["evolucion"]; a23 = R["ai2023"]; a25 = R["ai2025"]; t = R["tamano"]; sc = R["sector"]; cr = R["crecimiento"]
PA = {"DNK": "Dinamarca", "ROU": "Rumania", "KOR": "Corea", "NOR": "Noruega", "TUR": "Turquía"}
sl = lamina("En dos años el uso de IA se duplicó y la distancia entre países creció", 2)
sl.shapes.add_picture(os.path.join(FIG, "f1_nivel.png"), Inches(0.4), Inches(1.2), width=Inches(8.65))
hallazgos(sl, 9.2, 1.2, 3.75, [
    [("Indicador: ", True), ("% de empresas con 10 o más empleados que usan al menos una tecnología de IA (G14_B).", False)],
    [("OCDE: ", True), (f"{f1(o['2023'])} % en 2023 y {f1(o['2025'])} % en 2025. La mediana entre países pasó de "
                        f"{f1(ev['2023']['mediana'])} % a {f1(ev['2025']['mediana'])} % y el rango intercuartil de "
                        f"{f1(ev['2023']['iqr'])} a {f1(ev['2025']['iqr'])} puntos.", False)],
    [("Divergencia: ", True), (f"lo que creció cada país se correlaciona {cr['r_nivel']:.2f} con su nivel de 2023: los que "
                               "iban adelante crecieron más.", False)],
    [("Tukey: ", True), (f"la cerca está en Q3 + 1.5 RIC. Corea en 2023 ({f1(a23['atipicos']['KOR'])} %) la rebasa "
                         f"({f1(a23['q_hi'])} %) y la trato aparte.", False)],
    [("Tamaño y sector: ", True), (f"las grandes usan IA {t['razon_fin']:.1f} veces más que las pequeñas ({t['razon_inicio']:.1f} en "
                                   f"{t['años'][0]}). Información y comunicaciones {f1(sc['Información y comunicaciones'][1])} %, "
                                   f"construcción {f1(sc['Construcción'][1])} %.", False)]], size=11)

# ---------------------------------------------------------------- 3. other families (2023)
C = {c["cod"]: c for c in R["correlaciones"]}; rg = R["regresiones"]; mc = R["mapa_calor"]
sl = lamina("La IA se relaciona más con personas y ventas digitales que con infraestructura", 3)
sl.shapes.add_picture(os.path.join(FIG, "f3_correlaciones.png"), Inches(0.35), Inches(1.2), width=Inches(8.75))
hallazgos(sl, 9.2, 1.2, 3.75, [
    [("Más fuertes (2023): ", True), (f"redes sociales (r = {C['K1_B']['r']:.2f}), capacitación en TIC ({C['H3_B']['r']:.2f}) "
                                      f"y % de ventas por comercio electrónico ({C['D2_B']['r']:.2f}).", False)],
    [("No basta con tener: ", True), (f"especialistas TIC ({C['H1_B']['r']:.2f}) o banda ancha rápida ({C['A3E_B']['r']:.2f}) "
                                      "pesan menos que capacitar o buscar perfiles TIC.", False)],
    [("Significancia: ", True), (f"con unos 30 países, r debe pasar de {R['r_critico']:.2f}. No son significativas (rayadas): "
                                 f"{', '.join(x[0].lower() + x[1:] for x in R['no_signif'])}.", False)],
    [("Pearson y Spearman: ", True), ("Pearson (barra) mide relación lineal y Spearman (marca negra) usa rangos; casi siempre coinciden.", False)],
    [("Mapa de calor: ", True), (f"los indicadores se correlacionan entre sí (promedio {mc['media_entre']:.2f}), por eso hay que leerlos juntos.", False)]], size=11)

# ---------------------------------------------------------------- 4. growth and people (new)
pe = R["personas"]; tb = {x["cod"]: x for x in cr["tabla"]}
sl = lamina("Lo que explica quién usa IA no es lo mismo que lo que anticipa quién crece", 4,
            fuente="Fuente: elaboración propia con datos de OCDE, ICT Access and Usage by Businesses y by Individuals (personas de 16 a 74 años).")
sl.shapes.add_picture(os.path.join(FIG, "f6_dinamica_personas.png"), Inches(0.35), Inches(1.3), width=Inches(8.75))
hallazgos(sl, 9.2, 1.2, 3.75, [
    [("Pregunta: ", True), (f"¿qué tenían en 2023 los países cuya IA creció más hasta 2025 (en promedio {f1(cr['media'])} puntos)? "
                            "Regresión del crecimiento sobre el nivel de 2023 más cada indicador, estandarizada.", False)],
    [("Anticipan el crecimiento: ", True), (f"CRM (β = {tb['C3B_B']['beta']:.2f}), pedidos en línea ({tb['B2_B']['beta']:.2f}), "
                                            f"ERP ({tb['C3A_B']['beta']:.2f}) y recibir pedidos por redes ({tb['D1_B']['beta']:.2f}), "
                                            "todos con p < 0.05.", False)],
    [("No lo anticipa: ", True), (f"la capacitación en TIC (p = {tb['H3_B']['p']:.2f}), que sí explicaba el nivel. La nueva ola de IA "
                                  "llegó a donde los procesos y las ventas ya eran digitales.", False)],
    [("Otro tipo de dato: ", True), (f"del conjunto de individuos, el % de personas que usó IA generativa en 2025 se correlaciona "
                                     f"{pe['r_genai']:.2f} con la IA en empresas ({pe['n']} países, p < 0.001).", False)]], size=11)

# ---------------------------------------------------------------- 5. SVD + K-means + multiple regression
s = R["svd"]; g = s["grupos"]; mu = R["multiple"]
sl = lamina("Una sola dimensión de madurez digital resume a los países", 5)
sl.shapes.add_picture(os.path.join(FIG, "f4_svd_kmeans.png"), Inches(0.35), Inches(1.3), width=Inches(8.75))
hallazgos(sl, 9.2, 1.2, 3.75, [
    [("Regresión múltiple: ", True), (f"IA = {mu['b0']:.1f} + {mu['b_h3']:.2f}·capacitación + {mu['b_k1']:.2f}·redes sociales, "
                                      f"R² = {mu['r2']:.2f} (contra {rg['K1_B']['r2']:.2f} con una sola). VIF = {mu['vif']:.1f}.", False)],
    [("SVD: ", True), (f"M = UΣVᵀ sobre {s['n']} países × 9 indicadores estandarizados. Σ ordena las componentes por varianza y "
                       f"V da los pesos. La primera concentra el {s['var_exp'][0] * 100:.0f} %.", False)],
    [("Relación con la IA: ", True), (f"esa componente no usa datos de IA y se correlaciona {s['r_pc1_ai']:.2f} con ella "
                                      f"(R² = {s['r_pc1_ai'] ** 2:.2f}).", False)],
    [("K-medias: ", True), (f"distancia euclidiana sobre las dos componentes; el codo da k = {s['k']}. IA promedio por grupo: "
                            f"{f1(g['1']['ai'])} %, {f1(g['2']['ai'])} % y {f1(g['3']['ai'])} %.", False)]], size=11)

# ---------------------------------------------------------------- 6. tree + conclusions
a = R["arbol"]; nd = a["nodos"]; lg = R["logistica"]
sl = lamina("Capacitar en TIC es la puerta de entrada; digitalizar procesos acelera", 6)
sl.shapes.add_picture(os.path.join(FIG, "f5_arbol.png"), Inches(0.3), Inches(1.2), width=Inches(6.9))
texto(sl, 0.5, 5.15, 6.6, 1.85, [
    [("Árbol con entropía: ", True), (f"{a['n']} países, IA alta o baja (mediana {f1(a['mediana'])} %), entropía inicial "
                                      f"{a['entropia']:.3f}. Con capacitación de {nd[0]['umbral']:.1f} % o menos, los {nd[1]['n']} "
                                      f"tienen IA baja; con más capacitación y redes sociales arriba de {nd[2]['umbral']:.1f} %, los "
                                      f"{nd[4]['n']} tienen IA alta.", False)],
    [("CART contra logística: ", True), (f"dejando un país fuera, el árbol acierta {a['loo'] * 100:.0f} % y la logística "
                                         f"{lg['loo_9vars'] * 100:.0f} %. La logística predice mejor; el árbol se lee como reglas.", False)]],
      size=10.5, espacio=4)
caja = sl.shapes.add_shape(1, Inches(7.45), Inches(1.2), Inches(5.5), Inches(5.75))
caja.fill.solid(); caja.fill.fore_color.rgb = RGBColor(0xF2, 0xF5, 0xFA); caja.line.fill.background()
texto(sl, 7.6, 1.3, 5.2, 0.4, "Conclusiones", size=15, color=NAVY, bold=True)
texto(sl, 7.6, 1.75, 5.2, 5.1, [
    [("1. ", True), (f"El uso de IA en empresas pasó de {f1(o['2023'])} % a {f1(o['2025'])} % en la OCDE y la brecha entre países se abrió.", False)],
    [("2. ", True), ("El nivel de IA va con capacitar al personal y vender y comunicarse por canales digitales, más que con la infraestructura.", False)],
    [("3. ", True), ("El crecimiento reciente lo anticipan los procesos ya digitalizados (CRM, ERP, ventas en línea), no la capacitación.", False)],
    [("4. ", True), (f"La IA es parte de una madurez digital general, de empresas y de personas: un factor explica {s['r_pc1_ai'] ** 2 * 100:.0f} % "
                     f"de su variación y el uso de IA generativa de la población se correlaciona {pe['r_genai']:.2f}.", False)],
    [("Limitaciones: ", True), ("correlaciones entre países, no causales; 2023 por la rotación de módulos de Eurostat y especialistas "
                               "TIC de 2024; México no reporta este indicador. No usé medias móviles (4 o 5 datos anuales) ni "
                               "K-medias ponderado (no hay registros repetidos).", False)]], size=11, espacio=8)

out = os.path.join(HERE, NOMBRE + ".pptx")
prs.save(out); print("PPTX:", out)
subprocess.run([SOFFICE, "--headless", "--convert-to", "pdf", "--outdir", HERE, out], check=True, capture_output=True)
for ext in (".pptx", ".pdf"):
    shutil.copy(out.replace(".pptx", ext), os.path.join(os.path.expanduser("~"), "Downloads", "ProyectoFinal Visualizacion", NOMBRE + ext))
print("PDF:", out.replace(".pptx", ".pdf"))
