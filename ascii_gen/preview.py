"""Interactive preview using rich library."""

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from ascii_gen.core import img2ascii, detect_preset, PRESETS
from ascii_gen.banner import create_banner, list_fonts
import os


console = Console()


def preview_image(image_path: str, width: int = None, charset: str = None, preset: str = None, auto: bool = False):
    """
    Interactive preview of image to ASCII conversion.
    
    Args:
        image_path: Path to image file
        width: Output width (None = auto)
        charset: Custom charset (None = default)
        preset: Preset name (logo, portrait, detailed, icon)
        auto: Auto-detect preset based on image
    """
    if not os.path.exists(image_path):
        console.print(f"[red]Error:[/red] Image not found: {image_path}")
        return
    
    # Determine parameters
    if auto:
        preset_name = detect_preset(image_path)
        params = PRESETS[preset_name]
        width = params["width"]
        charset = params["charset"]
        aspect = params["aspect"]
    elif preset and preset in PRESETS:
        params = PRESETS[preset]
        width = width or params["width"]
        charset = charset or params["charset"]
        aspect = params["aspect"]
    else:
        from ascii_gen.core import CHARSET
        charset = charset or CHARSET
        width = width or 80
        aspect = 0.5
    
    # Generate ASCII
    try:
        ascii_art = img2ascii(image_path, width=width, charset=charset, aspect=aspect)
        
        # Display in panel
        panel = Panel(
            ascii_art,
            title=f"[cyan]{os.path.basename(image_path)}[/cyan]",
            subtitle=f"Width: {width} | Preset: {preset or (auto and 'auto') or 'custom'}",
            border_style="blue"
        )
        
        console.print(panel)
        console.print(f"\n[dim]Path: {image_path}[/dim]")
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")


def preview_banner(text: str, font: str = "standard", width: int = None):
    """
    Interactive preview of text banner.
    
    Args:
        text: Text to display
        font: FIGlet font name
        width: Maximum width
    """
    try:
        banner = create_banner(text, font=font, width=width)
        
        panel = Panel(
            banner,
            title=f"[cyan]Banner Preview[/cyan]",
            subtitle=f"Font: {font}",
            border_style="green"
        )
        
        console.print(panel)
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")


def show_font_list():
    """Display list of available fonts."""
    fonts = list_fonts()
    
    console.print("\n[bold cyan]Available FIGlet Fonts:[/bold cyan]\n")
    
    # Display in columns
    cols = 4
    for i in range(0, len(fonts), cols):
        row_fonts = fonts[i:i+cols]
        console.print("  " + "  ".join(f"[green]{f:20}[/green]" for f in row_fonts))
    
    console.print(f"\n[dim]Total: {len(fonts)} fonts[/dim]\n")
