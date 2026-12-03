# -*- coding: utf-8 -*-
"""
Desarrollo de Proyecto I - protocol presentation on the CUCEA "Presentación de Proyectos" template.
Content follows the current protocol (random forest version, 2026-11-18):
"Modelo de ciencia de datos basado en el panel de la ENOE utilizando random forest para estimar el
riesgo de movilidad laboral ante la inteligencia artificial en profesionales de informática y ciencia
de datos en México". No results of our own: chapter IV lists the expected products.

Keeps the template cover, cronograma and closing slides (with their design and logos), and rebuilds
the content slides with the template's look: Calibri 40 navy small-caps title, #599BD5 bars with white
bold Arial, Arial body text, MCD and Posgrados CUCEA logos.
The phone number lives in ../Protocolo/telefono.local.txt (gitignored): only the Downloads copy has it.
"""
import copy
import os
import shutil
import subprocess

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "plantilla_protocolo_cucea.pptx")
NOMBRE = "Presentacion_Protocolo_CarlosPulidoRosas"
SOFFICE = r"C:\Program Files\LibreOffice\program\soffice.exe"
TEL_FILE = os.path.join(HERE, "..", "Protocolo", "telefono.local.txt")
FECHA = "Diciembre de 2026"
TITULO = ("Modelo de ciencia de datos basado en el panel de la ENOE utilizando random forest para estimar el "
          "riesgo de movilidad laboral ante la inteligencia artificial en profesionales de informática y "
          "ciencia de datos en México")
NAVY = RGBColor(0x00, 0x27, 0x80); BAR = RGBColor(0x59, 0x9B, 0xD5); WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x26, 0x26, 0x26)

