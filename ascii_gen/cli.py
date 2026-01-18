"""Command-line interface for ascii-gen."""

import argparse
import sys
import os

from ascii_gen.core import img2ascii, img2ascii_svg, PRESETS, detect_preset, CHARSET
from ascii_gen.banner import create_banner, list_fonts
from ascii_gen.animate import AnimationPlayer
from ascii_gen.preview import preview_image, preview_banner, show_font_list


def validate_image_size(path, max_mb=5):
    """Validate image file size (security check)."""
    size_mb = os.path.getsize(path) / (1024 * 1024)
    if size_mb > max_mb:
        raise ValueError(f"Image too large ({size_mb:.2f} MB). Maximum allowed: {max_mb} MB")
    return True


def sanitize_filename(filename):
    """Sanitize output filename."""
    # Remove dangerous characters
    dangerous = ['..', '/', '\\', ':', '*', '?', '"', '<', '>', '|']
    for char in dangerous:
        filename = filename.replace(char, '_')
    return filename


def cmd_convert(args):
    """Handle convert command."""
    try:
        # Validate file size
        validate_image_size(args.image)
        
        # Determine parameters
        if args.auto:
            preset_name = detect_preset(args.image)
            params = PRESETS[preset_name]
            width = args.width or params["width"]
            charset = args.charset or params["charset"]
            aspect = params["aspect"]
        elif args.preset and args.preset in PRESETS:
            params = PRESETS[args.preset]
            width = args.width or params["width"]
            charset = args.charset or params["charset"]
            aspect = params["aspect"]
        else:
            width = args.width or 80
            charset = args.charset or CHARSET
            aspect = args.aspect or 0.5
        
        # Generate ASCII
        ascii_art = img2ascii(
            args.image,
            width=width,
            charset=charset,
            aspect=aspect,
            color=args.color
        )
        
        # Output
        if args.output:
            output_path = sanitize_filename(args.output)
            
            if args.format == 'svg':
                ascii_art = img2ascii_svg(
                    args.image,
                    width=width,
                    charset=charset,
                    aspect=aspect
                )
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(ascii_art)
                print(f"Saved SVG to: {output_path}")
            elif args.format == 'md':
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write("```\n")
                    f.write(ascii_art)
                    f.write("\n```\n")
                print(f"Saved Markdown to: {output_path}")
            else:  # txt
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(ascii_art)
                print(f"Saved ASCII to: {output_path}")
        else:
            # Output to stdout
            print(ascii_art)
        
        return 0
        
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def cmd_banner(args):
    """Handle banner command."""
    try:
        banner = create_banner(args.text, font=args.font, width=args.width)
        
        if args.output:
            output_path = sanitize_filename(args.output)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(banner)
            print(f"Saved banner to: {output_path}")
        else:
            print(banner)
        
        return 0
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def cmd_preview(args):
    """Handle preview command."""
    try:
        if args.image:
            preview_image(
                args.image,
                width=args.width,
                charset=args.charset,
                preset=args.preset,
                auto=args.auto
            )
        elif args.banner_text:
            preview_banner(args.banner_text, font=args.font, width=args.width)
        elif args.fonts:
            show_font_list()
        else:
            print("Error: Specify --image, --banner-text, or --fonts", file=sys.stderr)
            return 2
        
        return 0
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def cmd_animate(args):
    """Handle animate command."""
    try:
        player = AnimationPlayer(args.dir, fps=args.fps, loop=args.loop)
        player.play()
        return 0
        
    except KeyboardInterrupt:
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def cmd_example(args):
    """Handle example command - generate example files."""
    try:
        output_dir = args.output_dir or "."
        
        # Create example ASCII art
        example_text = """ASCII-Gen Example
=================

This is an example ASCII art file.
You can use ascii-gen to convert images to ASCII art.

Example commands:
  ascii-gen convert image.png --width 80
  ascii-gen banner "Hello" --font standard
  ascii-gen preview image.png --auto
"""
        
        example_file = os.path.join(output_dir, "example.txt")
        with open(example_file, 'w', encoding='utf-8') as f:
            f.write(example_text)
        
        print(f"Created example file: {example_file}")
        print("\nYou can now:")
        print("  1. Convert an image: ascii-gen convert your_image.png --width 80")
        print("  2. Create a banner: ascii-gen banner \"Your Text\" --font standard")
        print("  3. Preview an image: ascii-gen preview your_image.png --auto")
        
        return 0
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="ascii-gen",
        description="ASCII art generator for images, banners, and animations"
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Convert command
    parser_convert = subparsers.add_parser('convert', help='Convert image to ASCII')
    parser_convert.add_argument('image', help='Path to image file')
    parser_convert.add_argument('-w', '--width', type=int, help='Output width in characters')
    parser_convert.add_argument('-c', '--charset', help='Custom charset string')
    parser_convert.add_argument('-p', '--preset', choices=list(PRESETS.keys()), help='Preset (logo, portrait, detailed, icon)')
    parser_convert.add_argument('--auto', action='store_true', help='Auto-detect preset based on image')
    parser_convert.add_argument('--aspect', type=float, help='Aspect ratio correction')
    parser_convert.add_argument('--color', action='store_true', help='Include ANSI color codes')
    parser_convert.add_argument('-o', '--output', help='Output file path')
    parser_convert.add_argument('-f', '--format', choices=['txt', 'md', 'svg'], default='txt', help='Output format')
    
    # Banner command
    parser_banner = subparsers.add_parser('banner', help='Create text banner')
    parser_banner.add_argument('text', help='Text to convert to banner')
    parser_banner.add_argument('--font', default='standard', help='FIGlet font name')
    parser_banner.add_argument('--width', type=int, help='Maximum width')
    parser_banner.add_argument('-o', '--output', help='Output file path')
    
    # Preview command
    parser_preview = subparsers.add_parser('preview', help='Interactive preview')
    parser_preview.add_argument('--image', help='Path to image file')
    parser_preview.add_argument('--banner-text', help='Text for banner preview')
    parser_preview.add_argument('--fonts', action='store_true', help='List available fonts')
    parser_preview.add_argument('-w', '--width', type=int, help='Output width')
    parser_preview.add_argument('-c', '--charset', help='Custom charset')
    parser_preview.add_argument('-p', '--preset', choices=list(PRESETS.keys()), help='Preset')
    parser_preview.add_argument('--auto', action='store_true', help='Auto-detect preset')
    parser_preview.add_argument('--font', default='standard', help='FIGlet font for banner')
    
    # Animate command
    parser_animate = subparsers.add_parser('animate', help='Play frame-based animation')
    parser_animate.add_argument('--dir', required=True, help='Directory containing .txt frame files')
    parser_animate.add_argument('--fps', type=int, default=12, help='Frames per second')
    parser_animate.add_argument('--loop', action='store_true', help='Loop animation')
    
    # Example command
    parser_example = subparsers.add_parser('example', help='Generate example files')
    parser_example.add_argument('--output-dir', help='Output directory (default: current)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 2
    
    # Route to command handler
    handlers = {
        'convert': cmd_convert,
        'banner': cmd_banner,
        'preview': cmd_preview,
        'animate': cmd_animate,
        'example': cmd_example
    }
    
    handler = handlers.get(args.command)
    if handler:
        return handler(args)
    else:
        parser.print_help()
        return 2


if __name__ == '__main__':
    sys.exit(main())
