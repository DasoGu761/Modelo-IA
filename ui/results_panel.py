"""
ui/results_panel.py
────────────────────
Panel derecho: muestra la emoción dominante y barras de confianza.
Completamente desacoplado del análisis → solo recibe un FaceResult.
"""

import tkinter as tk
from ui import theme as T
from core.analyzer import FaceResult, EMOTION_LABELS_ES


class ResultsPanel(tk.Frame):
    """
    Panel que muestra los resultados del análisis de emociones.

    Estructura visual:
    ┌───────────────────────────────┐
    │  [ RESULTADO ]                │
    │  ──────────────────────────── │
    │  EMOCIÓN DOMINANTE            │
    │  ██████████████  92.5%        │
    │                               │
    │  [ DESGLOSE ]                 │
    │  Felicidad  ████░░░░  55.2%   │
    │  Sorpresa   ██░░░░░░  23.1%   │
    │  ...                          │
    └───────────────────────────────┘
    """

    # Emociones en orden de visualización
    EMOTION_ORDER = ["happy", "surprise", "neutral", "sad", "fear", "angry", "disgust"]

    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=T.BG_DEEP, **kwargs)
        self._bar_vars: dict[str, tk.DoubleVar] = {}
        self._pct_labels: dict[str, tk.Label]   = {}
        self._build_ui()

    # ── Construcción de UI ─────────────────────────────────────────────────────

    def _build_ui(self):
        """Crea todos los sub-widgets del panel de resultados."""

        # ── Encabezado ─────────────────────────────────────────────────────────
        header = tk.Label(
            self, text="[ ANÁLISIS ]",
            bg=T.BG_DEEP, fg=T.ACCENT_CYAN, font=T.FONT_MONO_L,
        )
        header.pack(anchor="w", padx=T.PAD, pady=(T.PAD, 0))

        sep = tk.Frame(self, bg=T.BORDER, height=1)
        sep.pack(fill=tk.X, padx=T.PAD, pady=(4, T.PAD))

        # ── Bloque emoción dominante ───────────────────────────────────────────
        dom_frame = tk.Frame(self, bg=T.BG_CARD, bd=0)
        dom_frame.pack(fill=tk.X, padx=T.PAD, pady=(0, T.PAD))

        # Etiqueta "EMOCIÓN DETECTADA"
        tk.Label(
            dom_frame, text="EMOCIÓN DETECTADA",
            bg=T.BG_CARD, fg=T.TEXT_MUTED, font=T.FONT_LABEL,
        ).pack(anchor="w", padx=T.PAD_SM, pady=(T.PAD_SM, 0))

        # Nombre de emoción dominante (grande)
        self._dom_label = tk.Label(
            dom_frame, text="—",
            bg=T.BG_CARD, fg=T.ACCENT_CYAN,
            font=("Courier", 30, "bold"),
        )
        self._dom_label.pack(anchor="w", padx=T.PAD_SM)

        # Confianza dominante
        self._dom_pct = tk.Label(
            dom_frame, text="",
            bg=T.BG_CARD, fg=T.TEXT_PRIMARY, font=T.FONT_MONO,
        )
        self._dom_pct.pack(anchor="w", padx=T.PAD_SM, pady=(0, T.PAD_SM))

        # ── Separador ──────────────────────────────────────────────────────────
        tk.Frame(self, bg=T.BORDER, height=1).pack(fill=tk.X, padx=T.PAD, pady=(0, T.PAD))

        # ── Desglose por emoción ───────────────────────────────────────────────
        tk.Label(
            self, text="[ DESGLOSE ]",
            bg=T.BG_DEEP, fg=T.ACCENT_CYAN, font=T.FONT_MONO_L,
        ).pack(anchor="w", padx=T.PAD, pady=(0, T.PAD_SM))

        bars_frame = tk.Frame(self, bg=T.BG_DEEP)
        bars_frame.pack(fill=tk.X, padx=T.PAD)

        for emotion_en in self.EMOTION_ORDER:
            emotion_es = EMOTION_LABELS_ES.get(emotion_en, emotion_en)
            color      = T.EMOTION_COLORS.get(emotion_en, T.ACCENT_CYAN)
            self._add_emotion_row(bars_frame, emotion_en, emotion_es, color)

        # ── Mensaje de error / info ────────────────────────────────────────────
        self._msg_label = tk.Label(
            self, text="",
            bg=T.BG_DEEP, fg=T.ACCENT_MAG,
            font=T.FONT_MONO_S, wraplength=240, justify=tk.LEFT,
        )
        self._msg_label.pack(anchor="w", padx=T.PAD, pady=(T.PAD, 0))

        # Estado inicial vacío
        self._reset_display()

    def _add_emotion_row(
        self,
        parent: tk.Frame,
        emotion_en: str,
        emotion_es: str,
        color: str,
    ):
        """Agrega una fila con etiqueta + barra de progreso + porcentaje."""
        row = tk.Frame(parent, bg=T.BG_DEEP)
        row.pack(fill=tk.X, pady=2)

        # Etiqueta de emoción (ancho fijo para alineación)
        tk.Label(
            row, text=f"{emotion_es:<11}",
            bg=T.BG_DEEP, fg=T.TEXT_PRIMARY,
            font=T.FONT_MONO_S, width=11, anchor="w",
        ).pack(side=tk.LEFT)

        # Barra de progreso personalizada (Canvas)
        bar_canvas = tk.Canvas(
            row, width=130, height=14,
            bg=T.BG_INPUT, highlightthickness=0,
        )
        bar_canvas.pack(side=tk.LEFT, padx=(4, 6))

        # Guardar referencia para actualizar
        var = tk.DoubleVar(value=0.0)
        self._bar_vars[emotion_en] = var

        def _update_bar(v, canvas=bar_canvas, c=color):
            canvas.delete("all")
            pct   = float(v)
            total = 130
            filled = int(pct / 100 * total)
            # Fondo
            canvas.create_rectangle(0, 0, total, 14, fill=T.BG_INPUT, outline="")
            # Relleno
            if filled > 0:
                canvas.create_rectangle(0, 0, filled, 14, fill=c, outline="")
            # Brillo superior
            if filled > 2:
                canvas.create_line(1, 1, filled - 1, 1, fill=T.TEXT_PRIMARY, width=1)

        var.trace_add("write", lambda *_: _update_bar(var.get()))
        _update_bar(0)

        # Porcentaje numérico
        pct_lbl = tk.Label(
            row, text="  0.0%",
            bg=T.BG_DEEP, fg=T.TEXT_MUTED,
            font=T.FONT_MONO_S, width=7, anchor="e",
        )
        pct_lbl.pack(side=tk.LEFT)
        self._pct_labels[emotion_en] = pct_lbl

    # ── API pública ────────────────────────────────────────────────────────────

    def show_result(self, result: FaceResult):
        """Actualiza el panel con los datos de un FaceResult."""
        self._clear_message()

        # Emoción dominante
        self._dom_label.configure(text=result.dominant_emotion_es, fg=T.ACCENT_CYAN)
        self._dom_pct.configure(
            text=f"Confianza: {result.confidence:.1f}%",
            fg=T.TEXT_PRIMARY,
        )

        # Barras individuales
        for emotion_en, value in result.all_emotions.items():
            if emotion_en in self._bar_vars:
                self._bar_vars[emotion_en].set(value)
                pct_lbl = self._pct_labels[emotion_en]
                color   = (
                    T.ACCENT_CYAN
                    if emotion_en == result.dominant_emotion_en
                    else T.TEXT_MUTED
                )
                pct_lbl.configure(text=f"{value:5.1f}%", fg=color)

    def show_error(self, message: str):
        """Muestra un mensaje de error y limpia los resultados anteriores."""
        self._reset_display()
        self._msg_label.configure(text=f"⚠  {message}")

    def reset(self):
        """Limpia completamente el panel."""
        self._reset_display()
        self._clear_message()

    # ── Métodos privados ───────────────────────────────────────────────────────

    def _reset_display(self):
        self._dom_label.configure(text="—", fg=T.TEXT_MUTED)
        self._dom_pct.configure(text="")
        for key in self._bar_vars:
            self._bar_vars[key].set(0.0)
            self._pct_labels[key].configure(text="  0.0%", fg=T.TEXT_MUTED)

    def _clear_message(self):
        self._msg_label.configure(text="")