# ======================================================================== CONTENT
# each block: (bar title, [items]); an item is a string or a list of (text, bold) runs; "## " = numbered
LAMINAS = [
    ("Capítulo I. Problemática y/o contexto del problema", [
        ("Contexto", [
            [("Uso real: ", True), ("al estudiar más de cuatro millones de conversaciones con Claude, el desarrollo de "
                                    "software y la redacción concentraron cerca de la mitad del uso (Handa et al., 2025).", False)],
            [("Edad: ", True), ("en nóminas de Estados Unidos, el empleo de jóvenes de 22 a 25 años creció menos en las "
                                "ocupaciones más expuestas a la IA, sobre todo por menos contratación (Brynjolfsson et al., 2026).", False)],
            [("México: ", True), ("Oviedo Facundo et al. (2026) estimaron el potencial de automatización de las ocupaciones "
                                  "del SINCO con GPT-5, pero falta seguir a las personas para ver si se mueven.", False)],
        ]),
        ("Definición del problema", [
            [("Problema: ", True), ("estimar con qué frecuencia quienes estudiaron o trabajan en informática o ciencia de datos "
                                    "cambian de ocupación, quedan desocupados o salen de la fuerza de trabajo.", False)],
            [("Por qué importa: ", True), ("el empleo total de una ocupación puede parecer estable aunque unas personas salgan y "
                                           "otras entren; distinguir esas trayectorias orienta la elección de carrera y la "
                                           "reconversión.", False)],
        ]),
    ]),
    ("Capítulo I. Problemática y/o contexto del problema", [
        ("Preguntas de investigación", [
            [("General: ", True), ("¿qué probabilidades de movilidad laboral trimestral estima un bosque aleatorio para "
                                   "estas personas y cómo varían según la exposición de sus tareas a la IA antes y "
                                   "después de 2022?", False)],
            "## ¿Qué tareas de estas ocupaciones están más expuestas a los modelos de IA?",
            "## ¿Con qué frecuencia cambian de ocupación, quedan desocupadas o salen, y cómo cambió después de 2022?",
            "## ¿Cómo difiere el riesgo entre carreras y según edad, experiencia y escolaridad?",
            "## ¿Cuáles son los destinos más frecuentes y qué habilidades se asocian con menor riesgo?",
            "## ¿Con qué precisión y calibración estima el modelo en personas y trimestres que no vio?",
        ]),
        ("Hipótesis", [
            [("H: ", True), ("incorporar la exposición de las tareas a la IA reduce al menos un 5 % el error del bosque "
                             "aleatorio al estimar la probabilidad de movilidad en el trimestre siguiente, frente al mismo "
                             "modelo sin esa variable.", False)],
        ]),
    ]),
    ("Capítulo I. Objetivos y justificación", [
        ("Objetivo general", [
            "Desarrollar y evaluar un bosque aleatorio con el panel de la ENOE que estime el riesgo trimestral de cambiar "
            "de ocupación, quedar desocupado o salir de la fuerza de trabajo de los profesionales de informática y ciencia "
            "de datos en México, según la carrera y la exposición a la IA antes y después de 2022.",
        ]),
        ("Objetivos específicos", [
            "## Construir el panel de transiciones trimestrales con la ENOE.",
            "## Medir la exposición de las tareas a la IA (SINCO, O*NET e índices publicados).",
            "## Entrenar el bosque aleatorio para las cuatro situaciones del trimestre siguiente.",
            "## Evaluarlo fuera de muestra y compararlo con una regresión logística multinomial.",
            "## Comparar el riesgo entre carreras, edades y niveles de exposición, antes y después de 2022.",
            "## Identificar destinos y habilidades de menor riesgo y presentarlos en un tablero.",
        ]),
        ("Justificación", [
            [("Social y práctica: ", True), ("orienta a quien elige carrera, a quien ya trabaja en estas ocupaciones y a "
                                             "quienes diseñan planes de estudio. ", False),
             ("Viabilidad: ", True), ("fuentes públicas y gratuitas (INEGI, O*NET).", False)],
        ]),
    ]),
    ("Capítulo II. Marco teórico", [
        ("Bases teóricas", [
            [("Enfoque de tareas: ", True), ("la tecnología sustituye tareas, no ocupaciones completas (Autor et al., 2003).", False)],
            [("Desplazamiento y reinstalación: ", True), ("la automatización quita trabajo de unas tareas y la creación de "
                                                          "tareas nuevas lo reinstala en otras (Acemoglu y Restrepo, 2019).", False)],
            [("Costo de moverse: ", True), ("depende del capital humano específico que se pierde (Kambourov y Manovskii, 2008) "
                                            "y de las ocupaciones cercanas disponibles (del Rio-Chanona et al., 2021).", False)],
        ]),
        ("Conceptos clave", [
            [("Movilidad laboral: ", True), ("cambiar de ocupación, pasar a la desocupación o salir de la fuerza de trabajo; "
                                             "el riesgo es la probabilidad de alguna de esas transiciones.", False)],
            [("Exposición a la IA: ", True), ("grado en que un modelo de lenguaje puede realizar o asistir las tareas de una "
                                              "ocupación (Eloundou et al., 2023). Alcance: IA cognitiva, no robótica (Webb, 2020).", False)],
            [("Bosque aleatorio: ", True), ("conjunto de árboles de decisión entrenados con distintas muestras y variables "
                                            "(Breiman, 2001); capta relaciones no lineales e interacciones.", False)],
        ]),
    ]),
    ("Capítulo III. Contexto metodológico", [
        ("Enfoque de investigación", [
            "Investigación cuantitativa, observacional y longitudinal con un componente predictivo.",
            [("Unidad de análisis: ", True), ("el par de observaciones de una misma persona en trimestres consecutivos "
                                              "(carreras CMPE 06 y 0532; ocupaciones SINCO 2271, 2272, 2212, 2651, 1321 y 1621).", False)],
        ]),
        ("Métodos y técnicas propuestos", [
            [("1. Integración del panel: ", True), ("enlace de personas entre trimestres de la ENOE (panel rotatorio de "
                                                    "cinco trimestres, 80 % de la muestra se conserva).", False)],
            [("2. Exposición de las tareas: ", True), ("O*NET e índices publicados unidos al SINCO con tablas de correspondencia.", False)],
            [("3. Resultado: ", True), ("permanece, cambia de ocupación, queda desocupado o sale; matrices de transición.", False)],
            [("4. Bosque aleatorio multiclase: ", True), ("ajuste con pérdida logarítmica en bloques temporales.", False)],
            [("5. Evaluación fuera de muestra: ", True), ("trimestres más recientes; comparación con logit multinomial y calibración.", False)],
            [("6. Contraste de la hipótesis: ", True), ("puntuación de Brier con y sin exposición; intervalo de 95 % por remuestreo; "
                                                        "se acepta si el límite inferior alcanza el 5 %.", False)],
            [("7. Destinos y tablero: ", True), ("similitud de habilidades O*NET entre origen y destino, y tablero de consulta.", False)],
        ]),
    ]),
    ("Capítulo IV. Resultados esperados", [
        ("Productos del proyecto", [
            [("Panel de transiciones: ", True), ("base enlazada de la ENOE para informática y ciencia de datos, documentada y "
                                                 "reproducible en GitHub.", False)],
            [("Matrices de transición: ", True), ("frecuencias observadas de permanencia, cambio, desocupación y salida, antes "
                                                  "y después de 2022.", False)],
            [("Modelo predictivo: ", True), ("bosque aleatorio con probabilidades calibradas por persona, comparado con la "
                                             "regresión logística multinomial.", False)],
            [("Contraste de la hipótesis: ", True), ("cuánto mejora el error del modelo al incluir la exposición a la IA.", False)],
            [("Riesgo comparado: ", True), ("por carrera, grupo de edad (22 a 25 años contra 26 o más) y nivel de exposición.", False)],
            [("Orientación: ", True), ("ocupaciones de destino más frecuentes, habilidades asociadas con menor riesgo y un "
                                       "tablero para estudiantes, trabajadores e instituciones.", False)],
        ]),
    ]),
]
CRONOGRAMA = [
    ["Etapa / actividad", "2025B", "2026A", "2026B", "2027A", "Estado"],
    ["Revisión de literatura y antecedentes", "Ago-Sep", "", "Oct", "", "En curso"],
    ["Reenfoque a movilidad laboral en informática y ciencia de datos", "", "", "Oct-Nov", "", "En curso"],
    ["Obtención y depuración del panel de la ENOE", "", "", "Nov-Dic", "", "Pendiente"],
    ["Mapeo de carreras, ocupaciones y tareas (CMPE, SINCO, O*NET)", "", "", "Nov-Dic", "", "Pendiente"],
    ["Cálculo de la exposición de las tareas", "", "", "Dic", "Ene", "Pendiente"],
    ["Construcción de trayectorias y matrices de transición", "", "", "", "Ene-Feb", "Pendiente"],
    ["Entrenamiento y validación del bosque aleatorio", "", "", "", "Feb-Abr", "Pendiente"],
    ["Red de movilidad, habilidades de menor riesgo y tablero", "", "", "", "Abr-May", "Pendiente"],
    ["Escritura y revisión del documento final", "", "", "", "May-Jun", "Pendiente"],
    ["Presentación y defensa del trabajo de tesis", "", "", "", "Jul 2027", "Pendiente"],
]


