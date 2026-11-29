# -*- coding: utf-8 -*-
"""
Proyecto final Visualización de GBD - Uso de inteligencia artificial en empresas (OCDE, ICT Access and
Usage by Businesses). Indicator: G14_B, businesses using AI (% of businesses with 10+ employees).

Techniques from the course: Tukey fences (outliers), time series, boxplots, Pearson/Spearman
correlation, simple regression, SVD (dimension reduction, session 12), K-means with the elbow
(sessions 9-10) and a decision tree with entropy (session 13).

Cross-section: 2023, the year Eurostat's rotating modules cover the most other-family indicators.
ICT specialists (H1_B) is only collected in even years, so 2024 is used for it.
Writes resultados.json and the figures for the slides in this folder.
"""
import json
import os

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import LeaveOneOut, cross_val_score

HERE = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(HERE, "..", "..", "datos", "oecd_ict")
FIG = os.path.join(HERE, "figuras"); os.makedirs(FIG, exist_ok=True)
NAVY, AMBER, RED, GREEN, GRIS = "#1F497D", "#D48C00", "#C0392B", "#2E8B57", "#8C8C8C"
plt.rcParams.update({"font.family": "Calibri", "font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False})
R = {}

PAIS = {"AUT": "Austria", "BEL": "Bélgica", "BGR": "Bulgaria", "BRA": "Brasil", "CAN": "Canadá", "CHE": "Suiza",
        "CZE": "Chequia", "DEU": "Alemania", "DNK": "Dinamarca", "ESP": "España", "EST": "Estonia",
        "FIN": "Finlandia", "FRA": "Francia", "GRC": "Grecia", "HRV": "Croacia", "HUN": "Hungría",
        "IRL": "Irlanda", "ITA": "Italia", "JPN": "Japón", "KOR": "Corea", "LTU": "Lituania",
        "LUX": "Luxemburgo", "LVA": "Letonia", "NLD": "Países Bajos", "NOR": "Noruega", "POL": "Polonia",
        "PRT": "Portugal", "ROU": "Rumania", "SVK": "Eslovaquia", "SVN": "Eslovenia", "SWE": "Suecia",
        "TUR": "Turquía", "OECD": "OCDE", "EU27": "UE-27", "AUS": "Australia", "USA": "Estados Unidos",
        "NZL": "Nueva Zelanda", "COL": "Colombia", "GBR": "Reino Unido", "ISR": "Israel"}
# other-family indicators (not AI, not its sub-indicators); G = same family, shown apart
FAM = {"A3E_B": ("Infraestructura", "Banda ancha de 100 Mbit/s o más"),
       "B1_B": ("Presencia web", "Tiene sitio web"),
       "B2_B": ("Presencia web", "Sitio web con pedidos en línea"),
       "C3A_B": ("Software de gestión", "Usa ERP"),
       "C3B_B": ("Software de gestión", "Usa CRM"),
       "C4_B": ("Software de gestión", "Comparte información de la cadena de suministro"),
       "D1_B": ("Comercio electrónico", "Recibe pedidos por redes"),
       "D2_B": ("Comercio electrónico", "% de ventas por comercio electrónico"),
       "E3_B": ("Seguridad", "Tuvo incidentes de seguridad TIC"),
       "H1_B": ("Habilidades TIC", "Emplea especialistas TIC (2024)"),
       "H3_B": ("Habilidades TIC", "Capacita al personal en TIC"),
       "H4_B": ("Habilidades TIC", "Ofreció vacantes para especialistas TIC"),
       "H5_B": ("Habilidades TIC", "Vacantes TIC difíciles de cubrir"),
       "K1_B": ("Redes sociales", "Usa redes sociales"),
       "G3_B": ("Misma familia (tecnologías)", "Compra servicios en la nube"),
       "G7_B": ("Misma familia (tecnologías)", "Hizo análisis de big data")}
COLFAM = {"Infraestructura": "#7F7F7F", "Presencia web": "#8172B3", "Software de gestión": "#4C72B0",
          "Comercio electrónico": "#DD8452", "Seguridad": RED, "Habilidades TIC": GREEN,
          "Redes sociales": "#DA8BC3", "Misma familia (tecnologías)": "#C8C8C8"}


def guardar(fig, nombre):
    p = os.path.join(FIG, nombre); fig.savefig(p, dpi=220, bbox_inches="tight"); plt.close(fig); return p


def tukey(s):
    q1, q3 = np.percentile(s, [25, 75]); i = q3 - q1
    return q1 - 1.5 * i, q3 + 1.5 * i


# ============================ DATA ==========================================
b = pd.read_parquet(os.path.join(DATOS, "business.parquet"))
pct = b[b.UNIT_MEASURE.isin(["PT_ENT", "PT_SL_VAL"])]
tot = pct[(pct.SIZE_CLASS == "S_GE10") & (pct.ACTIVITY == "_T")]
paises = tot[~tot.REF_AREA.isin(["EU27", "OECD"])]
ai_t = paises[paises.MEASURE == "G14_B"].pivot_table(index="REF_AREA", columns="TIME_PERIOD", values="OBS_VALUE")
oecd_ai = tot[(tot.MEASURE == "G14_B") & (tot.REF_AREA == "OECD")].set_index("TIME_PERIOD").OBS_VALUE
R["n_paises_ai"] = int(ai_t.notna().any(axis=1).sum())
R["oecd_ai"] = {int(k): float(v) for k, v in oecd_ai.items()}

w = paises[paises.TIME_PERIOD == 2023].pivot_table(index="REF_AREA", columns="MEASURE", values="OBS_VALUE")
w["H1_B"] = paises[(paises.MEASURE == "H1_B") & (paises.TIME_PERIOD == 2024)].set_index("REF_AREA").OBS_VALUE
ai = w["G14_B"].dropna()
lo, hi = tukey(ai)
atip = ai[(ai > hi) | (ai < lo)]
R["ai2023"] = {"n": int(len(ai)), "mediana": float(ai.median()), "q_hi": float(hi),
               "atipicos": {k: float(v) for k, v in atip.items()}, "max": [ai.idxmax(), float(ai.max())],
               "min": [ai.idxmin(), float(ai.min())]}


# ============================ SLIDE 2: level and evolution ==================
def fig_nivel():
    a25 = paises[(paises.MEASURE == "G14_B") & (paises.TIME_PERIOD == 2025)].set_index("REF_AREA").OBS_VALUE.sort_values()
    a23 = ai_t.get(2023)
    R["ai2025"] = {"n": int(len(a25)), "max": [a25.idxmax(), float(a25.max())], "min": [a25.idxmin(), float(a25.min())],
                   "oecd": float(oecd_ai.get(2025))}
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.4, 5.6), gridspec_kw={"width_ratios": [1.15, 1]})
    y = np.arange(len(a25))
    for i, c in enumerate(a25.index):
        v23 = a23.get(c) if a23 is not None else np.nan
        if pd.notna(v23):
            ax.plot([v23, a25[c]], [i, i], color="#C9D6E8", lw=3, zorder=1)
            ax.scatter(v23, i, color="#9DB3D1", s=22, zorder=2)
        ax.scatter(a25[c], i, color=NAVY, s=34, zorder=3)
    ax.axvline(oecd_ai[2025], color=AMBER, ls="--", lw=1.4)
    ax.text(oecd_ai[2025] + 0.6, len(a25) - 0.6, f"OCDE 2025: {oecd_ai[2025]:.1f} %", color=AMBER, fontsize=10)
    ax.set_yticks(y); ax.set_yticklabels([PAIS.get(c, c) for c in a25.index], fontsize=9)
    ax.set_xlabel("% de empresas (10+ empleados) que usan IA"); ax.set_title("2023 (claro) → 2025 (oscuro)", fontsize=11)
    años = [2021, 2023, 2024, 2025]
    datos = [ai_t[a].dropna().values for a in años]
    bp = bx.boxplot(datos, tick_labels=[str(a) for a in años], patch_artist=True, widths=0.5,
                    medianprops=dict(color=AMBER, lw=2), flierprops=dict(marker="o", markerfacecolor=RED, markeredgecolor=RED))
    for p_ in bp["boxes"]: p_.set_facecolor("#D6E2F0"); p_.set_edgecolor(NAVY)
    for k, a in enumerate(años):
        s = ai_t[a].dropna(); l_, h_ = tukey(s)
        for c, v in s[(s > h_) | (s < l_)].items():
            bx.annotate(PAIS.get(c, c), (k + 1, v), xytext=(6, 0), textcoords="offset points", fontsize=8.5, color=RED, va="center")
    bx.set_ylabel("% de empresas que usan IA"); bx.set_title("Distribución entre países (Tukey)", fontsize=11)
    R["evolucion"] = {str(a): {"mediana": float(np.median(d)), "n": int(len(d)), "iqr": float(np.subtract(*np.percentile(d, [75, 25])))}
                      for a, d in zip(años, datos)}
    fig.tight_layout(); return guardar(fig, "f1_nivel.png")


