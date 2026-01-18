"""Tests for core ASCII conversion functionality."""

import unittest
import os
import tempfile
from PIL import Image
from ascii_gen.core import img2ascii, img2ascii_svg, detect_preset, CHARSET, PRESETS


class TestCore(unittest.TestCase):
    """Test core functionality."""
    
    def setUp(self):
        """Create temporary test image."""
        # Create a simple test image
        self.temp_dir = tempfile.mkdtemp()
        self.test_image = os.path.join(self.temp_dir, "test.png")
        
        # Create 100x100 test image (white square with black border)
        img = Image.new('RGB', (100, 100), color='white')
        from PIL import ImageDraw
        draw = ImageDraw.Draw(img)
        draw.rectangle([10, 10, 90, 90], fill='black')
        img.save(self.test_image)
    
    def tearDown(self):
        """Clean up temporary files."""
        import shutil
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
    
    def test_img2ascii_basic(self):
        """Test basic image to ASCII conversion."""
        result = img2ascii(self.test_image, width=20)
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)
        # Should have multiple lines
        lines = result.split('\n')
        self.assertGreater(len(lines), 1)
    
    def test_img2ascii_width(self):
        """Test width parameter."""
        result_narrow = img2ascii(self.test_image, width=10)
        result_wide = img2ascii(self.test_image, width=40)
        
        # Wide should have more characters per line
        lines_narrow = result_narrow.split('\n')
        lines_wide = result_wide.split('\n')
        
        if lines_narrow and lines_wide:
            self.assertGreater(len(lines_wide[0]), len(lines_narrow[0]))
    
    def test_img2ascii_charset(self):
        """Test custom charset."""
        custom_charset = "#*."
        result = img2ascii(self.test_image, width=20, charset=custom_charset)
        # All characters should be from charset
        result_chars = set(result.replace('\n', ''))
        self.assertTrue(result_chars.issubset(set(custom_charset + ' ')))
    
    def test_img2ascii_svg(self):
        """Test SVG export."""
        result = img2ascii_svg(self.test_image, width=20)
        self.assertIn('<svg', result)
        self.assertIn('xmlns', result)
        self.assertIn('monospace', result)
    
    def test_detect_preset(self):
        """Test preset detection."""
        preset = detect_preset(self.test_image)
        self.assertIn(preset, PRESETS.keys())
    
    def test_file_not_found(self):
        """Test error handling for missing file."""
        with self.assertRaises(FileNotFoundError):
            img2ascii("nonexistent_file.png")


if __name__ == '__main__':
    unittest.main()
