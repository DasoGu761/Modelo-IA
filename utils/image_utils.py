"""
utils/image_utils.py
─────────────────────
Funciones puras de conversión y formateo de imagen.
Sin dependencias de UI ni de análisis → máxima reutilización.
"""

from __future__ import annotations
from typing import Tuple
import cv2
import numpy as np
from PIL import Image, ImageTk


def cv2_to_photoimage(
    bgr_image: np.ndarray,
    max_size: Tuple[int, int] = (640, 480),
) -> ImageTk.PhotoImage:
    """
    Convierte una imagen OpenCV (BGR) a PhotoImage de Tkinter.

    Redimensiona respetando la relación de aspecto si supera max_size.

    Args:
        bgr_image: Array NumPy en formato BGR.
        max_size: Tamaño máximo (ancho, alto) en píxeles.

    Returns:
        PhotoImage lista para usar en Tkinter.
    """
    rgb = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(rgb)
    pil_img = _fit_image(pil_img, max_size)
    return ImageTk.PhotoImage(pil_img)


def path_to_photoimage(
    image_path: str,
    max_size: Tuple[int, int] = (640, 480),
) -> ImageTk.PhotoImage:
    """
    Carga una imagen desde disco y la convierte a PhotoImage.

    Args:
        image_path: Ruta al archivo de imagen.
        max_size: Tamaño máximo (ancho, alto) en píxeles.

    Returns:
        PhotoImage lista para usar en Tkinter.
    """
    pil_img = Image.open(image_path).convert("RGB")
    pil_img = _fit_image(pil_img, max_size)
    return ImageTk.PhotoImage(pil_img)


def _fit_image(
    pil_img: Image.Image,
    max_size: Tuple[int, int],
) -> Image.Image:
    """Redimensiona la imagen para que quepa en max_size manteniendo proporción."""
    pil_img.thumbnail(max_size, Image.LANCZOS)
    return pil_img


def format_emotion_bar(emotion_name_es: str, value: float, bar_width: int = 20) -> str:
    """
    Genera una cadena de texto con barra de progreso ASCII para la emoción.

    Args:
        emotion_name_es: Nombre de la emoción en español.
        value: Porcentaje de confianza (0-100).
        bar_width: Ancho máximo de la barra en caracteres.

    Returns:
        Cadena formateada lista para mostrar.
    """
    filled  = int(round(value / 100 * bar_width))
    bar     = "█" * filled + "░" * (bar_width - filled)
    return f"{emotion_name_es:<12}  {bar}  {value:5.1f}%"
