"""
ui/main_window.py
──────────────────
Ventana principal de la aplicación.
Orquesta los paneles y conecta la UI con el analizador.
"""

from __future__ import annotations
import threading
import tkinter as tk
from tkinter import filedialog
from pathlib import Path

from ui import theme as T
from ui.widgets import NeonButton, ImagePanel, StatusBar, SectionLabel
from ui.results_panel import ResultsPanel
from core.analyzer import EmotionAnalyzer
from utils.image_utils import path_to_photoimage, cv2_to_photoimage


class MainWindow:
    APP_TITLE   = "EMOTION LENS"
    APP_VERSION = "v1.0"

    def __init__(self, root: tk.Tk):
        self._root     = root
        self._analyzer = EmotionAnalyzer()
        self._image_path: str | None = None

        self._configure_root()
        self._build_ui()

    def _configure_root(self):
        self._root.title(f"{self.APP_TITLE}  {self.APP_VERSION}")
        self._root.configure(bg=T.BG_DEEP)
        self._root.resizable(False, False)
        sw = self._root.winfo_screenwidth()
        sh = self._root.winfo_screenheight()
        x  = (sw - T.WINDOW_W) // 2
        y  = (sh - T.WINDOW_H) // 2
        self._root.geometry(f"{T.WINDOW_W}x{T.WINDOW_H}+{x}+{y}")

    def _build_ui(self):
        self._build_header()
        self._build_body()
        self._build_controls()
        self._build_status_bar()

    def _build_header(self):
        header = tk.Frame(self._root, bg=T.BG_DEEP)
        header.pack(fill=tk.X, padx=T.PAD_LG, pady=(T.PAD, 0))

        left = tk.Frame(header, bg=T.BG_DEEP)
        left.pack(side=tk.LEFT)

        tk.Label(
            left, text="◈  EMOTION LENS",
            bg=T.BG_DEEP, fg=T.ACCENT_CYAN, font=T.FONT_HEAD,
        ).pack(side=tk.LEFT, padx=(0, T.PAD))

        tk.Label(
            left, text="// Detector de Emociones Faciales",
            bg=T.BG_DEEP, fg=T.TEXT_MUTED, font=T.FONT_MONO_S,
        ).pack(side=tk.LEFT, pady=(6, 0))

        tk.Label(
            header, text=self.APP_VERSION,
            bg=T.BG_DEEP, fg=T.TEXT_DIM, font=T.FONT_LABEL,
        ).pack(side=tk.RIGHT, pady=(6, 0))

        tk.Frame(self._root, bg=T.ACCENT_CYAN, height=1).pack(
            fill=tk.X, padx=T.PAD_LG, pady=(T.PAD_SM, T.PAD),
        )

    def _build_body(self):
        body = tk.Frame(self._root, bg=T.BG_DEEP)
        body.pack(fill=tk.BOTH, expand=True, padx=T.PAD_LG)

        # Panel de imagen (izquierda)
        left = tk.Frame(body, bg=T.BG_DEEP)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        SectionLabel(left, "IMAGEN").pack(anchor="w", pady=(0, T.PAD_SM))

        self._img_panel = ImagePanel(
            left,
            img_width=T.IMG_MAX_W,
            img_height=T.IMG_MAX_H,
        )
        self._img_panel.pack()

        # Separador vertical
        tk.Frame(body, bg=T.BORDER, width=1).pack(
            side=tk.LEFT, fill=tk.Y, padx=T.PAD_LG,
        )

        # Panel de resultados (derecha)
        right = tk.Frame(body, bg=T.BG_DEEP, width=280)
        right.pack(side=tk.LEFT, fill=tk.Y)
        right.pack_propagate(False)

        self._results_panel = ResultsPanel(right)
        self._results_panel.pack(fill=tk.BOTH, expand=True)

    def _build_controls(self):
        ctrl = tk.Frame(self._root, bg=T.BG_DEEP)
        ctrl.pack(fill=tk.X, padx=T.PAD_LG, pady=T.PAD)

        tk.Frame(ctrl, bg=T.BORDER, height=1).pack(fill=tk.X, pady=(0, T.PAD))

        btn_row = tk.Frame(ctrl, bg=T.BG_DEEP)
        btn_row.pack()

        self._btn_load = NeonButton(
            btn_row,
            text="◉  CARGAR FOTO",
            command=self._on_load_image,
            accent_color=T.ACCENT_CYAN,
        )
        self._btn_load.pack(side=tk.LEFT, padx=(0, T.PAD_LG))

        self._btn_analyze = NeonButton(
            btn_row,
            text="⬡  ANALIZAR",
            command=self._on_analyze,
            accent_color=T.ACCENT_MAG,
        )
        self._btn_analyze.pack(side=tk.LEFT)
        self._btn_analyze.set_state(False)

        self._btn_reset = NeonButton(
            btn_row,
            text="↺  LIMPIAR",
            command=self._on_reset,
            accent_color=T.TEXT_MUTED,
        )
        self._btn_reset.pack(side=tk.LEFT, padx=(T.PAD_LG, 0))

    def _build_status_bar(self):
        self._status = StatusBar(self._root)
        self._status.pack(fill=tk.X, side=tk.BOTTOM)

    # ── Handlers ──────────────────────────────────────────────────────────────

    def _on_load_image(self):
        path = filedialog.askopenfilename(
            title="Seleccionar imagen",
            filetypes=[
                ("Imágenes", "*.jpg *.jpeg *.png *.bmp *.webp *.tiff"),
                ("Todos los archivos", "*.*"),
            ],
        )
        if not path:
            return

        self._image_path = path
        self._results_panel.reset()

        try:
            photo = path_to_photoimage(path, max_size=(T.IMG_MAX_W, T.IMG_MAX_H))
            self._img_panel.set_image(photo)
            self._btn_analyze.set_state(True)
            self._status.set(f"Imagen cargada: {Path(path).name}", "ok")
        except Exception as exc:
            self._status.set(f"Error al cargar imagen: {exc}", "error")

    def _on_analyze(self):
        if not self._image_path:
            return
        self._btn_analyze.set_state(False)
        self._btn_load.set_state(False)
        self._status.set("Analizando imagen...", "loading")
        self._results_panel.reset()
        thread = threading.Thread(target=self._run_analysis, daemon=True)
        thread.start()

    def _run_analysis(self):
        try:
            result = self._analyzer.analyze(self._image_path)
            self._root.after(0, self._on_analysis_success, result)
        except (ValueError, RuntimeError) as exc:
            self._root.after(0, self._on_analysis_error, str(exc))

    def _on_analysis_success(self, result):
        try:
            photo = cv2_to_photoimage(
                result.annotated_image,
                max_size=(T.IMG_MAX_W, T.IMG_MAX_H),
            )
            self._img_panel.set_image(photo)
        except Exception:
            pass
        self._results_panel.show_result(result)
        self._status.set(
            f"Emocion dominante: {result.dominant_emotion_es}  ({result.confidence:.1f}%)",
            "ok",
        )
        self._btn_analyze.set_state(True)
        self._btn_load.set_state(True)

    def _on_analysis_error(self, message: str):
        self._results_panel.show_error(message)
        self._status.set(message.split("\n")[0], "error")
        self._btn_analyze.set_state(True)
        self._btn_load.set_state(True)

    def _on_reset(self):
        self._image_path = None
        self._img_panel.show_placeholder()
        self._results_panel.reset()
        self._btn_analyze.set_state(False)
        self._status.set("Panel limpiado. Carga una nueva imagen.", "info")
