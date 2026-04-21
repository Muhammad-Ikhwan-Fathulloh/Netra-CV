# Netra: Mata Digital untuk Pemrosesan Citra

[English Version](README.md)

[![PyPI version](https://img.shields.io/pypi/v/netra.svg)](https://pypi.org/project/netra/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Netra** (bahasa Sanskerta/Jawa: "Mata") adalah library Python modern yang dirancang untuk mempermudah pemrosesan citra (*image processing*) dan *computer vision*. Terinspirasi oleh filosofi **Saka-NLP**, Netra hadir sebagai pilar infrastruktur visual yang bersih, modular, dan berperforma tinggi.

---

## ✨ Fitur Unggulan

*   **Clean API (Façade Pattern)**: Akses semua fungsi canggih hanya melalui satu class `Netra`.
*   **Intelligent Auto-Correction**: Meluruskan gambar yang miring secara otomatis dengan `auto_rotate`.
*   **One-Line Preprocessing**: Bersihkan gambar untuk kebutuhan OCR atau Deep Learning dalam satu baris.
*   **Smart Resizing**: Mengubah ukuran gambar tanpa merusak aspek rasio.
*   **Data Augmentation**: Dilengkapi dengan alat penambah *noise* dan simulasi pencahayaan untuk dataset AI.
*   **Computer Vision Plugins**: Dukungan deteksi wajah, deteksi bentuk, dan isolasi warna.
*   **Algoritma Ringan**: Termasuk Sketsa Pensil, Kartun, Sepia, dan Penajaman Kontras.

---

## 🚀 Panduan Instalasi

Pastikan Anda memiliki **Python 3.8 atau lebih baru**.

```bash
pip install netra-cv
```

Untuk instalasi dari source code (versi pengembangan):

```bash
git clone https://github.com/Muhammad-Ikhwan-Fathulloh/Netra-CV.git
cd Netra-CV
pip install -e .
```

---

## 📖 Contoh Penggunaan

Netra didesain agar kode Anda tetap bersih dan mudah dibaca.

### 1. Dasar & Preprocessing
```python
from netra import Netra

# Load gambar
img = Netra.load("foto.jpg")

# Bersihkan gambar (Grayscale -> Blur -> Otsu Threshold)
cleaned = Netra.clean_image(img)

# Luruskan kemiringan gambar secara otomatis
lempeng = Netra.auto_rotate(img)
```

### 2. Manipulasi Geometri
```python
# Resize cerdas (menjaga aspek rasio)
resized = Netra.smart_resize(img, width=800)

# Potong tengah untuk input model AI (TensorFlow/PyTorch)
cropped = Netra.center_crop(img, size=(224, 224))

# Flip/Mirror (horizontal, vertical, both)
mirrored = Netra.flip(img, mode="horizontal")
```

### 3. Efek & Enhancement (Algoritma Ringan)
```python
# Penajaman kontras cerdas (CLAHE)
enhanced = Netra.enhance_contrast(img)

# Filter Vintage Sepia
sepia = Netra.to_sepia(img)

# Efek Sketsa Pensil
sketch = Netra.to_sketch(img)

# Efek Kartun
cartoon = Netra.to_cartoon(img)
```

### 4. Color & Shape Vision
```python
# Isolasi warna tertentu (green, blue, red, yellow)
only_green = Netra.isolate_color(img, "green")

# Deteksi bentuk (Segitiga, Persegi, Lingkaran)
shapes = Netra.find_shapes(img)

# Tambah Watermark Teks
marked = Netra.watermark(img, "NETRA-CV", position=(50, 50))
```

---

## 🛠️ Penggunaan Melalui Terminal (CLI)

Netra juga dapat digunakan langsung dari Command Line:

```bash
# Lihat bantuan
netra --help

# Dapatkan info gambar
netra --info sampel.jpg

# Konversi sketsa
netra --sketch foto.jpg --output hasil_sketsa.jpg

# Ubah ukuran gambar dengan cepat
netra --resize sampel.jpg --width 1024 --output hasil.jpg
```

---

## ❤️ Credits & Kontributor

*   **Lead Architect**: [Muhammad Ikhwan Fathulloh](https://github.com/Muhammad-Ikhwan-Fathulloh)
*   Lisensi Terbuka di bawah [MIT License](LICENSE).

---

"Netra memberikan mata pada kode Anda."
