"""Banner generation using FIGlet fonts."""

import pyfiglet
import os


def get_available_fonts():
    """Get list of available FIGlet fonts."""
    try:
        return pyfiglet.FigletFont.getFonts()
    except Exception:
        # Fallback to common fonts
        return ["standard", "banner", "big", "block", "bubble", "digital", "lean", "mini", "script", "shadow", "slant", "small", "smscript", "smshadow", "smslant", "term"]


def create_banner(text, font="standard", width=None):
    """
    Create ASCII banner from text using FIGlet.
    
    Args:
        text: Text to convert to banner
        font: FIGlet font name (default: "standard")
        width: Maximum width in characters (None = auto)
    
    Returns:
        String containing ASCII banner
    """
    try:
        figlet = pyfiglet.Figlet(font=font, width=width)
        return figlet.renderText(text)
    except pyfiglet.FontNotFound:
        # Fallback to standard font if requested font not found
        try:
            figlet = pyfiglet.Figlet(font="standard", width=width)
            return figlet.renderText(text)
        except Exception:
            # Ultimate fallback: simple text
            return text + "\n" + "=" * len(text)


def list_fonts():
    """List all available fonts."""
    fonts = get_available_fonts()
    return sorted(fonts)