# ============================ SLIDE 3: size and sector ======================
def fig_tamano_sector():
    x = pct[(pct.MEASURE == "G14_B") & (pct.REF_AREA == "OECD") & (pct.ACTIVITY == "_T")]
    tam = x.pivot_table(index="TIME_PERIOD", columns="SIZE_CLASS", values="OBS_VALUE")[["S10T49", "S50T249", "S_GE250"]].dropna()
    sec = pct[(pct.MEASURE == "G14_B") & (pct.REF_AREA == "OECD") & (pct.SIZE_CLASS == "S_GE10")]
    sec = sec.pivot_table(index="ACTIVITY", columns="TIME_PERIOD", values="OBS_VALUE").drop(index="_T")[[2023, 2025]].dropna()
    ns = {"C": "Manufactura", "F": "Construcción", "G46": "Comercio al por mayor", "G47": "Comercio al por menor",
          "H": "Transporte y almacenamiento", "I": "Hoteles y restaurantes", "J": "Información y comunicaciones",
          "L": "Inmobiliarias", "M": "Servicios profesionales y científicos", "N": "Servicios administrativos"}
    sec = sec.sort_values(2025)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.4, 5.0), gridspec_kw={"width_ratios": [1, 1.3]})
    et = {"S10T49": ("10 a 49 empleados", "#9DB3D1"), "S50T249": ("50 a 249", "#4C72B0"), "S_GE250": ("250 o más", NAVY)}
    for c, (n, col) in et.items():
        ax.plot(tam.index, tam[c], marker="o", color=col, lw=2.2, label=n)
        ax.text(tam.index[-1] + 0.12, tam[c].iloc[-1], f"{tam[c].iloc[-1]:.1f} %", va="center", fontsize=9.5, color=col)
    ax.set_xticks(tam.index); ax.set_ylabel("% de empresas que usan IA (promedio OCDE)")
    ax.legend(frameon=False, fontsize=9.5, loc="upper left"); ax.set_title("Por tamaño de empresa", fontsize=11)
    yy = np.arange(len(sec))
    bx.barh(yy + 0.2, sec[2023], height=0.38, color="#C9D6E8", label="2023")
    bx.barh(yy - 0.2, sec[2025], height=0.38, color=NAVY, label="2025")
    for i, v in enumerate(sec[2025]): bx.text(v + 0.8, i - 0.2, f"{v:.1f}", va="center", fontsize=8.5)
    bx.set_yticks(yy); bx.set_yticklabels([ns[s] for s in sec.index], fontsize=9.5)
    bx.set_xlabel("% de empresas que usan IA (promedio OCDE)"); bx.legend(frameon=False, fontsize=9.5, loc="lower right")
    bx.set_title("Por sector", fontsize=11)
    a0, a1 = tam.index[0], tam.index[-1]
    R["tamano"] = {"años": [int(a0), int(a1)], "inicio": tam.loc[a0].to_dict(), "fin": tam.loc[a1].to_dict(),
                   "razon_inicio": float(tam.loc[a0, "S_GE250"] / tam.loc[a0, "S10T49"]),
                   "razon_fin": float(tam.loc[a1, "S_GE250"] / tam.loc[a1, "S10T49"]),
                   "crec_peq": float(tam.loc[a1, "S10T49"] / tam.loc[a0, "S10T49"]),
                   "crec_gde": float(tam.loc[a1, "S_GE250"] / tam.loc[a0, "S_GE250"])}
    R["sector"] = {ns[s]: [float(sec.loc[s, 2023]), float(sec.loc[s, 2025])] for s in sec.index}
    fig.tight_layout(); return guardar(fig, "f2_tamano_sector.png")


