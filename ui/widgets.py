import tkinter as tk
from ui import theme as T


class NeonButton(tk.Button):
    """Botón simplificado — compatible con cualquier versión de Python/Tkinter."""

    def __init__(self, parent, text, command=None,
                 accent_color=T.ACCENT_CYAN, width=180, height=T.BTN_H, **kwargs):
        super().__init__(
            parent,
            text=text,
            command=command,
            bg=T.BG_CARD,
            fg=accent_color,
            activebackground=accent_color,
            activeforeground=T.BG_DEEP,
            font=T.FONT_MONO_L,
            relief=tk.FLAT,
            bd=2,
            cursor="hand2",
            pady=6,
        )
        self._accent = accent_color
        self._enabled = True
        self.bind("<Enter>", lambda e: self._hover(True))
        self.bind("<Leave>", lambda e: self._hover(False))

    def _hover(self, on):
        if not self._enabled:
            return
        self.configure(
            bg=self._accent if on else T.BG_CARD,
            fg=T.BG_DEEP    if on else self._accent,
        )

    def set_state(self, enabled: bool):
        self._enabled = enabled
        if enabled:
            self.configure(state=tk.NORMAL, fg=self._accent,
                           bg=T.BG_CARD, cursor="hand2")
        else:
            self.configure(state=tk.DISABLED, fg=T.TEXT_DIM,
                           bg=T.BG_CARD, cursor="")


class SectionLabel(tk.Label):
    def __init__(self, parent, text, **kwargs):
        defaults = dict(bg=T.BG_DEEP, fg=T.ACCENT_CYAN,
                        font=T.FONT_MONO_L, anchor="w")
        defaults.update(kwargs)
        super().__init__(parent, text=f"[ {text} ]", **defaults)


class ImagePanel(tk.Label):
    """
    Panel de imagen usando tk.Label — sin Canvas, sin bugs de Python 3.12.
    """
    PLACEHOLDER_TEXT = ("◈  SIN IMAGEN CARGADA  ◈\n\n"
                        "Haz clic en  [ CARGAR FOTO ]\n"
                        "para seleccionar una imagen")

    def __init__(self, parent, img_width=T.IMG_MAX_W, img_height=T.IMG_MAX_H):
        super().__init__(
            parent,
            text=self.PLACEHOLDER_TEXT,
            bg=T.BG_CARD,
            fg=T.TEXT_MUTED,
            font=T.FONT_MONO,
            width=img_width  // 7,   # Label usa caracteres, no píxeles
            height=img_height // 18,
            relief=tk.FLAT,
            bd=1,
            highlightthickness=1,
            highlightbackground=T.BORDER,
            justify=tk.CENTER,
        )
        self._img_ref = None

    def set_image(self, photo_image):
        self._img_ref = photo_image
        self.configure(image=photo_image, text="", width=0, height=0)

    def show_placeholder(self):
        self._img_ref = None
        self.configure(
            image="",
            text=self.PLACEHOLDER_TEXT,
            width=T.IMG_MAX_W // 7,
            height=T.IMG_MAX_H // 18,
        )


class StatusBar(tk.Label):
    def __init__(self, parent, **kwargs):
        defaults = dict(bg=T.BG_INPUT, fg=T.TEXT_MUTED, font=T.FONT_LABEL,
                        anchor="w", padx=8, pady=3)
        defaults.update(kwargs)
        super().__init__(parent, text="  ▸  Sistema listo.", **defaults)

    def set(self, message, level="info"):
        icons  = {"info": "▸", "ok": "✔", "error": "✖", "loading": "◌"}
        colors = {"info": T.TEXT_MUTED, "ok": T.ACCENT_CYAN,
                  "error": T.ACCENT_MAG, "loading": T.ACCENT_BLUE}
        self.configure(text=f"  {icons.get(level,'▸')}  {message}",
                       fg=colors.get(level, T.TEXT_MUTED))