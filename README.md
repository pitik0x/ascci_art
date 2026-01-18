# ASCII-Gen

Alat sederhana untuk mengubah gambar menjadi ASCII art, membuat banner teks (FIGlet-style), dan memutar animasi frame-based di terminal. Dibangun dengan Python dan dirancang untuk mudah diintegrasikan ke tools pentest sebagai branding/UI.

## Fitur

- **Convert**: Mengubah gambar (PNG, JPG, dll) → ASCII text (.txt, .md, .svg)
- **Banner**: Membuat banner teks dengan font FIGlet
- **Preview**: Preview interaktif di terminal dengan Rich
- **Animate**: Memutar animasi frame-based dari folder berisi file .txt
- **Preset & Auto**: Preset untuk logo, portrait, detailed, icon, atau auto-detect
- **Export Multi-format**: .txt, .md (Markdown), dan .svg

## Instalasi

### Quickstart

```bash
# Clone repository
git clone https://github.com/username/ascii-gen.git
cd ascii-gen

# Buat virtual environment (direkomendasikan)
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt

# Install CLI entrypoint (editable mode)
pip install -e .
```

### Via PyPI (ketika sudah dirilis)

```bash
pip install ascii-gen
```

## Penggunaan

### Convert Image ke ASCII

```bash
# Convert image ke stdout
ascii-gen convert logo.png --width 80

# Simpan ke file .txt
ascii-gen convert logo.png --width 80 -o logo.txt

# Export sebagai Markdown
ascii-gen convert logo.png --width 80 --format md -o header.md

# Export sebagai SVG
ascii-gen convert logo.png --width 80 --format svg -o logo.svg

# Auto-detect preset berdasarkan gambar
ascii-gen convert logo.png --auto

# Gunakan preset spesifik
ascii-gen convert photo.jpg --preset portrait --width 120

# Custom charset dan aspect ratio
ascii-gen convert image.png --width 80 --charset "@%#*+=-:. " --aspect 0.5

# Dengan warna ANSI (jika terminal support)
ascii-gen convert logo.png --width 80 --color
```

### Membuat Banner Teks

```bash
# Banner sederhana
ascii-gen banner "SCAN OK" --font standard

# Simpan ke file
ascii-gen banner "Welcome" --font retro -o banner.txt

# Custom width
ascii-gen banner "ASCII-Gen" --font big --width 100
```

### Preview Interaktif

```bash
# Preview image
ascii-gen preview --image logo.png --auto

# Preview dengan preset
ascii-gen preview --image photo.jpg --preset portrait

# Preview banner
ascii-gen preview --banner-text "Hello" --font standard

# Lihat daftar font
ascii-gen preview --fonts
```

### Animasi Frame-based

```bash
# Play animasi dari folder frames
ascii-gen animate --dir ./frames --fps 12

# Loop animasi
ascii-gen animate --dir ./frames --fps 12 --loop
```

### Contoh Lainnya

```bash
# Generate file contoh
ascii-gen example --output-dir .
```

## Preset yang Tersedia

- **logo**: Dense charset, width 80, aspect 0.5 (cocok untuk logo)
- **portrait**: Airy charset, width 120, aspect 0.55 (cocok untuk foto portrait)
- **detailed**: Dense charset, width 160, aspect 0.5 (untuk detail tinggi)
- **icon**: Dense charset, width 40, aspect 0.5 (untuk icon kecil)

## Charset Default

Charset default: `@%#*+=-:. ` (dense → airy)

Anda bisa menggunakan charset custom dengan parameter `--charset`.

## Integrasi ke Tools Python

### Via CLI (Universal)

```python
import subprocess

result = subprocess.run(
    ["ascii-gen", "convert", "logo.png", "--width", "80"],
    capture_output=True,
    text=True
)
print(result.stdout)
```

### Via Import Library

```python
from ascii_gen.core import img2ascii

ascii_art = img2ascii("logo.png", width=80)
print(ascii_art)
```

### Via Banner

```python
from ascii_gen.banner import create_banner

banner = create_banner("SCAN OK", font="standard")
print(banner)
```

## Struktur Proyek

```
ascii-gen/
├── ascii_gen/
│   ├── __init__.py
│   ├── core.py        # img2ascii, charset mapping
│   ├── banner.py      # wrapper pyfiglet
│   ├── animate.py     # frame manager
│   ├── preview.py     # interactive preview (rich)
│   └── cli.py         # command-line interface
├── tests/             # unit tests
├── assets/            # contoh gambar, fonts, frames
├── docs/              # dokumentasi tambahan
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Testing

```bash
# Run semua tests
python -m pytest tests/

# Run test spesifik
python -m pytest tests/test_core.py
python -m pytest tests/test_banner.py
python -m pytest tests/test_animate.py

# Dengan coverage
python -m pytest tests/ --cov=ascii_gen
```

## Keamanan

- Validasi ukuran file (max 5 MB default)
- Sanitasi nama file output
- Tidak ada eksekusi file hasil convert
- Error handling yang jelas

## Requirements

- Python >= 3.7
- Pillow >= 9.0.0
- pyfiglet >= 0.9.0
- rich >= 12.0.0

## Kontribusi

Kontribusi sangat diterima! Silakan buat issue atau pull request.

## License

MIT License - lihat file LICENSE untuk detail.

## FAQ

**Q: Kenapa perlu SVG kalau output teks sudah cukup?**  
A: SVG memungkinkan hasil tampil crisp di web/report dan mudah di-scale tanpa pecah — nilai jual saat integrasi ke dashboard.

**Q: Apa charset default terbaik?**  
A: `@%#*+=-:. ` adalah kompromi bagus. Tambahkan space di akhir untuk highlight area kosong.

**Q: Bagaimana cara membuat animasi?**  
A: Buat folder berisi file .txt (frame_001.txt, frame_002.txt, dst), lalu jalankan `ascii-gen animate --dir ./frames --fps 12`.

## Roadmap

- [x] Image to ASCII conversion
- [x] Banner generation (FIGlet)
- [x] Interactive preview
- [x] Frame-based animation
- [x] Multi-format export (.txt, .md, .svg)
- [x] Preset & auto-detection
- [ ] Web API endpoint
- [ ] Docker container
- [ ] Binary release via PyInstaller

## Author

Kadavi

## Changelog

### v0.1.0 (2024)
- Initial release
- Core conversion functionality
- Banner generation
- Preview mode
- Animation playback
- Multi-format export
