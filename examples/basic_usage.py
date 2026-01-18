"""Contoh penggunaan ascii-gen sebagai library."""

from ascii_gen.core import img2ascii, detect_preset
from ascii_gen.banner import create_banner

# Contoh 1: Convert image ke ASCII
# ascii_art = img2ascii("logo.png", width=80)
# print(ascii_art)

# Contoh 2: Auto-detect preset
# preset = detect_preset("photo.jpg")
# print(f"Detected preset: {preset}")

# Contoh 3: Create banner
banner = create_banner("KEREN", font="slant")  # Ganti font ke 'slant' yang lebih reliable
print(banner)

# Contoh 4: Custom charset
# ascii_art = img2ascii("image.png", width=80, charset="@%#*+=-:. ")
# print(ascii_art)
