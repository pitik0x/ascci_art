# Changelog

Semua perubahan penting pada proyek ini akan didokumentasikan di file ini.

Format berdasarkan [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
dan proyek ini mengikuti [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2024-XX-XX

### Added
- Core image to ASCII conversion (`img2ascii`)
- SVG export functionality
- Banner generation dengan FIGlet fonts
- Interactive preview mode dengan Rich
- Frame-based animation playback
- Preset system (logo, portrait, detailed, icon)
- Auto-detection preset berdasarkan dimensi gambar
- Multi-format export (.txt, .md, .svg)
- ANSI color support (opsional)
- CLI dengan commands: convert, banner, preview, animate, example
- Unit tests untuk core, banner, dan animate
- Dokumentasi lengkap dalam Bahasa Indonesia
- Setup packaging (pyproject.toml, setup.py)
- Example frames untuk animasi

### Security
- Validasi ukuran file (max 5 MB)
- Sanitasi nama file output
- Error handling yang jelas

[0.1.0]: https://github.com/username/ascii-gen/releases/tag/v0.1.0
