"""Tests for banner generation."""

import unittest
from ascii_gen.banner import create_banner, list_fonts, get_available_fonts


class TestBanner(unittest.TestCase):
    """Test banner functionality."""
    
    def test_create_banner_basic(self):
        """Test basic banner creation."""
        result = create_banner("TEST")
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)
        # Should have multiple lines
        lines = result.split('\n')
        self.assertGreater(len(lines), 1)
    
    def test_create_banner_font_fallback(self):
        """Test font fallback for invalid font."""
        # Should not raise exception, should fallback to standard
        result = create_banner("TEST", font="nonexistent_font_12345")
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)
    
    def test_list_fonts(self):
        """Test font listing."""
        fonts = list_fonts()
        self.assertIsInstance(fonts, list)
        self.assertGreater(len(fonts), 0)
        # Should contain standard font
        self.assertIn("standard", fonts)
    
    def test_get_available_fonts(self):
        """Test getting available fonts."""
        fonts = get_available_fonts()
        self.assertIsInstance(fonts, list)
        self.assertGreater(len(fonts), 0)


if __name__ == '__main__':
    unittest.main()