# ============================ SLIDE 4: other families =======================
def fig_correlaciones():
    filas = []
    sin = ai.drop(atip.index)
    for c, (fam, nom) in FAM.items():
        d = pd.concat([ai, w[c]], axis=1).dropna(); d2 = pd.concat([sin, w[c]], axis=1).dropna()
        filas.append({"cod": c, "familia": fam, "nombre": nom, "n": len(d), "r": d.corr().iloc[0, 1],
                      "rho": d.corr("spearman").iloc[0, 1], "r_sin_atip": d2.corr().iloc[0, 1]})
    T = pd.DataFrame(filas).sort_values("r")
    R["correlaciones"] = T.round(3).to_dict("records")
    fig = plt.figure(figsize=(10.2, 5.9)); gs = fig.add_gridspec(2, 2, width_ratios=[1.25, 1])
    ax = fig.add_subplot(gs[:, 0])
    ax.barh(range(len(T)), T.r, color=[COLFAM[f] for f in T.familia])
    ax.scatter(T.rho, range(len(T)), marker="|", color="black", s=90, zorder=3, label="Spearman")
    for i, (r_, n_) in enumerate(zip(T.r, T.n)):
        ax.text(max(r_, 0) + 0.02, i, f"{r_:.2f} (n={n_})", va="center", fontsize=8)
    ax.set_yticks(range(len(T))); ax.set_yticklabels(T.nombre, fontsize=8.5)
    ax.axvline(0, color="black", lw=0.8); ax.set_xlim(-0.35, 1.05)
    ax.set_xlabel("Correlación de Pearson con el uso de IA (países, 2023)")
    vis = []
    for f, c in COLFAM.items():
        if f in set(T.familia): vis.append(plt.Rectangle((0, 0), 1, 1, color=c, label=f))
    ax.legend(handles=vis + [ax.collections[0]], frameon=False, fontsize=7.8, loc="upper center", bbox_to_anchor=(0.42, -0.13), ncol=3)
    for k, c in enumerate(["K1_B", "H3_B"]):
        bx = fig.add_subplot(gs[k, 1])
        d = pd.concat([ai, w[c]], axis=1).dropna(); d.columns = ["ai", "x"]
        es = d.index.isin(atip.index)
        bx.scatter(d.x[~es], d.ai[~es], color=COLFAM[FAM[c][0]], s=26)
        bx.scatter(d.x[es], d.ai[es], color=RED, s=30)
        for p_ in d.index[es]: bx.annotate(PAIS[p_] + " (atípico)", (d.x[p_], d.ai[p_]), xytext=(-4, -2), textcoords="offset points", fontsize=8, color=RED, ha="right")
        m_, b_ = np.polyfit(d.x[~es], d.ai[~es], 1); xs = np.linspace(d.x.min(), d.x.max(), 10)
        bx.plot(xs, m_ * xs + b_, color="black", lw=1)
        r2 = np.corrcoef(d.x[~es], d.ai[~es])[0, 1] ** 2
        bx.set_xlabel(FAM[c][1] + " (%)", fontsize=9); bx.set_ylabel("Usa IA (%)", fontsize=9)
        bx.text(0.02, 0.92, f"sin atípico: pendiente {m_:.2f}, R² = {r2:.2f}", transform=bx.transAxes, fontsize=8.5)
        R.setdefault("regresiones", {})[c] = {"pendiente": float(m_), "r2": float(r2), "n": int((~es).sum())}
    fig.tight_layout(); return guardar(fig, "f3_correlaciones.png")


