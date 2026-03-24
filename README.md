# ◈ EMOTION LENS
### Detector de Emociones Faciales en Tiempo Real

> Aplicación de escritorio en Python que detecta emociones en fotos usando **DeepFace** y las muestra con una interfaz sci-fi de alto contraste.

---

## 📸 ¿Qué hace?

- Carga cualquier foto desde tu disco duro.
- Detecta automáticamente el rostro en la imagen.
- Dibuja un **bounding box** alrededor de la cara detectada.
- Muestra la **emoción dominante en español** (Felicidad, Tristeza, Enojo, Miedo, Sorpresa, Asco, Neutral).
- Visualiza el **porcentaje de confianza** de las 7 emociones con barras de progreso.

---

## 🖥️ Requisitos del sistema

| Requisito       | Mínimo                         |
|-----------------|--------------------------------|
| Sistema operativo | Windows 10/11, macOS 12+, Ubuntu 20.04+ |
| Python          | 3.9 — 3.11 (recomendado: 3.10) |
| RAM             | 4 GB (8 GB recomendado)        |
| Espacio en disco | ~2.5 GB (modelos de DeepFace)  |
| Conexión a internet | Requerida la primera vez (descarga de modelos) |

> ⚠️ **Python 3.12+ no es compatible** con TensorFlow 2.17. Usa Python 3.10 o 3.11.

---

## 🚀 Instalación paso a paso

### 1. Clonar o descargar el proyecto

```bash
# Opción A: clonar con git
git clone https://github.com/tu-usuario/emotion-lens.git
cd emotion-lens

# Opción B: descomprimir el ZIP descargado
cd emotion_detector
```

### 2. Crear un entorno virtual (recomendado)

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

> ⏳ La instalación puede tardar 5-10 minutos. TensorFlow y sus dependencias son pesados.

### 4. Ejecutar la aplicación

```bash
python app.py
```

> 📥 La **primera ejecución** descargará automáticamente los modelos de DeepFace (~400 MB).  
> Esto solo ocurre una vez; quedan guardados en `~/.deepface/`.

---

## 🎮 Cómo usar la aplicación

```
┌────────────────────────────────────────────────────┐
│  1. Clic en  [ CARGAR FOTO ]                       │
│     → Selecciona una foto JPG, PNG o similar       │
│                                                    │
│  2. Clic en  [ ANALIZAR ]                          │
│     → Espera unos segundos (procesamiento)         │
│                                                    │
│  3. Observa:                                       │
│     • Imagen con bounding box en el panel izq.     │
│     • Emoción dominante en el panel derecho        │
│     • Barras de confianza para cada emoción        │
│                                                    │
│  4. Clic en  [ LIMPIAR ]  para empezar de nuevo   │
└────────────────────────────────────────────────────┘
```

### Consejos para mejores resultados

- ✅ Usa fotos con **iluminación uniforme** y sin sombras fuertes.
- ✅ El rostro debe ocupar **al menos el 20%** del área de la imagen.
- ✅ Prefiere fotos **frontales** (no de perfil).
- ✅ Formatos soportados: `.jpg`, `.jpeg`, `.png`, `.bmp`, `.webp`, `.tiff`
- ❌ Evita fotos con múltiples caras superpuestas o muy pequeñas.
- ❌ Evita imágenes con el rostro ocluido (tapabocas, gafas de sol, etc.).

---

## 🗂️ Estructura del proyecto

```
emotion_detector/
│
├── app.py                  # Punto de entrada
├── requirements.txt        # Dependencias
├── README.md               # Este archivo
│
├── core/
│   ├── __init__.py
│   └── analyzer.py         # Lógica de análisis con DeepFace
│
├── ui/
│   ├── __init__.py
│   ├── theme.py            # Constantes visuales (colores, fuentes)
│   ├── widgets.py          # Widgets personalizados (botones neón, etc.)
│   ├── results_panel.py    # Panel de resultados con barras de emoción
│   └── main_window.py      # Ventana principal y coordinación
│
└── utils/
    ├── __init__.py
    └── image_utils.py      # Conversión de imágenes PIL ↔ OpenCV ↔ Tkinter
```

---

## ⚙️ Emociones detectadas

| Inglés   | Español    |
|----------|------------|
| happy    | Felicidad  |
| sad      | Tristeza   |
| angry    | Enojo      |
| fear     | Miedo      |
| surprise | Sorpresa   |
| disgust  | Asco       |
| neutral  | Neutral    |

---

## 🛠️ Solución de problemas

### Error: `No module named 'tkinter'`
**Linux:**
```bash
sudo apt-get install python3-tk
```

### Error al instalar TensorFlow en macOS (Apple Silicon)
```bash
pip install tensorflow-macos tensorflow-metal
```
Luego reemplaza `tensorflow==2.17.0` en `requirements.txt` con las versiones de Apple.

### La primera ejecución es muy lenta
Normal. DeepFace descarga los pesos del modelo (~400 MB). A partir de la segunda ejecución es mucho más rápido.

### `ValueError: Face could not be detected`
- Verifica que la foto tenga un rostro visible y bien iluminado.
- Prueba con otra foto o con mayor resolución.

### Tkinter no muestra la ventana (Linux headless)
Necesitas un servidor de pantalla. En escritorios normales no debería ocurrir. Si usas SSH, agrega `-X` al conectarte.

---

## 📄 Licencia

MIT License — libre para uso personal y educativo.

---

*Construido con Python, DeepFace, OpenCV, Pillow y Tkinter.*
