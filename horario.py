import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import matplotlib.patheffects as pe
import numpy as np

# ─────────────────────────────────────────────
#  DATOS DEL HORARIO  ← aquí vas a poner tu rutina
# ─────────────────────────────────────────────
# Cada actividad: (hora_inicio, hora_fin, nombre, categoria)
# Categorias disponibles: "clase", "habito", "comida", "ejercicio", "estudio", "descanso", "libre"

HORARIO = {
    "Lunes": [
        (5.83, 6.33, "Despertar, cama y aseo", "habito"),
        (6.33, 8.0,  "Inglés I", "clase"),
        (8.0, 10.5,  "Base de Datos (virtual)", "clase"),
        (10.5, 13.0, "Ing. Software II (virtual)", "clase"),
        (13.0, 14.5, "Compras + almuerzo + mascotas", "comida"),
        (14.5, 15.5, "Repaso / descanso", "estudio"),
        (15.5, 18.0, "Gestión de Procesos", "clase"),
        (18.0, 20.0, "Tareas / quehaceres", "estudio"),
        (20.0, 24.0, "Tiempo libre + descanso", "descanso"),
    ],

    "Martes": [
        (7.0, 8.0,  "Aseo + desayuno", "habito"),
        (8.0, 9.67, "Ing. Software II", "clase"),
        (9.67, 12.0, "Tareas / actividades", "estudio"),
        (12.0, 17.17, "Quehaceres + descanso", "libre"),
        (17.17, 19.67, "Arquitectura de Computadoras", "clase"),
        (19.67, 24.0, "Descanso / casa", "descanso"),
    ],

    "Miercoles": [
        (5.83, 6.33, "Aseo", "habito"),
        (6.33, 8.0,  "Inglés I", "clase"),
        (8.0, 9.67,  "Base de Datos (virtual)", "clase"),
        (9.67, 12.17, "Comportamiento Organizacional", "clase"),
        (12.17, 14.67, "Casa + almuerzo", "comida"),
        (14.67, 17.17, "Gestión de Procesos", "clase"),
        (17.17, 20.5, "Tareas / descanso", "estudio"),
        (20.5, 22.5, "Metodología Investigación", "clase"),
        (22.5, 24.0, "Descanso", "descanso"),
    ],

    "Jueves": [
        (8.0, 9.0,  "Aseo + desayuno", "habito"),
        (9.0, 13.0, "Tareas / estudio", "estudio"),
        (13.0, 14.0, "Almuerzo", "comida"),
        (14.0, 20.0, "Tiempo libre / quehaceres", "libre"),
        (20.0, 24.0, "Descanso", "descanso"),
    ],

    "Viernes": [
        (8.0, 9.0,  "Aseo + desayuno", "habito"),
        (9.0, 13.0, "Tareas / estudio", "estudio"),
        (13.0, 14.0, "Almuerzo", "comida"),
        (14.0, 18.83, "Tiempo libre", "libre"),
        (18.83, 19.67, "Metodología", "clase"),
        (19.67, 21.33, "Arquitectura", "clase"),
        (21.33, 24.0, "Descanso / salida", "descanso"),
    ],

    "Sabado": [
        (8.0, 9.0,  "Aseo + desayuno", "habito"),
        (9.0, 13.0, "Tareas", "estudio"),
        (13.0, 14.0, "Almuerzo", "comida"),
        (14.0, 20.0, "Descanso / libre", "libre"),
        (20.0, 24.0, "Descanso", "descanso"),
    ],

    "Domingo": [
        (8.0, 9.0,  "Aseo + desayuno", "habito"),
        (9.0, 13.0, "Tareas", "estudio"),
        (13.0, 14.0, "Almuerzo", "comida"),
        (14.0, 20.0, "Descanso / libre", "libre"),
        (20.0, 24.0, "Descanso", "descanso"),
    ],
}

# ─────────────────────────────────────────────
#  CONFIGURACIÓN VISUAL
# ─────────────────────────────────────────────

CATEGORIAS = {
    "clase":    {"color": "#4F86C6", "label": "Clases",         "emoji": "📚"},
    "habito":   {"color": "#9B72CF", "label": "Hábitos",        "emoji": "✨"},
    "comida":   {"color": "#E8A838", "label": "Comidas",        "emoji": "🍽️"},
    "ejercicio":{"color": "#5BAD6F", "label": "Ejercicio",      "emoji": "💪"},
    "estudio":  {"color": "#4FAFAF", "label": "Estudio propio", "emoji": "✏️"},
    "descanso": {"color": "#A8B8C8", "label": "Descanso",       "emoji": "😴"},
    "libre":    {"color": "#D07070", "label": "Tiempo libre",   "emoji": "🎮"},
}

DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
HORA_INICIO = 6
HORA_FIN    = 22.5

BG        = "#0F1117"
CARD_BG   = "#1A1D27"
TEXT_MAIN = "#E8EAF0"
TEXT_DIM  = "#7A7E90"
GRID_LINE = "#252835"

def hora_label(h):
    hh = int(h)
    mm = int((h - hh) * 60)
    return f"{hh:02d}:{mm:02d}"