# ======================================================================== HELPERS
def small_caps(run):
    run.font._element.set("cap", "small")


def caja(sl, x, y, w, h):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.12); tf.margin_top = Inches(0.05); tf.margin_bottom = Inches(0.02)
    return tf


def run(p, t, size, bold=False, color=DARK, font="Arial"):
    r = p.add_run(); r.text = t; r.font.size = Pt(size); r.font.bold = bold; r.font.name = font
    r.font.color.rgb = color
    return r


def barra(sl, y, texto, size):
    b = sl.shapes.add_shape(1, Inches(0.29), Inches(y), Inches(12.16), Inches(0.46))
    b.fill.solid(); b.fill.fore_color.rgb = BAR; b.line.fill.background(); b.shadow.inherit = False
    tf = b.text_frame; tf.margin_left = Inches(0.12); tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; run(p, texto, size, bold=True, color=WHITE)


def items(sl, y, h, lista, size):
    tf = caja(sl, 0.35, y, 12.05, h); n = 0
    for k, it in enumerate(lista):
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        p.space_after = Pt(3)
        if isinstance(it, str) and it.startswith("## "):
            n += 1; run(p, f"{n}. ", size, bold=True); run(p, it[3:], size)
        elif isinstance(it, str):
            run(p, "• " if len(lista) > 1 else "", size); run(p, it, size)
        else:
            run(p, "• " if len(lista) > 1 and not it[0][0][0].isdigit() else "", size)
            for t, bold in it: run(p, t, size, bold=bold)


