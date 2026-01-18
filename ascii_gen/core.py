"""Core image to ASCII conversion functionality."""

from PIL import Image
import os

# Default charset: dense to airy
CHARSET = "@%#*+=-:. "

# Presets for different use cases
PRESETS = {
    "logo": {
        "charset": "@%#*+=-:. ",
        "width": 80,
        "aspect": 0.5
    },
    "portrait": {
        "charset": "@%#*+=-:. ",
        "width": 120,
        "aspect": 0.55
    },
    "detailed": {
        "charset": "@%#*+=-:. ",
        "width": 160,
        "aspect": 0.5
    },
    "icon": {
        "charset": "@%#*+=-:. ",
        "width": 40,
        "aspect": 0.5
    }
}


def detect_preset(image_path):
    """Detect appropriate preset based on image dimensions."""
    try:
        img = Image.open(image_path)
        w, h = img.size
        aspect_ratio = h / w if w > 0 else 1
        
        # If portrait (height > width), use portrait preset
        if aspect_ratio > 1.2:
            return "portrait"
        # If very small, use icon
        elif w < 200 or h < 200:
            return "icon"
        # Otherwise use logo preset
        else:
            return "logo"
    except Exception:
        return "logo"  # Default fallback


def img2ascii(path, width=80, charset=CHARSET, aspect=0.5, color=False):
    """
    Convert image to ASCII art.
    
    Args:
        path: Path to image file
        width: Output width in characters (default: 80)
        charset: Characters to use for mapping (dense to airy)
        aspect: Aspect ratio correction factor (default: 0.5)
        color: Whether to include ANSI color codes (default: False)
    
    Returns:
        String containing ASCII art
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"Image not found: {path}")
    
    # Open and convert to grayscale
    img = Image.open(path)
    
    # Convert RGBA to RGB if needed, then to grayscale
    if img.mode == 'RGBA':
        # Create white background
        background = Image.new('RGB', img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[3])  # Use alpha channel as mask
        img = background.convert('L')
    elif img.mode != 'L':
        img = img.convert('L')
    
    w, h = img.size
    
    # Calculate new dimensions
    new_w = width
    new_h = max(1, int(h * (new_w / w) * aspect))
    
    # Resize image
    img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    # Get pixel data
    pixels = list(img.getdata())
    
    # Convert to ASCII
    lines = []
    charset_len = len(charset)
    
    if color and img.mode == 'RGB':
        # Color version: use original image
        orig_img = Image.open(path)
        if orig_img.mode == 'RGBA':
            background = Image.new('RGB', orig_img.size, (255, 255, 255))
            background.paste(orig_img, mask=orig_img.split()[3])
            orig_img = background
        orig_img = orig_img.resize((new_w, new_h), Image.Resampling.LANCZOS)
        orig_pixels = list(orig_img.getdata())
        
        for i in range(0, len(pixels), new_w):
            row_pixels = pixels[i:i+new_w]
            row_colors = orig_pixels[i:i+new_w]
            line_chars = []
            
            for j, p in enumerate(row_pixels):
                char_idx = int(p / 255 * (charset_len - 1))
                char = charset[char_idx]
                
                if color:
                    r, g, b = row_colors[j]
                    # ANSI escape code for RGB
                    ansi_code = f"\033[38;2;{r};{g};{b}m"
                    line_chars.append(f"{ansi_code}{char}\033[0m")
                else:
                    line_chars.append(char)
            
            lines.append(''.join(line_chars))
    else:
        # Non-color version
        for i in range(0, len(pixels), new_w):
            row = pixels[i:i+new_w]
            line = ''.join([
                charset[int(p / 255 * (charset_len - 1))] 
                for p in row
            ])
            lines.append(line)
    
    return '\n'.join(lines)


def img2ascii_svg(path, width=80, charset=CHARSET, aspect=0.5, font_size=12):
    """
    Convert image to ASCII art and save as SVG.
    
    Args:
        path: Path to image file
        width: Output width in characters
        charset: Characters to use for mapping
        aspect: Aspect ratio correction factor
        font_size: Font size in pixels for SVG
    
    Returns:
        String containing SVG markup
    """
    ascii_art = img2ascii(path, width, charset, aspect, color=False)
    lines = ascii_art.split('\n')
    
    # Calculate SVG dimensions
    svg_width = width * font_size * 0.6  # Approximate char width
    svg_height = len(lines) * font_size * 1.2
    
    # Build SVG
    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_width}" height="{svg_height}">',
        '<style>',
        '  .ascii-text {',
        '    font-family: monospace;',
        f'    font-size: {font_size}px;',
        '    white-space: pre;',
        '  }',
        '</style>',
        '<text class="ascii-text" x="0" y="0">'
    ]
    
    # Escape XML special characters
    def escape_xml(text):
        text = text.replace('&', '&amp;')
        text = text.replace('<', '&lt;')
        text = text.replace('>', '&gt;')
        return text
    
    escaped_lines = [escape_xml(line) for line in lines]
    svg_lines.append('    ' + '<tspan x="0" dy="1.2em">'.join(escaped_lines))
    svg_lines.append('  </tspan>')
    svg_lines.append('</text>')
    svg_lines.append('</svg>')
    
    return '\n'.join(svg_lines)