# ============================ SLIDE 5: SVD + K-means ========================
def fig_svd_kmeans():
    vars_ = ["A3E_B", "B1_B", "B2_B", "C3A_B", "C3B_B", "D1_B", "E3_B", "H3_B", "K1_B"]
    M = w[vars_ + ["G14_B"]].dropna()
    X = M[vars_]; Z = (X - X.mean()) / X.std(ddof=0)
    U, S, Vt = np.linalg.svd(Z.values, full_matrices=False)
    var = S ** 2 / (S ** 2).sum()
    pcs = U[:, :2] * S[:2]
    if np.corrcoef(pcs[:, 0], M.G14_B)[0, 1] < 0: pcs[:, 0] *= -1; Vt[0] *= -1
    J = []
    for k in range(1, 8):
        J.append(KMeans(k, n_init=20, random_state=7).fit(pcs).inertia_)
    Jn = (np.array(J) - min(J)) / (max(J) - min(J)); kk = np.arange(1, 8); kn = (kk - 1) / 6
    dist = np.abs(Jn - (1 - kn)) / np.sqrt(2); k_opt = int(kk[np.argmax(dist)])
    km = KMeans(k_opt, n_init=20, random_state=7).fit(pcs)
    orden = np.argsort([M.G14_B.values[km.labels_ == g].mean() for g in range(k_opt)])
    nombre_g = {g: i for i, g in enumerate(orden)}
    lab = np.array([nombre_g[g] for g in km.labels_])
    r_pc1 = np.corrcoef(pcs[:, 0], M.G14_B)[0, 1]
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.0, 5.4), gridspec_kw={"width_ratios": [1.5, 1]})
    cols = ["#9DB3D1", AMBER, NAVY, GREEN, RED][:k_opt]
    for g in range(k_opt):
        s = lab == g
        ax.scatter(pcs[s, 0], pcs[s, 1], s=M.G14_B.values[s] * 14 + 20, color=cols[g], alpha=0.8,
                   label=f"Grupo {g + 1}: IA promedio {M.G14_B.values[s].mean():.1f} %", edgecolor="white")
    for i, c in enumerate(M.index):
        ax.annotate(PAIS.get(c, c), (pcs[i, 0], pcs[i, 1]), xytext=(5, 3), textcoords="offset points", fontsize=7.5)
    ax.set_xlabel(f"Componente 1: madurez digital ({var[0] * 100:.0f} % de la varianza)")
    ax.set_ylabel(f"Componente 2 ({var[1] * 100:.0f} %)"); ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax.set_title("Países según 9 indicadores de otras familias (tamaño = uso de IA)", fontsize=10.5)
    carga = pd.Series(Vt[0], index=[FAM[v][1] for v in vars_]).sort_values()
    bx.barh(range(len(carga)), carga.values, color=[COLFAM[FAM[v][0]] for v in pd.Series(Vt[0], index=vars_).sort_values().index])
    bx.set_yticks(range(len(carga))); bx.set_yticklabels(carga.index, fontsize=8.5)
    bx.axvline(0, color="black", lw=0.8); bx.set_title("Peso de cada indicador en la componente 1", fontsize=10.5)
    R["svd"] = {"n": int(len(M)), "vars": vars_, "var_exp": var[:3].round(3).tolist(), "k": k_opt, "J": [float(j) for j in J],
                "r_pc1_ai": float(r_pc1), "grupos": {str(g + 1): {"paises": [PAIS.get(c, c) for c in M.index[lab == g]],
                                                                     "ai": float(M.G14_B.values[lab == g].mean())} for g in range(k_opt)},
                "carga": carga.round(3).to_dict()}
    fig.tight_layout(); return guardar(fig, "f4_svd_kmeans.png")