def altura(lista, size):
    """Rough height in inches of a list of items at a font size (12.05 in wide box)."""
    cpl = 12.05 * 72 / (size * 0.5)        # characters per line for Arial
    lineas = 0
    for it in lista:
        t = it[3:] if isinstance(it, str) else "".join(x for x, _ in it)
        lineas += max(1, -(-len(t) // int(cpl)))
    return lineas * size * 1.22 / 72 + len(lista) * 3 / 72 + 0.12


def lamina(prs, titulo, bloques, logos):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    tf = caja(sl, 0.52, 0.12, 12.3, 0.95); p = tf.paragraphs[0]
    small_caps(run(p, titulo, 34 if len(titulo) < 48 else 30, color=NAVY, font="Calibri"))
    for img, x, y, w, h in logos:
        sl.shapes.add_picture(img, Inches(x), Inches(y), Inches(w), Inches(h))
    disponible = 6.65 - 1.15 - 0.5 * len(bloques)
    size = 15
    while size > 11 and sum(altura(l, size) for _, l in bloques) > disponible:
        size -= 0.5
    y = 1.15
    for tit, lista in bloques:
        barra(sl, y, tit, 18); y += 0.5
        h = altura(lista, size); items(sl, y, h, lista, size); y += h + 0.02
    return sl


def mover(prs, sl, pos):
    lst = prs.slides._sldIdLst; el = [e for e in lst if e.get(qn("r:id")) == prs.part.relate_to(sl.part, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide")][0]
    lst.remove(el); lst.insert(pos, el)


def borrar(prs, idx):
    lst = prs.slides._sldIdLst; el = list(lst)[idx]
    prs.part.drop_rel(el.get(qn("r:id"))); lst.remove(el)


def poner(shape, texto, conservar_formato=True):
    tf = shape.text_frame
    r0 = tf.paragraphs[0].runs[0] if tf.paragraphs[0].runs else None
    for p in tf.paragraphs[1:]: p._p.getparent().remove(p._p)
    for r in tf.paragraphs[0].runs[1:]: r._r.getparent().remove(r._r)
    if r0 is not None: r0.text = texto
    else: tf.paragraphs[0].text = texto


# ======================================================================== BUILD
def construir(telefono):
    prs = Presentation(TEMPLATE)
    s = list(prs.slides)
    logos = []
    for sh in s[1].shapes:
        if sh.shape_type == 13:
            f = os.path.join(HERE, f"_logo_{sh.shape_id}.{sh.image.ext}")
            open(f, "wb").write(sh.image.blob)
            logos.append((f, sh.left / 914400, sh.top / 914400, sh.width / 914400, sh.height / 914400))
    # ---- cover: header lines, title, date
    cab = s[0].shapes[0].text_frame
    for p in cab.paragraphs:
        for r in p.runs:
            if "2025B" in r.text or "Aspirantes" in r.text:
                r.text = r.text.replace("Aspirantes 2025B", "Protocolo de tesis 2026B").replace("Aspirantes", "Protocolo de tesis").replace("2025B", "2026B")
            r.text = r.text.replace("ciencias de los datos", "ciencia de los datos")
    tit = s[0].shapes[4].text_frame
    for p in tit.paragraphs:
        txt = "".join(r.text for r in p.runs)
        if "Modelo predictivo" in txt or "sustitución" in txt:
            for r in p.runs[1:]: r._r.getparent().remove(r._r)
            p.runs[0].text = f"“{TITULO}”"; p.runs[0].font.size = Pt(15)
        elif "caso Jalisco" in txt or "2025-2030" in txt:
            for r in p.runs[1:]: r._r.getparent().remove(r._r)
            if p.runs: p.runs[0].text = ""
    fecha = s[0].shapes[1].text_frame
    for r in fecha.paragraphs[0].runs[1:]: r._r.getparent().remove(r._r)
    fecha.paragraphs[0].runs[0].text = f"Fecha: {FECHA}"
    # ---- content slides
    nuevas = [lamina(prs, t, b, logos) for t, b in LAMINAS]
    # ---- cronograma: replace the template table
    cro = s[6]
    for sh in list(cro.shapes):
        if sh.shape_type == 19 or (sh.has_text_frame and sh.top / 914400 > 1.3 and sh.top / 914400 < 2 and sh.width / 914400 > 10):
            sh._element.getparent().remove(sh._element)
    filas, cols = len(CRONOGRAMA), len(CRONOGRAMA[0])
    anchos = [4.6, 1.25, 1.25, 1.25, 1.25, 1.6]
    tb = cro.shapes.add_table(filas, cols, Inches(0.35), Inches(1.65), Inches(sum(anchos)), Inches(0.42 * filas)).table
    for j, w in enumerate(anchos): tb.columns[j].width = Inches(w)
    for i, fila in enumerate(CRONOGRAMA):
        for j, v in enumerate(fila):
            c = tb.cell(i, j); c.text = v
            pr = c.text_frame.paragraphs[0]
            for r in pr.runs:
                r.font.size = Pt(12 if i == 0 else 11); r.font.name = "Arial"; r.font.bold = i == 0
                r.font.color.rgb = WHITE if i == 0 else (NAVY if (j in (1, 2, 3, 4) and v) else DARK)
            c.fill.solid(); c.fill.fore_color.rgb = BAR if i == 0 else (RGBColor(0xDD, 0xEB, 0xF7) if (j in (1, 2, 3, 4) and v) else WHITE)
    # ---- closing slide
    fin = s[7]
    for sh in fin.shapes:
        if sh.has_text_frame and "Carlos Pulido Rosas" in sh.text_frame.text:
            lineas = ["Carlos Pulido Rosas", "Más información acerca de este tema:",
                      "github.com/Carpuro/mcd_cucea", "Datos de contacto:", "carlos.pulido.rosas@gmail.com"]
            if telefono: lineas.append(telefono)
            tf = sh.text_frame; plantilla = copy.deepcopy(tf.paragraphs[0]._p)
            for p in list(tf.paragraphs): p._p.getparent().remove(p._p)
            for l in lineas:
                np_ = copy.deepcopy(plantilla); tf._txBody.append(np_)
                para = tf.paragraphs[-1]
                for r in para.runs[1:]: r._r.getparent().remove(r._r)
                if para.runs: para.runs[0].text = l
                else: para.text = l
    # ---- order: cover, new content slides, cronograma, gracias; drop template slides 2-6
    for k, sl in enumerate(nuevas): mover(prs, sl, 1 + k)
    for idx in sorted(range(1 + len(nuevas), 1 + len(nuevas) + 5), reverse=True): borrar(prs, idx)
    for f, *_ in logos: os.remove(f)
    return prs


def exportar(prs, carpeta, nombre):
    out = os.path.join(carpeta, nombre + ".pptx"); prs.save(out)
    subprocess.run([SOFFICE, "--headless", "--convert-to", "pdf", "--outdir", carpeta, out], check=True, capture_output=True)
    print("PPTX/PDF:", out)


if __name__ == "__main__":
    exportar(construir(None), HERE, NOMBRE)                 # public repo copy, no phone
    tel = open(TEL_FILE, encoding="utf-8").read().strip() if os.path.exists(TEL_FILE) else None
    dl = os.path.join(os.path.expanduser("~"), "Downloads")
    exportar(construir(tel), dl, NOMBRE)
