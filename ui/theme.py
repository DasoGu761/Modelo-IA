"""
ui/theme.py
────────────
Constantes visuales centralizadas de la interfaz.
Cambiar un valor aquí afecta toda la UI → fácil re-theming.

Estética: Dark Sci-Fi / Neón Biopunk
  • Fondo oscuro casi negro (navy profundo)
  • Acentos cian y magenta neón
  • Tipografía monoespaciada y geométrica
"""

# ── Paleta de colores ──────────────────────────────────────────────────────────
BG_DEEP      = "#0A0E1A"   # fondo principal (navy casi negro)
BG_CARD      = "#111827"   # fondo de paneles/tarjetas
BG_INPUT     = "#0D1117"   # fondo de áreas de texto
BORDER       = "#1E3A5F"   # bordes sutiles
ACCENT_CYAN  = "#00FFD1"   # cian neón (acción primaria)
ACCENT_MAG   = "#FF2D78"   # magenta neón (alerta / resaltado)
ACCENT_BLUE  = "#0EA5E9"   # azul eléctrico (info)
TEXT_PRIMARY = "#E2F0FF"   # texto principal
TEXT_MUTED   = "#4A6580"   # texto secundario / etiquetas
TEXT_DIM     = "#1E3A5F"   # texto muy tenue

# Barras de emociones — degradado de colores por intensidad
EMOTION_COLORS = {
    "happy":    "#00FFD1",   # cian
    "surprise": "#FFD700",   # dorado
    "neutral":  "#6B7FD7",   # índigo
    "sad":      "#4A90D9",   # azul medio
    "fear":     "#C77DFF",   # violeta
    "angry":    "#FF2D78",   # magenta
    "disgust":  "#FF7B00",   # naranja
}

# ── Tipografías ────────────────────────────────────────────────────────────────
FONT_MONO   = ("Courier", 10)
FONT_MONO_S = ("Courier", 9)
FONT_MONO_L = ("Courier", 13, "bold")
FONT_HEAD   = ("Courier", 22, "bold")
FONT_SUB    = ("Courier", 11)
FONT_LABEL  = ("Courier", 9)
FONT_RESULT = ("Courier", 28, "bold")
FONT_PCT    = ("Courier", 12)

# ── Métricas de layout ─────────────────────────────────────────────────────────
PAD         = 12
PAD_SM      = 6
PAD_LG      = 20
RADIUS      = 4            # radio de esquinas (usado en Canvas)
BTN_H       = 36           # altura de botones
IMG_MAX_W   = 560
IMG_MAX_H   = 420
WINDOW_W    = 1060
WINDOW_H    = 720