def generar_horario():
    fig = plt.figure(figsize=(26, 18), facecolor=BG)

    n_dias  = len(DIAS)
    n_horas = HORA_FIN - HORA_INICIO

    # Márgenes
    left_margin   = 0.07
    right_margin  = 0.01
    top_margin    = 0.11
    bottom_margin = 0.07
    legend_height = 0.05

    col_w = (1 - left_margin - right_margin) / n_dias
    ax_h  = 1 - top_margin - bottom_margin - legend_height

    axes = []
    for i, dia in enumerate(DIAS):
        x0  = left_margin + i * col_w
        ax  = fig.add_axes([x0, bottom_margin + legend_height, col_w, ax_h])
        axes.append((dia, ax))

    # Eje de horas (lateral)
    hour_ax = fig.add_axes([0, bottom_margin + legend_height, left_margin, ax_h])
    hour_ax.set_xlim(0, 1)
    hour_ax.set_ylim(HORA_INICIO, HORA_FIN)
    hour_ax.invert_yaxis()
    hour_ax.axis("off")

    horas_marks = [h for h in range(HORA_INICIO, int(HORA_FIN) + 1)]
    for h in horas_marks:
        y_frac = (h - HORA_INICIO) / n_horas
        hour_ax.text(0.88, y_frac, hora_label(h),
                     transform=hour_ax.transAxes,
                     ha="right", va="center",
                     fontsize=8.5, color=TEXT_DIM,
                     fontfamily="monospace")

    # Columnas de días
    for i, (dia, ax) in enumerate(axes):
        ax.set_facecolor(CARD_BG)
        ax.set_xlim(0, 1)
        ax.set_ylim(HORA_INICIO, HORA_FIN)
        ax.invert_yaxis()
        ax.set_xticks([])
        ax.set_yticks([])

        for spine in ax.spines.values():
            spine.set_visible(False)

        # Líneas de hora
        for h in horas_marks:
            ax.axhline(h, color=GRID_LINE, linewidth=0.7, zorder=1)

        # Bloques de actividades
        actividades = HORARIO.get(dia, [])
        for (h_ini, h_fin, nombre, cat) in actividades:
            info   = CATEGORIAS.get(cat, CATEGORIAS["libre"])
            color  = info["color"]
            duracion = h_fin - h_ini

            pad = 0.03
            rect = FancyBboxPatch(
                (pad, h_ini + 0.04),
                1 - 2 * pad,
                duracion - 0.08,
                boxstyle="round,pad=0.01",
                facecolor=color,
                edgecolor="none",
                alpha=0.88,
                zorder=2,
            )
            ax.add_patch(rect)

            # Texto dentro del bloque
            mid = h_ini + duracion / 2
            fontsize = 7.5 if duracion < 0.6 else (8.5 if duracion < 1.0 else 9.5)

            if duracion >= 0.5:
                ax.text(0.5, mid, nombre,
                        ha="center", va="center",
                        fontsize=fontsize, color="white",
                        fontweight="bold", zorder=3,
                        wrap=True,
                        path_effects=[pe.withStroke(linewidth=1.5, foreground=color)])

        # Separador derecho
        if i < n_dias - 1:
            ax.axvline(1.0, color=BG, linewidth=2.5, zorder=5)

    # Encabezados de días
    for i, (dia, ax) in enumerate(axes):
        es_finde = dia in ("Sabado", "Domingo")
        x_center = left_margin + (i + 0.5) * col_w
        y_pos    = 1 - top_margin + 0.025

        fig.text(x_center, y_pos + 0.04,
                 dia.upper(),
                 ha="center", va="bottom",
                 fontsize=11, fontweight="bold",
                 color=TEXT_DIM if es_finde else TEXT_MAIN,
                 transform=fig.transFigure)

        if es_finde:
            fig.text(x_center, y_pos + 0.015,
                     "fin de semana",
                     ha="center", va="bottom",
                     fontsize=7.5, color=TEXT_DIM,
                     transform=fig.transFigure)

    # Título
    fig.text(0.5, 0.975, "RUTINA SEMANAL",
             ha="center", va="top",
             fontsize=22, fontweight="bold",
             color=TEXT_MAIN, fontfamily="monospace",
             transform=fig.transFigure)

    # Leyenda
    legend_y = bottom_margin + legend_height * 0.4
    n_cats   = len(CATEGORIAS)
    gap      = (1 - left_margin - right_margin) / n_cats

    for j, (cat, info) in enumerate(CATEGORIAS.items()):
        x_c = left_margin + (j + 0.5) * gap
        rect = FancyBboxPatch(
            (x_c - 0.028, legend_y - 0.01),
            0.056, 0.025,
            boxstyle="round,pad=0.003",
            transform=fig.transFigure,
            facecolor=info["color"],
            edgecolor="none",
            alpha=0.9,
            zorder=3,
            clip_on=False,
        )
        fig.add_artist(rect)
        fig.text(x_c, legend_y + 0.005,
                 info["label"],
                 ha="center", va="center",
                 fontsize=8.5, color="white",
                 fontweight="bold",
                 transform=fig.transFigure,
                 zorder=4)

    plt.savefig("horario_semanal.png",
                dpi=180,
                bbox_inches="tight",
                facecolor=BG,
                edgecolor="none")
    plt.close()
    print("Imagen guardada como horario_semanal.png")

generar_horario()
