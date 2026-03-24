"""
core/analyzer.py
────────────────
Capa de análisis: encapsula toda la lógica de DeepFace.
Alta cohesión → solo se ocupa de detección de emociones.
Bajo acoplamiento → no conoce nada de la UI.
"""

from dataclasses import dataclass
from typing import Optional
import cv2
import numpy as np
from deepface import DeepFace


# ── Mapeo de etiquetas inglés → español ───────────────────────────────────────
EMOTION_LABELS_ES = {
    "angry":     "Enojo",
    "disgust":   "Asco",
    "fear":      "Miedo",
    "happy":     "Felicidad",
    "sad":       "Tristeza",
    "surprise":  "Sorpresa",
    "neutral":   "Neutral",
}

# Colores BGR para el bounding box (paleta neón)
BBOX_COLOR     = (0, 255, 220)   # cian neón
BBOX_THICKNESS = 2
LABEL_BG_COLOR = (0, 255, 220)
LABEL_TEXT_COLOR = (10, 10, 30)
FONT = cv2.FONT_HERSHEY_SIMPLEX


@dataclass
class FaceResult:
    """Resultado del análisis de una cara detectada."""
    dominant_emotion_es: str          # emoción dominante en español
    dominant_emotion_en: str          # emoción dominante en inglés (clave interna)
    confidence: float                 # confianza de la emoción dominante (0-100)
    all_emotions: dict[str, float]    # todas las emociones con sus porcentajes
    annotated_image: np.ndarray       # imagen con bounding box dibujado
    face_region: dict                 # región de la cara {x, y, w, h}


class EmotionAnalyzer:
    """
    Servicio de análisis de emociones faciales.

    Usa DeepFace con el backend OpenCV para detección de rostros
    y el modelo de emociones por defecto (FER2013).
    """

    def __init__(self, detector_backend: str = "opencv"):
        """
        Args:
            detector_backend: Backend de detección de rostros.
                Opciones: 'opencv', 'ssd', 'mtcnn', 'retinaface'.
                'opencv' es el más rápido y no requiere GPU.
        """
        self._detector_backend = detector_backend

    # ── API pública ────────────────────────────────────────────────────────────

    def analyze(self, image_path: str) -> FaceResult:
        """
        Analiza la imagen en la ruta dada y retorna un FaceResult.

        Raises:
            ValueError: Si no se detecta ningún rostro en la imagen.
            RuntimeError: Si ocurre un error inesperado durante el análisis.
        """
        try:
            results = DeepFace.analyze(
                img_path=image_path,
                actions=["emotion"],
                detector_backend=self._detector_backend,
                enforce_detection=True,   # lanza excepción si no hay rostro
                silent=True,
            )
        except ValueError as exc:
            # DeepFace lanza ValueError cuando no detecta rostros
            raise ValueError(
                "No se detectó ningún rostro en la imagen.\n"
                "Asegúrate de que la foto muestre un rostro con buena iluminación."
            ) from exc
        except Exception as exc:
            raise RuntimeError(f"Error durante el análisis: {exc}") from exc

        # Tomamos el primer rostro detectado
        face_data = results[0]

        dominant_en   = face_data["dominant_emotion"]
        dominant_es   = EMOTION_LABELS_ES.get(dominant_en, dominant_en.capitalize())
        all_emotions  = face_data["emotion"]          # dict {str: float}
        region        = face_data["region"]            # {x, y, w, h}
        confidence    = all_emotions.get(dominant_en, 0.0)

        # Construir imagen anotada (bounding box + etiqueta)
        annotated = self._draw_annotations(
            image_path, region, dominant_es, confidence
        )

        return FaceResult(
            dominant_emotion_es=dominant_es,
            dominant_emotion_en=dominant_en,
            confidence=confidence,
            all_emotions=all_emotions,
            annotated_image=annotated,
            face_region=region,
        )

    # ── Métodos privados ───────────────────────────────────────────────────────

    @staticmethod
    def _draw_annotations(
        image_path: str,
        region: dict,
        label_es: str,
        confidence: float,
    ) -> np.ndarray:
        """
        Dibuja el bounding box y la etiqueta de emoción sobre la imagen.

        Returns:
            Imagen BGR con anotaciones.
        """
        img = cv2.imread(image_path)
        if img is None:
            raise RuntimeError(f"No se pudo leer la imagen: {image_path}")

        x, y, w, h = region["x"], region["y"], region["w"], region["h"]

        # ── Bounding box neón ──────────────────────────────────────────────────
        # Esquinas decorativas estilo HUD
        corner = max(12, min(w, h) // 6)

        # Rectángulo semitransparente de fondo (overlay)
        overlay = img.copy()
        cv2.rectangle(overlay, (x, y), (x + w, y + h), (0, 255, 220), -1)
        img = cv2.addWeighted(overlay, 0.06, img, 0.94, 0)

        # Líneas de las esquinas
        lw = BBOX_THICKNESS + 1
        for (sx, sy, dx, dy) in [
            (x,       y,       x + corner, y),
            (x,       y,       x,          y + corner),
            (x + w,   y,       x + w - corner, y),
            (x + w,   y,       x + w,      y + corner),
            (x,       y + h,   x + corner, y + h),
            (x,       y + h,   x,          y + h - corner),
            (x + w,   y + h,   x + w - corner, y + h),
            (x + w,   y + h,   x + w,      y + h - corner),
        ]:
            cv2.line(img, (sx, sy), (dx, dy), BBOX_COLOR, lw)

        # ── Etiqueta con fondo ─────────────────────────────────────────────────
        text      = f"{label_es}  {confidence:.1f}%"
        font_scale = max(0.45, min(w, h) / 320)
        (tw, th), baseline = cv2.getTextSize(text, FONT, font_scale, 1)

        # Fondo de la etiqueta
        tag_x1, tag_y1 = x, max(0, y - th - baseline - 8)
        tag_x2, tag_y2 = x + tw + 10, y
        cv2.rectangle(img, (tag_x1, tag_y1), (tag_x2, tag_y2), BBOX_COLOR, -1)
        cv2.putText(
            img, text,
            (tag_x1 + 5, tag_y2 - baseline - 2),
            FONT, font_scale, LABEL_TEXT_COLOR, 1, cv2.LINE_AA,
        )

        return img
