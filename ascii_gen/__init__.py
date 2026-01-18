"""ASCII-Gen: Simple ASCII art generator for images, banners, and animations."""

__version__ = "0.1.0"

from ascii_gen.core import img2ascii
from ascii_gen.banner import create_banner

__all__ = ["img2ascii", "create_banner"]
