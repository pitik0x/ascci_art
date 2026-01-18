"""Tests for animation functionality."""

import unittest
import os
import tempfile
import json
from ascii_gen.animate import AnimationPlayer


class TestAnimate(unittest.TestCase):
    """Test animation functionality."""
    
    def setUp(self):
        """Create temporary test frames."""
        self.temp_dir = tempfile.mkdtemp()
        
        # Create 3 test frame files
        for i in range(3):
            frame_file = os.path.join(self.temp_dir, f"frame_{i:03d}.txt")
            with open(frame_file, 'w', encoding='utf-8') as f:
                f.write(f"Frame {i}\n{'=' * 10}\n")
    
    def tearDown(self):
        """Clean up temporary files."""
        import shutil
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
    
    def test_load_frames(self):
        """Test loading frames."""
        player = AnimationPlayer(self.temp_dir, fps=12)
        frames = player.load_frames()
        
        self.assertEqual(len(frames), 3)
        self.assertIn("Frame 0", frames[0])
        self.assertIn("Frame 1", frames[1])
        self.assertIn("Frame 2", frames[2])
    
    def test_load_frames_empty_dir(self):
        """Test error handling for empty directory."""
        empty_dir = tempfile.mkdtemp()
        try:
            player = AnimationPlayer(empty_dir, fps=12)
            with self.assertRaises(ValueError):
                player.load_frames()
        finally:
            import shutil
            shutil.rmtree(empty_dir)
    
    def test_load_frames_nonexistent_dir(self):
        """Test error handling for nonexistent directory."""
        player = AnimationPlayer("/nonexistent/path/12345", fps=12)
        with self.assertRaises(FileNotFoundError):
            player.load_frames()
    
    def test_export_json(self):
        """Test JSON export."""
        player = AnimationPlayer(self.temp_dir, fps=12)
        player.load_frames()
        
        json_file = os.path.join(self.temp_dir, "animation.json")
        player.export_json(json_file)
        
        # json file
        self.assertTrue(os.path.exists(json_file))
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        self.assertEqual(data["fps"], 12)
        self.assertEqual(data["frame_count"], 3)
        self.assertEqual(len(data["frames"]), 3)
    
    def test_load_from_json(self):
        """Test loading from JSON."""
        player = AnimationPlayer(self.temp_dir, fps=12)
        player.load_frames()
        
        json_file = os.path.join(self.temp_dir, "animation.json")
        player.export_json(json_file)
        
        # Load dari JSON
        loaded_player = AnimationPlayer.load_from_json(json_file)
        self.assertEqual(len(loaded_player.frames), 3)
        self.assertEqual(loaded_player.fps, 12)


if __name__ == '__main__':
    unittest.main()