# ============================ SLIDE 6: decision tree ========================
def fig_arbol():
    vars_ = ["A3E_B", "B1_B", "B2_B", "C3A_B", "C3B_B", "D1_B", "E3_B", "H3_B", "K1_B"]
    M = w[vars_ + ["G14_B"]].dropna()
    y = (M.G14_B >= M.G14_B.median()).astype(int)
    p = y.mean(); H = -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
    t = DecisionTreeClassifier(criterion="entropy", max_depth=2, min_samples_leaf=4, random_state=0).fit(M[vars_], y)
    acc = (t.predict(M[vars_]) == y).mean()
    loo = cross_val_score(DecisionTreeClassifier(criterion="entropy", max_depth=2, min_samples_leaf=4, random_state=0),
                          M[vars_], y, cv=LeaveOneOut()).mean()
    T = t.tree_
    nodos = []
    for i in range(T.node_count):
        idx = t.decision_path(M[vars_]).toarray()[:, i].astype(bool)
        nodos.append({"id": i, "var": vars_[T.feature[i]] if T.feature[i] >= 0 else None, "umbral": float(T.threshold[i]),
                      "izq": int(T.children_left[i]), "der": int(T.children_right[i]), "n": int(idx.sum()),
                      "altos": int(y[idx].sum()), "paises": [PAIS.get(c, c) for c in M.index[idx]]})
    R["arbol"] = {"n": int(len(M)), "mediana": float(M.G14_B.median()), "entropia": float(H), "acc": float(acc), "loo": float(loo),
                  "nodos": nodos, "importancia": {FAM[v][1]: float(x) for v, x in zip(vars_, t.feature_importances_) if x > 0}}
    # own drawing
    from matplotlib.patches import FancyBboxPatch
    pos = {}
    def ubicar(i, x0, x1, nv):
        pos[i] = ((x0 + x1) / 2, -nv)
        if T.children_left[i] != -1:
            m_ = (x0 + x1) / 2; ubicar(T.children_left[i], x0, m_, nv + 1); ubicar(T.children_right[i], m_, x1, nv + 1)
    ubicar(0, 0, 1, 0)
    fig, ax = plt.subplots(figsize=(8.2, 4.6)); ax.axis("off"); ax.set_xlim(-0.02, 1.02); ax.set_ylim(-2.55, 0.45)
    for nd in nodos:
        x, yv = pos[nd["id"]]
        for h, lado in ((nd["izq"], "≤"), (nd["der"], ">")):
            if h == -1: continue
            xh, yh = pos[h]; ax.plot([x, xh], [yv - 0.2, yh + 0.2], color=GRIS, lw=1.2)
            unidad = "%"
            import textwrap
            nom = "\n".join(textwrap.wrap(FAM[nd["var"]][1], 16))
            ax.text((x + xh) / 2, (yv + yh) / 2, f"{nom}\n{lado} {nd['umbral']:.1f} {unidad}", ha="center",
                    va="center", fontsize=8, color=NAVY, style="italic", bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none"))
    for nd in nodos:
        x, yv = pos[nd["id"]]; sh = nd["altos"] / nd["n"]
        col = plt.cm.RdYlGn(0.15 + 0.7 * sh)
        ax.add_patch(FancyBboxPatch((x - 0.11, yv - 0.2), 0.22, 0.4, boxstyle="round,pad=0.01,rounding_size=0.03", fc=col, ec=NAVY, alpha=0.85))
        tit = "Todos los países" if nd["id"] == 0 else ("IA alta" if sh >= 0.5 else "IA baja") if nd["izq"] == -1 else ""
        ax.text(x, yv + 0.07, tit, ha="center", fontsize=8.5, weight="bold", color="black")
        ax.text(x, yv - 0.07, f"{nd['n']} países, {nd['altos']} con IA alta", ha="center", fontsize=8)
    return guardar(fig, "f5_arbol.png")


if __name__ == "__main__":
    for f in (fig_nivel, fig_tamano_sector, fig_correlaciones, fig_svd_kmeans, fig_arbol):
        print(f())
    json.dump(R, open(os.path.join(HERE, "resultados.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps({k: R[k] for k in ("ai2023", "ai2025", "evolucion", "tamano", "svd", "regresiones")}, ensure_ascii=False, indent=0)[:4000])
    print(json.dumps({k: v for k, v in R["arbol"].items() if k != "nodos"}, ensure_ascii=False))
    for nd in R["arbol"]["nodos"]: print(nd["id"], nd["var"], round(nd["umbral"], 1), nd["n"], nd["altos"], nd["paises"])
